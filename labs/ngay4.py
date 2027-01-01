"""Lab ngày 4: mô phỏng orchestration, không gọi LLM/API."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import json
import sqlite3
from typing import Callable

# B23: kết quả ổn định theo thứ tự input; số worker bị giới hạn.
def fan_out(tasks, worker: Callable, max_workers=3):
    if not 1 <= len(tasks) <= 5 or len(set(tasks)) != len(tasks):
        raise ValueError('Cần 1–5 task ID duy nhất')
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return dict(zip(tasks, pool.map(worker, tasks)))

# B24: supervisor chỉ được chọn nhãn trong allowlist.
def next_node(state):
    if state['steps'] >= 6: return 'stop_unapproved'
    if not state.get('plan'): return 'planner'
    if not state.get('evidence'): return 'researcher'
    if not state.get('draft'): return 'writer'
    if state.get('approved') is True: return 'done'
    return 'critic'

# B25: reducer phát hiện xung đột thay vì âm thầm ghi đè.
def merge_results(left, right):
    out = dict(left)
    for key, value in right.items():
        if key in out and out[key] != value:
            raise ValueError(f'Conflict at task {key}')
        out[key] = value
    return out

# B26: mock checkpoint, SQLite ở máy local; namespace theo user+run.
def save_checkpoint(db, owner, run, state):
    db.execute('CREATE TABLE IF NOT EXISTS cp (owner TEXT, run TEXT, state TEXT, PRIMARY KEY(owner,run))')
    db.execute('INSERT OR REPLACE INTO cp VALUES (?,?,?)',
               (owner, run, json.dumps(state, ensure_ascii=False)))
    db.commit()

def load_checkpoint(db, owner, run):
    row = db.execute('SELECT state FROM cp WHERE owner=? AND run=?', (owner, run)).fetchone()
    return json.loads(row[0]) if row else None

# B27: fail closed, dùng dữ liệu giả; không thực hiện refund thật.
def refund_gate(state):
    if state.get('human_approval') is not True: return 'await_human'
    if not state.get('ticket_id') or state.get('approved_amount') != state.get('requested_amount'):
        return 'reject'
    return 'approved_simulation_only'

# B28: message contract; mỗi message có ID và provenance.
@dataclass(frozen=True)
class Handoff:
    task_id: str
    sender: str
    evidence_ids: tuple[str, ...]
    text: str
    def validate(self):
        if not self.task_id or not self.sender or not self.text.strip():
            raise ValueError('Invalid handoff')
        return self

# B29: minh họa contract tool, KHÔNG phải MCP server/protocol hoàn chỉnh.
TOOLS = {'lookup': lambda args: {'result': {'A': 'sample policy'}.get(args['id'])}}
def call_registered_tool(name, args):
    if not isinstance(args,dict) or name not in TOOLS or set(args) != {'id'} or not isinstance(args['id'], str):
        raise ValueError('Tool/arguments not allowed')
    return TOOLS[name](args)

def smoke():
    assert fan_out(['t1','t2'], str.upper) == {'t1':'T1','t2':'T2'}
    assert next_node({'steps':6}) == 'stop_unapproved'
    assert merge_results({'a':1},{'b':2}) == {'a':1,'b':2}
    db=sqlite3.connect(':memory:'); save_checkpoint(db,'u1','r1',{'step':2})
    assert load_checkpoint(db,'u1','r1') == {'step':2}
    assert load_checkpoint(db,'u2','r1') is None
    assert refund_gate({'human_approval': 'true'}) == 'await_human'
    assert Handoff('t','worker',('e1',),'text').validate().task_id == 't'
    assert call_registered_tool('lookup',{'id':'A'})['result'] == 'sample policy'
    print('Ngày 4: 7 nhóm kiểm tra smoke đạt (dữ liệu mô phỏng).')
if __name__ == '__main__': smoke()

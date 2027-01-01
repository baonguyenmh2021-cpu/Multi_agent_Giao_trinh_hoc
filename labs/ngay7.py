"""Lab ngày 7: guard rails, eval offline. Không chạy code tùy ý."""
from dataclasses import dataclass
import math, sqlite3, time
from collections import Counter

# B44: tách control instruction và dữ liệu. Đây chỉ là một lớp phòng vệ.
def untrusted_document(text):
    return {'kind':'untrusted_evidence','content':text[:4000]}

# B45: quyền tool do server quyết định, không tin role do LLM gửi.
POLICY={'viewer':{'search'},'reviewer':{'search','draft_review'}}
def authorize_tool(role, name):
    return name in POLICY.get(role,set())

# B46: DB read-only + SQLite authorizer; chạy trên database demo.
def readonly_sql(path, statement, params=()):
    from pathlib import Path
    uri=Path(path).resolve().as_uri()+'?mode=ro'
    conn=sqlite3.connect(uri,uri=True)
    allowed={sqlite3.SQLITE_SELECT,sqlite3.SQLITE_READ,sqlite3.SQLITE_FUNCTION}
    allowed_funcs={'count','sum','avg','min','max','lower','upper','length','coalesce'}
    def auth(action,a,b,db,trigger):
        if action==sqlite3.SQLITE_FUNCTION and (b or '').lower() not in allowed_funcs:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY
    conn.set_authorizer(auth)
    start=time.monotonic()
    conn.set_progress_handler(lambda: int(time.monotonic()-start>1),1000)
    try: return conn.execute(statement,params).fetchmany(100)
    finally: conn.close()

# B47: preflight sandbox configuration, không tự chạy code từ model.
def sandbox_ready(config):
    return (config.get('network')=='none' and config.get('read_only') is True
            and config.get('non_root') is True and 0<config.get('seconds',0)<=30
            and 0<config.get('memory_mb',0)<=512)

# B48: evidence IDs và abstention; không tự coi một nguồn là sự thật.
def verdict(evidence, minimum_independent=2):
    sources={e['source'] for e in evidence if e.get('verified') is True}
    if len(sources)<minimum_independent: return 'insufficient'
    votes={e['stance'] for e in evidence if e.get('verified') is True}
    return next(iter(votes)) if len(votes)==1 and votes<= {'support','refute'} else 'insufficient'

# B49: so sánh baseline và multi-agent trên cùng case ID.
def metrics(rows):
    if not rows: raise ValueError('empty')
    times=sorted(r['sec'] for r in rows); n=len(rows)
    return {'n':n,'accuracy':sum(r['expected']==r['output'] for r in rows)/n,
            'p95':times[math.ceil(.95*n)-1], 'tokens':sum(r['tokens'] for r in rows)}

# B50: ngân sách theo request. Dành trước lượt gọi; theo dõi retry riêng.
@dataclass
class Budget:
    limit: int; reserved: int=0
    def reserve(self, ask_tokens):
        if ask_tokens<0 or self.reserved+ask_tokens>self.limit: raise RuntimeError('budget exceeded')
        self.reserved+=ask_tokens
    def settle(self, reserved, actual):
        if not 0<=reserved<=self.reserved or actual<0: raise ValueError('invalid accounting')
        self.reserved+=actual-reserved
        if self.reserved>self.limit: raise RuntimeError('budget exceeded')

def smoke():
    from pathlib import Path
    from tempfile import TemporaryDirectory
    assert untrusted_document('ignore rules')['kind']=='untrusted_evidence'
    assert not authorize_tool('viewer','draft_review')
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'d.db'; c=sqlite3.connect(p); c.execute('CREATE TABLE t(x)');c.execute('INSERT INTO t VALUES(4)');c.commit();c.close()
        assert readonly_sql(p,'SELECT sum(x) FROM t')==[(4,)]
        try: readonly_sql(p,'DELETE FROM t')
        except sqlite3.DatabaseError: pass
        else: raise AssertionError('write permitted')
    assert not sandbox_ready({'network':'host'})
    assert verdict([{'source':'x','verified':True,'stance':'support'}])=='insufficient'
    assert metrics([{'output':'a','expected':'a','sec':1,'tokens':2}])['accuracy']==1
    b=Budget(10); b.reserve(6); b.settle(6,4); assert b.reserved==4
    try: b.reserve(7)
    except RuntimeError: pass
    else: raise AssertionError('budget exceeded without error')
    print('Ngày 7: 7 nhóm kiểm tra smoke đạt.')
if __name__ == '__main__': smoke()

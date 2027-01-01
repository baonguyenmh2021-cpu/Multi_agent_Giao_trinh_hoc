"""Lab ngày 6: async, streaming, cache, session, test không gọi API."""
import asyncio, hashlib, json, time
from collections import defaultdict, deque
from dataclasses import dataclass
from unittest.mock import Mock

# B37: bounded concurrency; timeout cho worker mock.
async def bounded_map(items, worker, limit=3, timeout=2):
    if limit<1 or timeout<=0:raise ValueError('invalid concurrency/timeout')
    sem=asyncio.Semaphore(limit)
    async def one(item):
        async with sem:
            try: return {'ok':True,'value':await asyncio.wait_for(worker(item),timeout)}
            except asyncio.TimeoutError: return {'ok':False,'error':'timeout'}
            except Exception: return {'ok':False,'error':'worker_failure'}
    return await asyncio.gather(*(one(i) for i in items))

# B38: stream event, không stream suy luận nội bộ hay secret.
async def event_stream(run_id):
    for step in ('queued','retrieving','validating','done'):
        yield {'run_id':run_id,'step':step}
        await asyncio.sleep(0)

# B39: cache key chứa tenant, model, prompt version và dữ liệu.
def cache_key(tenant, model, prompt_v, question):
    payload=json.dumps([tenant,model,prompt_v,question],ensure_ascii=False)
    return hashlib.sha256(payload.encode()).hexdigest()

# B40: background job model (mock); production dùng durable queue.
@dataclass
class Job:
    owner: str; id: str; status: str='queued'; result: str|None=None

def get_job(jobs, owner, job_id):
    j=jobs.get(job_id)
    return j if j and j.owner==owner else None

# B41: dependency injection giúp mock model cho unit test.
def process_ticket(question, classifier):
    category=classifier(question)
    return category if category in {'billing','tech','refund'} else 'other'

# B42: idempotency key scope theo tenant (demo bộ nhớ).
def create_once(store, tenant, idem_key, factory):
    key=(tenant,idem_key)
    if key not in store: store[key]=factory()
    return store[key]

# B43: local limiter, production dùng bộ đếm atomic phân tán.
class Limiter:
    def __init__(self, limit=3, window=60):
        if limit<1 or window<=0:raise ValueError('invalid limiter')
        self.limit,self.window=limit,window; self.calls=defaultdict(deque)
    def allow(self, owner, now=None):
        now=time.monotonic() if now is None else now; q=self.calls[owner]
        while q and q[0]<=now-self.window: q.popleft()
        if len(q)>=self.limit: return False
        q.append(now); return True

async def smoke():
    async def w(x): return x*2
    assert (await bounded_map([2],w))[0]['value']==4
    assert [x['step'] async for x in event_stream('r')][-1]=='done'
    assert cache_key('a','m','v1','q')!=cache_key('b','m','v1','q')
    jobs={'id':Job('user1','id')}; assert get_job(jobs,'user2','id') is None
    cls=Mock(return_value='billing'); assert process_ticket('x',cls)=='billing'; cls.assert_called_once_with('x')
    store={}; assert create_once(store,'a','k',lambda:1)==create_once(store,'a','k',lambda:2)
    l=Limiter(1,5); assert l.allow('u',0) and not l.allow('u',1) and l.allow('u',5)
    print('Ngày 6: 7 nhóm kiểm tra smoke đạt.')
if __name__ == '__main__': asyncio.run(smoke())

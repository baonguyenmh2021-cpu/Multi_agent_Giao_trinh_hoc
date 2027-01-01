import json,hashlib,os,redis

def connect(url=None):
    selected=url or os.getenv('REDIS_URL')
    if not selected:raise RuntimeError('REDIS_URL required')
    return redis.Redis.from_url(selected,decode_responses=True,socket_timeout=3)

def key(tenant,model,prompt_version,index_version,question):
    return 'agentlab:'+hashlib.sha256(json.dumps([tenant,model,prompt_version,index_version,question],ensure_ascii=False).encode()).hexdigest()

class Cache:
    def __init__(self,client):self.client=client
    def set(self,tenant,model,pv,iv,question,value,ttl=300):
        if not 1<=ttl<=3600:raise ValueError('invalid TTL')
        self.client.set(key(tenant,model,pv,iv,question),json.dumps(value),ex=ttl)
    def get(self,tenant,model,pv,iv,question):
        raw=self.client.get(key(tenant,model,pv,iv,question));return json.loads(raw) if raw is not None else None

# Fixed-window quota. WATCH/MULTI works on Redis 6+; first hit sets TTL.
def rate_allow(client,tenant,limit=5,seconds=60):
    if limit<1 or seconds<1:raise ValueError('invalid rate')
    k='agentlab:rate:'+hashlib.sha256(tenant.encode()).hexdigest()
    for _ in range(8):
        with client.pipeline() as p:
            try:
                p.watch(k);current=p.get(k);p.multi();p.incr(k)
                if current is None:p.expire(k,seconds)
                result=p.execute();return result[0]<=limit
            except redis.WatchError:continue
    return False

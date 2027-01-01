"""Actual FastAPI + durable SQLite job storage. Local teaching app, not public auth service."""
import os,sqlite3,json,hashlib,secrets,uuid,time
from pathlib import Path
from fastapi import FastAPI,Header,HTTPException,Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel,Field

class JobRequest(BaseModel):
    question:str=Field(min_length=1,max_length=1500)

class Store:
    def __init__(self,path):
        self.path=str(path)
        with self.db() as c:
            c.execute('CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, owner TEXT NOT NULL, idem TEXT NOT NULL, hash TEXT NOT NULL, question TEXT NOT NULL, status TEXT NOT NULL, result TEXT, UNIQUE(owner,idem))')
    def db(self):
        return sqlite3.connect(self.path,timeout=5)
    def create(self,owner,idem,question):
        digest=hashlib.sha256(question.encode()).hexdigest();id_=uuid.uuid4().hex
        with self.db() as c:
            c.execute('BEGIN IMMEDIATE');row=c.execute('SELECT id,hash FROM jobs WHERE owner=? AND idem=?',(owner,idem)).fetchone()
            if row:
                if row[1]!=digest:raise ValueError('idempotency key reused with different payload')
                return row[0]
            c.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,NULL)',(id_,owner,idem,digest,question,'queued'));return id_
    def get(self,owner,id_):
        with self.db() as c:
            row=c.execute('SELECT id,status,result FROM jobs WHERE owner=? AND id=?',(owner,id_)).fetchone()
            return dict(zip(['id','status','result'],row)) if row else None
    def claim_next(self):
        with self.db() as c:
            c.execute('BEGIN IMMEDIATE');row=c.execute("SELECT id,question FROM jobs WHERE status='queued' ORDER BY rowid LIMIT 1").fetchone()
            if row:c.execute("UPDATE jobs SET status='running' WHERE id=?",(row[0],))
            return row
    def complete(self,id_,answer=None,error=False):
        with self.db() as c:
            c.execute("UPDATE jobs SET status=?,result=? WHERE id=? AND status='running'",('error' if error else 'done',answer,id_))

def worker_once(store,processor=lambda q:'Fixture answer: '+q):
    row=store.claim_next()
    if not row:return False
    try:store.complete(row[0],str(processor(row[1]))[:4000])
    except Exception:store.complete(row[0],error=True)
    return True

def create_app(store,keys,limiter=None):
    # Map server-provided opaque keys to identities. No trust in user-supplied owner.
    if not keys or any(not k or len(k)<12 for k in keys):raise ValueError('configure nonempty demo tokens >=12 chars')
    app=FastAPI(title='Agent Lab Job API')
    def identity(authorization:str|None=Header(default=None)):
        raw=authorization[7:] if authorization and authorization.startswith('Bearer ') else ''
        for k,owner in keys.items():
            if secrets.compare_digest(raw,k):return owner
        raise HTTPException(401,'Unauthorized')
    @app.post('/runs',status_code=202)
    def create(req:JobRequest,owner:str=Depends(identity),idempotency_key:str=Header(min_length=1,max_length=100)):
        if limiter and not limiter(owner):raise HTTPException(429,'Rate limit',headers={'Retry-After':'60'})
        try:return {'id':store.create(owner,idempotency_key,req.question)}
        except ValueError:raise HTTPException(409,'Idempotency conflict')
    @app.get('/runs/{id_}')
    def get(id_:str,owner:str=Depends(identity)):
        row=store.get(owner,id_)
        if row is None:raise HTTPException(404,'Run not found')
        return row
    @app.get('/runs/{id_}/events')
    def events(id_:str,owner:str=Depends(identity)):
        row=store.get(owner,id_)
        if row is None:raise HTTPException(404,'Run not found')
        def stream():
            # snapshot SSE; polling client reconnects, no raw prompt or private reasoning.
            yield 'data: '+json.dumps({'id':id_,'status':row['status']})+'\n\n'
        return StreamingResponse(stream(),media_type='text/event-stream',headers={'Cache-Control':'no-cache'})
    return app

def from_env():
    store=Store(os.getenv('JOB_DB','jobs.db'));token=os.environ['LOCAL_DEMO_TOKEN']
    limiter=None
    if os.getenv('REDIS_URL'):
        from redis_cache import connect,rate_allow
        r=connect();limiter=lambda owner:rate_allow(r,owner)
    return create_app(store,{token:'demo-user'},limiter=limiter)

"""Read-only HTTP integrations. Actual network is opt-in; tests inject MockTransport."""
import os,re,httpx

def tavily_search(query,client=None,key=None):
    if not query.strip() or len(query)>1000:raise ValueError('invalid query')
    key=key or os.getenv('TAVILY_API_KEY')
    if not key:raise RuntimeError('TAVILY_API_KEY required')
    owned=client is None;client=client or httpx.Client(timeout=20)
    try:
        response=client.post('https://api.tavily.com/search',headers={'Authorization':f'Bearer {key}'},json={'query':query,'max_results':5,'search_depth':'basic','include_raw_content':False})
        response.raise_for_status(); rows=response.json().get('results',[])
        return [{'url':x['url'],'title':x.get('title') or '', 'snippet':x.get('content') or ''} for x in rows if isinstance(x,dict) and isinstance(x.get('url'),str) and x['url'].startswith(('https://','http://'))][:5]
    finally:
        if owned:client.close()

def github_pr_files(owner,repo,pr,client=None,token=None,max_pages=3):
    if not all(re.fullmatch(r'[A-Za-z0-9_.-]+',s) and s not in {'.','..'} for s in [owner,repo]) or type(pr) is not int or pr<1 or not 1<=max_pages<=10:raise ValueError('invalid repo/pr/page')
    token=token or os.getenv('GITHUB_TOKEN');headers={'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2026-03-10'}
    if token:headers['Authorization']=f'Bearer {token}'
    owned=client is None;client=client or httpx.Client(timeout=20)
    try:
        out=[]
        for page in range(1,max_pages+1):
            r=client.get(f'https://api.github.com/repos/{owner}/{repo}/pulls/{pr}/files',headers=headers,params={'per_page':100,'page':page});r.raise_for_status();rows=r.json()
            if not isinstance(rows,list):raise ValueError('unexpected GitHub response')
            out.extend({'filename':f['filename'],'patch':f.get('patch'),'status':f.get('status')} for f in rows)
            if len(rows)<100:return {'files':out,'truncated':False}
        return {'files':out,'truncated':True}
    finally:
        if owned:client.close()

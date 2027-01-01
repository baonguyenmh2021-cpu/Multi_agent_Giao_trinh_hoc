"""Opt-in, can incur API charges. Never runs as part of tests."""
import argparse,sys,os
from pathlib import Path
base=Path(__file__).parent
for d in ['examples','labs','integrations']:sys.path.insert(0,str(base/d))
parser=argparse.ArgumentParser();parser.add_argument('integration',choices=['llm','embedding','tavily','github','crew','autogen','redis','langfuse','qdrant']);parser.add_argument('--allow-network',action='store_true');parser.add_argument('--owner');parser.add_argument('--repo');parser.add_argument('--pr',type=int);a=parser.parse_args()
if not a.allow_network:parser.error('Use --allow-network only after configuring credentials; requests may incur charges.')
if a.integration=='llm':
    from bai1 import run
    from llm import request_scope
    with request_scope() as usage: print(run());print(usage)
elif a.integration=='embedding':
    from rag import Retriever,DEFAULT_DOCS,live_embed
    print(Retriever(DEFAULT_DOCS,live_embed).retrieve('refund'))
elif a.integration=='tavily':
    from web_adapters import tavily_search
    print(tavily_search('LangGraph official documentation'))
elif a.integration=='github':
    from web_adapters import github_pr_files
    if not a.owner or not a.repo or not a.pr:parser.error('--owner --repo --pr required; read only')
    print(github_pr_files(a.owner,a.repo,a.pr))
elif a.integration=='crew':
    from crew_autogen import crew_run
    print(crew_run(True))
elif a.integration=='autogen':
    from crew_autogen import autogen_run
    import asyncio
    print(asyncio.run(autogen_run(True)).messages[-1].content)
elif a.integration=='redis':
    from redis_cache import connect
    r=connect();print('PING',r.ping());r.close()
elif a.integration=='langfuse':
    from trace_otel import langfuse_live
    langfuse_live()
elif a.integration=='qdrant':
    from qdrant_client import QdrantClient
    c=QdrantClient(url=os.environ['QDRANT_URL'],api_key=os.getenv('QDRANT_API_KEY'));print('Collections connection OK:',len(c.get_collections().collections));c.close()

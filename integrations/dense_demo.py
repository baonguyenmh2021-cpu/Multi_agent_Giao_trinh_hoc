"""Real model + Qdrant local, CPU. Downloads weights on first use."""
import sys,tempfile,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for folder in ['examples','labs','integrations']:sys.path.insert(0,str(root/folder))
from embedding_local import LocalEmbedder
from retrieval import ingest,HybridIndex
from qdrant_client import QdrantClient
def main():
    embed=LocalEmbedder(cache_dir=os.getenv('FASTEMBED_CACHE_PATH'))
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'policy.txt';p.write_text('Customers may request a refund within seven days.',encoding='utf-8')
        q=Path(td)/'account.txt';q.write_text('Account login requires a verified email address.',encoding='utf-8')
        ix=HybridIndex(ingest(p,'demo')+ingest(q,'other'),client=QdrantClient(':memory:'),embed=embed)
        v=embed(['return money']);assert v.shape==(1,384)
        results=ix.query('return money','demo');assert results and all(r.owner=='demo' for r in results)
        assert results[0].source=='policy.txt'
        print('REAL MODEL PASS | dimensions=',v.shape[1],'| top source=',results[0].source,'| ownership PASS')
if __name__=='__main__':main()

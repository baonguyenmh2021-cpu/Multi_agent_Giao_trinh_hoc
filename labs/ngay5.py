"""Lab ngày 5: retrieval offline, dữ liệu mẫu giả định. Không phải vector DB production."""
from dataclasses import dataclass
from pathlib import Path
from collections import Counter
import math, re

# B30: ingest text đơn giản; PDF và DOCX là ví dụ tùy chọn trong giáo trình.
def ingest_text(path):
    p=Path(path)
    if p.suffix.lower() != '.txt': raise ValueError('TXT only in this lab')
    text=p.read_text(encoding='utf-8')
    if not text.strip(): raise ValueError('Empty document')
    return {'source':p.name,'text':text}

# B31: chunk có overlap, metadata ổn định.
@dataclass(frozen=True)
class Chunk:
    id: str; source: str; text: str; start_word: int

def chunk_doc(doc_id, text, size=8, overlap=2):
    if not 0 <= overlap < size: raise ValueError('invalid overlap')
    words=text.split(); chunks=[]
    for start in range(0,len(words),size-overlap):
        chunks.append(Chunk(f'{doc_id}:{start}',doc_id,' '.join(words[start:start+size]),start))
        if start+size >= len(words): break
    return chunks

def tokens(s): return re.findall(r'\w+',s.casefold())
# B32: vector sparse đơn giản cho cosine; không phải embedding ngữ nghĩa.
def cosine(a,b):
    x,y=Counter(tokens(a)),Counter(tokens(b))
    denom=math.sqrt(sum(v*v for v in x.values())*sum(v*v for v in y.values()))
    return sum(v*y[k] for k,v in x.items())/denom if denom else 0.0

def retrieve(query, chunks, k=3, source=None):
    scores=[(cosine(query,c.text),c) for c in chunks if source is None or source==c.source]
    return [c for s,c in sorted(scores,key=lambda x:(-x[0],x[1].id))[:k] if s>0]

# B33: Reciprocal Rank Fusion, gộp nhiều danh sách ID có thứ hạng.
def rrf(rankings, k=60):
    scores=Counter()
    for ranked in rankings:
        for rank,id_ in enumerate(dict.fromkeys(ranked),1): scores[id_]+=1/(k+rank)
    return sorted(scores,key=lambda x:(-scores[x],x))

# B34: rerank xác định bằng overlap (thay bằng cross-encoder sau).
def rerank(query, candidates, n=2):
    q=set(tokens(query))
    return sorted(candidates,key=lambda c:(-len(q & set(tokens(c.text))),c.id))[:n]

# B35: citation validity + excerpt support (exact quote, chưa kiểm chứng suy diễn).
def verify_quotes(claims, retrieved):
    by_id={c.id:c for c in retrieved}
    return [isinstance(c.get('quote'),str) and bool(c['quote'].strip()) and c.get('source_id') in by_id
            and c['quote'] in by_id[c['source_id']].text for c in claims]

# B36: đánh giá retrieval trước khi đánh giá generation.
def recall_at_k(expected, predicted, k):
    relevant=set(expected)
    return len(relevant & set(predicted[:k]))/len(relevant) if relevant else None

def smoke():
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'policy.txt'; p.write_text('refund within seven days',encoding='utf-8')
        assert ingest_text(p)['source']=='policy.txt'
    chunks=chunk_doc('policy','refund within seven days with proof of purchase',5,2)
    assert chunks[1].start_word==3
    hits=retrieve('refund proof',chunks); assert hits
    assert rrf([['A','B'],['B','C']])[0]=='B'
    assert rerank('refund',hits,1)[0].id=='policy:0'
    assert verify_quotes([{'source_id':'bad','quote':'refund'}],hits)==[False]
    assert recall_at_k(['A','B'],['B','C','A'],2)==.5
    print('Ngày 5: 7 nhóm kiểm tra smoke đạt.')
if __name__ == '__main__': smoke()

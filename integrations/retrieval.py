"""PDF/DOCX ingestion, real Qdrant local/server client, TF-IDF + RRF, citation checks."""
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid5,NAMESPACE_URL
import hashlib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from qdrant_client import QdrantClient,models
from pypdf import PdfReader
from docx import Document
from ngay5 import rrf,tokens
from rank_bm25 import BM25Okapi
from rag import live_embed

@dataclass(frozen=True)
class Passage:
    id:str;owner:str;source:str;section:str;text:str

def ingest(path,owner):
    p=Path(path);digest=hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    if p.suffix.lower()=='.pdf':parts=[(f'page:{i+1}',page.extract_text() or '') for i,page in enumerate(PdfReader(p).pages)]
    elif p.suffix.lower()=='.docx':
        doc=Document(p);parts=[(f'paragraph:{i+1}',p_.text) for i,p_ in enumerate(doc.paragraphs)]
        parts += [(f'table:{i+1}/row:{j+1}',' | '.join(c.text for c in row.cells)) for i,t in enumerate(doc.tables) for j,row in enumerate(t.rows)]
    elif p.suffix.lower()=='.txt':parts=[('text',p.read_text(encoding='utf-8'))]
    else:raise ValueError('unsupported file type')
    out=[]
    for section,content in parts:
        words=content.split()
        for start in range(0,len(words),80):
            text=' '.join(words[start:start+100]);key=f'{owner}:{p.name}:{digest}:{section}:{start}'
            out.append(Passage(str(uuid5(NAMESPACE_URL,key)),owner,p.name,section,text))
            if start+100>=len(words):break
    if not out:raise ValueError('no readable text; scanned PDFs require OCR')
    return out

class HybridIndex:
    def __init__(self,passages,client=None,collection='lab',embed=None):
        self.passages=list(passages);self.client=client or QdrantClient(':memory:');self.collection=collection
        if not self.passages:raise ValueError('empty')
        self.lex=TfidfVectorizer(token_pattern=r'(?u)\b\w+\b').fit([p.text for p in self.passages]);self.bm25=BM25Okapi([tokens(p.text) for p in self.passages]);self.embed=embed or (lambda xs:self.lex.transform(xs).toarray())
        v=np.asarray(self.embed([p.text for p in self.passages]),dtype=float)
        if v.ndim!=2 or len(v)!=len(self.passages) or not np.isfinite(v).all():raise ValueError('vector schema')
        if self.client.collection_exists(collection):raise ValueError('choose a fresh test collection')
        self.client.create_collection(collection,vectors_config=models.VectorParams(size=v.shape[1],distance=models.Distance.COSINE))
        self.client.upsert(collection,points=[models.PointStruct(id=p.id,vector=row.tolist(),payload={'owner':p.owner,'source':p.source,'section':p.section,'text':p.text}) for p,row in zip(self.passages,v)],wait=True)
    def query(self,question,owner,k=3):
        if not 1<=k<=10:raise ValueError('invalid top_k')
        # Enforce source ownership inside vector query, not after LLM.
        filt=models.Filter(must=[models.FieldCondition(key='owner',match=models.MatchValue(value=owner))])
        v=np.asarray(self.embed([question]),dtype=float)[0]
        dense=self.client.query_points(self.collection,query=v.tolist(),query_filter=filt,limit=k,score_threshold=.05).points if np.linalg.norm(v)>0 else []
        scores=self.bm25.get_scores(tokens(question))
        lexical=[p.id for i,p in sorted(enumerate(self.passages),key=lambda x:-scores[x[0]]) if p.owner==owner and set(tokens(question)) & set(tokens(p.text))][:k]
        order=rrf([[str(x.id) for x in dense],lexical])[:k]
        lookup={p.id:p for p in self.passages if p.owner==owner}
        return [lookup[i] for i in order if i in lookup]

def verify_citations(claims,passages):
    by={p.id:p for p in passages};return [isinstance(c.get('quote'),str) and bool(c['quote'].strip()) and c.get('source_id') in by and c['quote'] in by[c['source_id']].text for c in claims]

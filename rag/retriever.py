import json
from typing import List
from rank_bm25 import BM25Okapi

class Hit:
    def __init__(self, id, source, text):
        self.id=id; self.source=source; self.text=text

class RAGResult:
    def __init__(self, query, hits): self.query=query; self.hits=hits

def _load_docs():
    corpus=[]
    try:
        with open("data/corpus.jsonl","r",encoding="utf-8") as f:
            for line in f:
                d=json.loads(line)
                corpus.append(d)
    except FileNotFoundError:
        corpus=[{"id":"1","source":"Fasıl 85 Not 2(a)","text":"Üzerinde hiçbir aktif veya pasif eleman bulunmayan baskı devre kartları 8534 pozisyonunda sınıflandırılır."}]
    return corpus

def retrieve(query:str, top_k:int=3)->RAGResult:
    docs=_load_docs()
    tokenized=[d["text"].lower().split() for d in docs]
    bm25=BM25Okapi(tokenized)
    scores=bm25.get_scores(query.lower().split())
    ranked=sorted(zip(docs,scores), key=lambda x:x[1], reverse=True)
    hits=[Hit(d["id"],d["source"],d["text"]) for d,_ in ranked[:top_k]]
    return RAGResult(query,hits)

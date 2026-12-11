import os
from pathlib import Path
import numpy as np, ollama
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
load_dotenv()
MODEL=os.getenv("OLLAMA_MODEL","qwen2.5:0.5b"); HOST=os.getenv("OLLAMA_HOST","http://localhost:11434")
EMBED_MODEL="sentence-transformers/all-MiniLM-L6-v2"
class FinancialQA:
 def __init__(self,corpus_path):
  self.client=ollama.Client(host=HOST); self.embedder=SentenceTransformer(EMBED_MODEL)
  text=Path(corpus_path).read_text(encoding="utf8"); self.chunks=[p.strip() for p in text.split("\n\n") if p.strip()]
  self.vectors=np.asarray(self.embedder.encode(self.chunks,convert_to_numpy=True,normalize_embeddings=True),dtype="float32")
 def retrieve(self,question,top_k=3):
  q=np.asarray(self.embedder.encode([question],convert_to_numpy=True,normalize_embeddings=True),dtype="float32")
  scores=np.dot(self.vectors,q.T).reshape(-1); ids=np.argsort(scores)[::-1][:min(top_k,len(self.chunks))]
  return [self.chunks[int(i)] for i in ids]
 def answer(self,question,use_rag=False):
  context=self.retrieve(question) if use_rag else []
  system="You are a careful financial education assistant. Answer accurately and concisely. Do not invent facts. If information is insufficient, say so. Educational only, not investment advice."
  if use_rag: prompt="Use these retrieved financial notes. If they do not answer the question, say so.\nNOTES:\n"+"\n".join(context)+"\nQUESTION: "+question+"\nANSWER:"
  else: prompt="Answer using general financial knowledge. If uncertain, say so.\nQUESTION: "+question+"\nANSWER:"
  res=self.client.chat(model=MODEL,messages=[{"role":"system","content":system},{"role":"user","content":prompt}],options={"temperature":0,"seed":42})
  return res["message"]["content"]

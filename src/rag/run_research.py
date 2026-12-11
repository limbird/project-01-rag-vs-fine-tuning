import argparse,json,time,os
from pathlib import Path
from dotenv import load_dotenv
from rag_engine import FinancialQA,MODEL,HOST
from evaluation import evaluate_records
ROOT=Path(__file__).resolve().parent
PROJECT_ROOT=ROOT.parents[1]
DATA=PROJECT_ROOT/"data"/"evaluation"
KNOWLEDGE=PROJECT_ROOT/"data"/"financial_knowledge.txt"
RESULTS=PROJECT_ROOT/"results"
def main():
 p=argparse.ArgumentParser(); p.add_argument("--mode",choices=["prompt","rag"],required=True); mode=p.parse_args().mode
 load_dotenv(); qa=FinancialQA(KNOWLEDGE)
 questions=json.loads((DATA/"evaluation_questions.json").read_text(encoding="utf8")); rows=[]
 for n,item in enumerate(questions,1):
  start=time.perf_counter(); answer=qa.answer(item["question"],use_rag=(mode=="rag")); elapsed=time.perf_counter()-start
  print(f"[{n}/{len(questions)}] {item['id']} completed in {elapsed:.2f}s")
  rows.append({**item,"answer":answer,"latency_seconds":elapsed})
 summary=evaluate_records(rows,mode,MODEL,RESULTS)
 (RESULTS/"run_notes.txt").write_text(f"Mode: {mode}\nModel: {MODEL}\nOllama host: {HOST}\nRecord date, computer specifications and deviations here.\n",encoding="utf8")
 print(json.dumps(summary,indent=2))
if __name__=="__main__": main()

import re, json, time
from pathlib import Path
import pandas as pd
def norm(s): return re.sub(r"[^a-z0-9 ]+", " ", str(s).lower())
def score_answer(answer, points):
    hits=[p for p in points if norm(p) in norm(answer)]
    return len(hits)/max(1,len(points)), hits
def evaluate_records(records, mode, model_name, output_dir):
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True); rows=[]
    for x in records:
        score,hits=score_answer(x["answer"],x["expected_points"])
        rows.append({"id":x["id"],"mode":mode,"model":model_name,"question":x["question"],"answer":x["answer"],"reference_answer":x["reference_answer"],"accuracy_proxy":round(score,4),"matched_points":"; ".join(hits),"latency_seconds":round(float(x["latency_seconds"]),4),"estimated_api_cost_usd":0.0})
    df=pd.DataFrame(rows); df.to_csv(out/f"{mode}_results.csv",index=False,encoding="utf-8-sig")
    summary={"mode":mode,"model":model_name,"questions":len(df),"mean_accuracy_proxy":round(float(df.accuracy_proxy.mean()),4),"mean_latency_seconds":round(float(df.latency_seconds.mean()),4),"estimated_api_cost_usd":0.0,"cost_note":"Local Ollama inference; excludes electricity and hardware depreciation.","accuracy_note":"Expected-point lexical coverage proxy; not expert semantic grading."}
    (out/f"{mode}_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf8"); return summary

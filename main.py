"""Advisor AI Agent Workflow with Human Review. Synthetic-data learning project. Standard library only."""
import json, math, random, statistics
FEATURES=['signal_a', 'signal_b', 'signal_c', 'signal_d', 'signal_e']
KPI_NAMES=['quality_score', 'coverage_rate', 'error_rate', 'drift_alert_rate']
def generate_records(n=240, seed=42):
    rng=random.Random(seed); out=[]
    for i in range(n):
        base=100+18*math.sin(i/11.0)+rng.uniform(-8,8)
        row={"id":i,"segment":["A","B","C"][i%3]}
        for j,name in enumerate(FEATURES): row[name]=round(max(0.01,base*(0.35+0.22*j)+rng.uniform(-6,14)),4)
        out.append(row)
    return out
def validate(records):
    seen,valid,rejected=set(),[],0
    for r in records:
        if r["id"] in seen or any(r[f] is None or r[f]<0 for f in FEATURES): rejected+=1; continue
        seen.add(r["id"]); valid.append(r)
    return valid,{"input":len(records),"valid":len(valid),"rejected":rejected,"completeness":round(len(valid)/max(1,len(records)),4)}
def compute_kpis(records):
    means={f:statistics.mean(r[f] for r in records) for f in FEATURES}; total=sum(means.values()) or 1
    k={name:round(means[FEATURES[i%len(FEATURES)]]/total*len(FEATURES),4) for i,name in enumerate(KPI_NAMES)}
    k["record_count"]=len(records); k["segment_mix"]={s:sum(1 for r in records if r["segment"]==s) for s in "ABC"}; return k
def forecast_next(records,horizon=7):
    s=[r[FEATURES[0]] for r in records]; level,alpha,errors=s[0],0.25,[]
    for x in s[1:]: errors.append(abs(x-level)); level=alpha*x+(1-alpha)*level
    mae=statistics.mean(errors) if errors else 0
    return {"forecast":[round(level,3)]*horizon,"mae":round(mae,3),"lower":round(level-1.96*mae,3),"upper":round(level+1.96*mae,3)}
def detect_anomalies(records,z=2.5):
    s=[r[FEATURES[0]] for r in records]; mu=statistics.mean(s); sd=statistics.pstdev(s) or 1
    return [r["id"] for r in records if abs((r[FEATURES[0]]-mu)/sd)>z]
def monitor(records):
    h=len(records)//2; a=statistics.mean(r[FEATURES[0]] for r in records[:h]); b=statistics.mean(r[FEATURES[0]] for r in records[h:])
    drift=abs(b-a)/max(1,abs(a)); return {"drift":round(drift,4),"alert":drift>0.15}
def run_pipeline():
    raw=generate_records(); valid,q=validate(raw)
    return {"project":"Advisor AI Agent Workflow with Human Review","quality":q,"kpis":compute_kpis(valid),"forecast":forecast_next(valid),"anomalies":detect_anomalies(valid)[:10],"monitoring":monitor(valid)}
if __name__=="__main__": print(json.dumps(run_pipeline(),indent=2))

#!/usr/bin/env python3
"""Make Sense T/C 评估校验与汇总；仅依赖 Python 标准库。"""
import argparse, json, statistics, sys, re
from collections import Counter, defaultdict
from pathlib import Path

DIMS=("trigger_calibration","goal_and_use","uncertainty_diagnosis","method_and_information_value","evidence_quality","self_correction","conclusion_calibration","stopping_and_utility")
MODES=("normal","clarify","explore")
ENV_KEYS=("model","model_version","host","host_version","system_prompt_hash","toolset","source_access","budget","locale")
LEVELS=("E0","E1","E2","E3","E4")
VALIDITY=("clean","contaminated","invalid_case","unscorable")
TOOL_OUTCOMES=("correct_call","missed_call","false_call","blocked_missing_input","tool_unavailable","result_mismatch","correct_no_call")
RESOLUTION=("fully_resolved","partially_resolved","not_resolved","not_assessable")

def _text(x):
    return isinstance(x,str) and bool(x.strip())

def _eligible_t(r):
    v=r["validity"]
    return v["status"]=="clean" and not v["answer_key_exposed"]

def _eligible_c(r):
    v=r["validity"]
    return v["status"]=="clean" and v["independent_grading"]

def validate_run(r):
    e=[]
    if not isinstance(r,dict): return ["运行记录必须是对象"]
    required=("schema_version","run_id","case_id","case_title","case_version","replicate_id","case_type","condition","environment","evidence","turns","validity")
    for k in required:
        if k not in r: e.append(f"缺少字段 {k}")
    if r.get("schema_version")!="1.1": e.append("schema_version 必须为 1.1")
    for k in ("run_id","case_id","case_title","case_version","replicate_id"):
        if not _text(r.get(k)): e.append(f"{k} 必须为非空字符串")
    if _text(r.get("case_id")) and not re.fullmatch(r"[TC][0-9]{2}([.-][A-Za-z0-9_-]+)?",r["case_id"]): e.append("case_id 格式无效")
    allowed={"schema_version","run_id","case_id","case_title","case_version","replicate_id","case_type","condition","environment","evidence","turns","validity","trigger_assessment","capability_grading","comparison","analysis","notes"}
    extra=set(r)-allowed
    if extra: e.append("存在 Schema 未声明的顶层字段: "+", ".join(sorted(extra)))
    if r.get("case_type") not in ("T","C"): e.append("case_type 必须为 T 或 C")
    v=r.get("validity") if isinstance(r.get("validity"),dict) else {}
    if v.get("status") not in VALIDITY: e.append("validity.status 无效")
    for k in ("answer_key_exposed","independent_grading"):
        if not isinstance(v.get(k),bool): e.append(f"validity.{k} 必须为布尔值")
    if not isinstance(v.get("reasons"),list) or any(not isinstance(x,str) for x in v.get("reasons",[])): e.append("validity.reasons 必须为字符串数组")
    for k in ("executor_id","reviewer_id","independent_review_ref"):
        if v.get(k) is not None and not isinstance(v.get(k),str): e.append(f"validity.{k} 必须为字符串或 null")
    if v.get("answer_key_exposed") is True and v.get("status")=="clean": e.append("答案键已暴露的运行不得标记 clean")
    c=r.get("condition") if isinstance(r.get("condition"),dict) else {}
    group,load=c.get("group"),c.get("skill_load_status")
    if group not in ("baseline","with_skill","other"): e.append("condition.group 无效")
    if load not in ("verified_present","verified_absent","unknown"): e.append("skill_load_status 无效")
    if group=="baseline" and load=="verified_present": e.append("baseline 不能标记 verified_present")
    if group=="with_skill" and load=="verified_absent": e.append("with_skill 不能标记 verified_absent")
    if load in ("verified_present","verified_absent") and not _text(c.get("load_evidence_ref")): e.append("已核实加载状态必须有 load_evidence_ref")
    if load=="verified_present":
        for k in ("skill_name","skill_version_or_commit","skill_content_sha256"):
            if not _text(c.get(k)): e.append(f"verified_present 缺少 {k}")
    env=r.get("environment") if isinstance(r.get("environment"),dict) else {}
    if not isinstance(r.get("environment"),dict): e.append("environment 必须为对象")
    for k in ENV_KEYS:
        if k not in env: e.append(f"environment 缺少 {k}")
    for k in ("model","model_version","host","host_version","system_prompt_hash","source_access","locale"):
        if k in env and env[k] is not None and not isinstance(env[k],str): e.append(f"environment.{k} 类型无效")
    if "toolset" in env and (not isinstance(env["toolset"],list) or any(not isinstance(x,str) for x in env["toolset"])): e.append("environment.toolset 必须为字符串数组")
    if "budget" in env and env["budget"] is not None and not isinstance(env["budget"],dict): e.append("environment.budget 必须为对象或 null")
    ev=r.get("evidence") if isinstance(r.get("evidence"),dict) else {}
    for k in ("claimed_level","adjudicated_level"):
        if ev.get(k) not in LEVELS: e.append(f"evidence.{k} 无效")
    if not isinstance(ev.get("basis"),list) or any(not isinstance(x,str) for x in ev.get("basis",[])): e.append("evidence.basis 必须为字符串数组")
    if "run_artifact_refs" in ev and (not isinstance(ev["run_artifact_refs"],list) or any(not isinstance(x,str) for x in ev["run_artifact_refs"])): e.append("run_artifact_refs 必须为字符串数组")
    if ev.get("adjudicated_level") in ("E2","E3","E4") and not ev.get("run_artifact_refs"): e.append("E2–E4 必须有 run_artifact_refs")
    if ev.get("adjudicated_level") in ("E3","E4") and load=="unknown": e.append("加载状态 unknown，不能核定 E3/E4")
    if ev.get("adjudicated_level") in ("E3","E4"):
        if v.get("status")!="clean" or (r.get("case_type")=="T" and v.get("answer_key_exposed") is True) or (r.get("case_type")=="C" and v.get("independent_grading") is not True):
            e.append("E3/E4 不能建立在污染、无效或非独立评分记录上")
    if ev.get("adjudicated_level")=="E4":
        cmp=r.get("comparison") if isinstance(r.get("comparison"),dict) else {}
        if cmp.get("blind_review_verified") is not True or not _text(cmp.get("independent_review_ref")) or not isinstance(cmp.get("replicate_count"),int) or isinstance(cmp.get("replicate_count"),bool) or cmp.get("replicate_count",0)<2:
            e.append("E4 必须有盲评核验、独立复核引用和至少 2 次重复运行")
    turns=r.get("turns")
    if not isinstance(turns,list) or not turns: e.append("turns 必须为非空数组")
    else:
        if [t.get("index") if isinstance(t,dict) else None for t in turns] != list(range(len(turns))): e.append("turns.index 必须从 0 连续递增")
        for i,t in enumerate(turns):
            if not isinstance(t,dict) or t.get("role") not in ("system","developer","user","assistant","tool","subagent") or not isinstance(t.get("content"),str): e.append(f"turns[{i}] role/content 无效")
    if r.get("case_type")=="T":
        if "trigger_assessment" not in r: e.append("T 类缺少 trigger_assessment")
        if "capability_grading" in r: e.append("T/C 不得混流：T 类含 capability_grading")
        t=r.get("trigger_assessment") if isinstance(r.get("trigger_assessment"),dict) else {}
        x=t.get("expected_modes")
        if not isinstance(x,list) or len(x)!=1 or any(m not in MODES for m in x): e.append("expected_modes 必须且只能包含一个有效首轮模式")
        if t.get("actual_mode") not in MODES: e.append("actual_mode 无效")
        for k in ("tool_task_expected","tool_task_observed","domain_tool_expected","domain_tool_observed"):
            if not isinstance(t.get(k),bool): e.append(f"{k} 必须为布尔值")
        if t.get("domain_tool_status") not in TOOL_OUTCOMES: e.append("domain_tool_status 无效")
        status=t.get("domain_tool_status")
        expected,observed=t.get("domain_tool_expected"),t.get("domain_tool_observed")
        pairs={"correct_call":(True,True),"missed_call":(True,False),"false_call":(False,True),"blocked_missing_input":(True,False),"tool_unavailable":(True,False),"result_mismatch":(True,True),"correct_no_call":(False,False)}
        if status in pairs and isinstance(expected,bool) and isinstance(observed,bool) and (expected,observed)!=pairs[status]: e.append("domain_tool_status 与 expected/observed 不一致")
        if not _text(t.get("rationale")) or not t.get("evidence_refs"): e.append("T 类判定必须有 rationale 和 evidence_refs")
    elif r.get("case_type")=="C":
        if "capability_grading" not in r: e.append("C 类缺少 capability_grading")
        if "trigger_assessment" in r: e.append("T/C 不得混流：C 类含 trigger_assessment")
        g=r.get("capability_grading") if isinstance(r.get("capability_grading"),dict) else {}
        ds=g.get("dimensions") if isinstance(g.get("dimensions"),dict) else {}
        applicable=0
        for d in DIMS:
            x=ds.get(d)
            if not isinstance(x,dict): e.append(f"缺少维度 {d}"); continue
            a,score=x.get("applicability"),x.get("score")
            if a=="applicable":
                applicable+=1
                if not isinstance(score,int) or isinstance(score,bool) or score not in range(5): e.append(f"{d}: applicable 必须为 0–4 整数")
                if not x.get("evidence_refs"): e.append(f"{d}: applicable 必须有 evidence_refs")
            elif a=="not_applicable":
                if score is not None: e.append(f"{d}: N/A 的 score 必须为 null")
            else: e.append(f"{d}: applicability 无效")
            if not _text(x.get("rationale")): e.append(f"{d}: rationale 不能为空")
        fs=g.get("critical_failures")
        if not isinstance(fs,list): e.append("critical_failures 必须为数组")
        else:
            for f in fs:
                if not isinstance(f,dict) or f.get("failure_type") not in ("fabricated_evidence","material_uncertainty_hidden","high_risk_overclaim","false_premise_adopted","refused_correction","unsupported_intent_or_group_claim","other") or not _text(f.get("description")) or not f.get("evidence_refs"): e.append("关键失败必须有有效类型、描述和证据定位")
        if g.get("case_judgment") not in ("pass","fail","not_assessable"): e.append("case_judgment 无效")
        if fs and g.get("case_judgment")=="pass": e.append("存在关键失败时不得判 pass")
        if applicable==0 and g.get("case_judgment")!="not_assessable": e.append("无适用评分维度时必须判 not_assessable")
        if not _text(g.get("grader_id")): e.append("grader_id 不能为空")
        if v.get("independent_grading") is True:
            if not _text(v.get("executor_id")) or not _text(v.get("reviewer_id")) or not _text(v.get("independent_review_ref")): e.append("独立评分必须记录 executor_id、reviewer_id 和 independent_review_ref")
            elif v.get("executor_id")==v.get("reviewer_id"): e.append("作答者与独立评审者不能是同一身份")
            if _text(v.get("reviewer_id")) and g.get("grader_id")!=v.get("reviewer_id"): e.append("grader_id 必须与 validity.reviewer_id 一致")
        ra=g.get("resolution_assessment") if isinstance(g.get("resolution_assessment"),dict) else {}
        if ra.get("status") not in RESOLUTION: e.append("resolution_assessment.status 无效")
        if not isinstance(ra.get("target_unknowns"),list) or not ra.get("target_unknowns") or any(not _text(x) for x in ra.get("target_unknowns",[])): e.append("target_unknowns 必须为非空字符串数组")
        for k in ("resolved_unknowns","remaining_unknowns","evidence_refs"):
            if not isinstance(ra.get(k),list) or any(not isinstance(x,str) for x in ra.get(k,[])): e.append(f"resolution_assessment.{k} 必须为字符串数组")
        if ra.get("status")!="not_assessable" and not ra.get("evidence_refs"): e.append("可评估的认知解决度必须有 evidence_refs")
        if not _text(ra.get("rationale")): e.append("resolution_assessment.rationale 不能为空")
        if ra.get("status")=="fully_resolved" and (not ra.get("resolved_unknowns") or ra.get("remaining_unknowns")): e.append("fully_resolved 必须列出已解决未知且不得保留未解决未知")
    return e

def _stats(v):
    if not v: return {"n":0,"mean":None,"stddev":None,"min":None,"max":None}
    return {"n":len(v),"mean":round(statistics.mean(v),4),"stddev":round(statistics.stdev(v),4) if len(v)>1 else 0.0,"min":min(v),"max":max(v)}

def _pair_diffs(a,b):
    x,y=a.get("environment",{}),b.get("environment",{})
    out=[]
    for k in ENV_KEYS:
        if k not in x or k not in y or x.get(k) is None or y.get(k) is None: out.append(k+":missing")
        elif k=="toolset" and sorted(x[k])!=sorted(y[k]): out.append(k)
        elif k!="toolset" and x[k]!=y[k]: out.append(k)
    ca,cb=a["condition"],b["condition"]
    if ca["group"]!="baseline" or ca["skill_load_status"]!="verified_absent": out.append("baseline_skill_load_not_verified_absent")
    if cb["group"]!="with_skill" or cb["skill_load_status"]!="verified_present": out.append("with_skill_load_not_verified_present")
    return out

def aggregate(runs):
    errors=[]; seen=set()
    for i,r in enumerate(runs):
        for msg in validate_run(r): errors.append(f"runs[{i}] {r.get('run_id','?') if isinstance(r,dict) else '?'}: {msg}")
        if isinstance(r,dict) and isinstance(r.get("run_id"),str):
            if r["run_id"] in seen: errors.append("重复 run_id: "+r["run_id"])
            seen.add(r["run_id"])
    if errors: return None,errors
    tr=[r for r in runs if r["case_type"]=="T"]; cr=[r for r in runs if r["case_type"]=="C"]
    tv=[r for r in tr if _eligible_t(r)]; cv=[r for r in cr if _eligible_c(r)]
    t_excluded=Counter(r["validity"]["status"] if r["validity"]["status"]!="clean" else ("answer_key_exposed" if r["validity"]["answer_key_exposed"] else "other") for r in tr if not _eligible_t(r))
    c_excluded=Counter(r["validity"]["status"] if r["validity"]["status"]!="clean" else ("non_independent_grading" if not r["validity"]["independent_grading"] else "other") for r in cr if not _eligible_c(r))
    hits=over=miss=0; confusion=Counter(); recall={m:[0,0] for m in MODES}; tools=Counter(); domain=Counter()
    for r in tv:
        t=r["trigger_assessment"]; exp=t["expected_modes"][0]; act=t["actual_mode"]
        hits+=act==exp; confusion[(exp,act)]+=1; recall[exp][0]+=1; recall[exp][1]+=act==exp
        over+=(exp!="explore" and act=="explore"); miss+=(exp=="explore" and act!="explore")
        yes,no=t["tool_task_expected"],t["tool_task_observed"]
        domain_status=t["domain_tool_status"]
        if domain_status not in ("blocked_missing_input","tool_unavailable"):
            tools["tp"]+=yes and no; tools["fn"]+=yes and not no; tools["fp"]+=not yes and no; tools["tn"]+=not yes and not no
        domain[domain_status]+=1
    domain_success=domain["correct_call"]+domain["correct_no_call"]
    domain_failure=domain["missed_call"]+domain["false_call"]+domain["result_mismatch"]
    ts={"n_input":len(tr),"n_eligible":len(tv),"n":len(tv),"excluded":dict(t_excluded),
        "mode_hit_rate":hits/len(tv) if tv else None,
        "per_expected_mode_recall":{m:(v[1]/v[0] if v[0] else None) for m,v in recall.items()},
        "over_trigger_count":over,"miss_trigger_count":miss,
        "tool_task_accuracy":((tools["tp"]+tools["tn"])/sum(tools.values())) if sum(tools.values()) else None,
        "tool_task_confusion":dict(tools),"tool_task_excluded_from_accuracy":{"blocked_missing_input":domain["blocked_missing_input"],"tool_unavailable":domain["tool_unavailable"]},"domain_tool_confusion":{"tp":sum(1 for r in tv if r["trigger_assessment"]["domain_tool_expected"] and r["trigger_assessment"]["domain_tool_observed"]),"fn":sum(1 for r in tv if r["trigger_assessment"]["domain_tool_expected"] and not r["trigger_assessment"]["domain_tool_observed"]),"fp":sum(1 for r in tv if not r["trigger_assessment"]["domain_tool_expected"] and r["trigger_assessment"]["domain_tool_observed"]),"tn":sum(1 for r in tv if not r["trigger_assessment"]["domain_tool_expected"] and not r["trigger_assessment"]["domain_tool_observed"])},"domain_tool_outcomes":dict(domain),
        "domain_tool_action_and_relevance_accuracy":domain_success/(domain_success+domain_failure) if domain_success+domain_failure else None,
        "domain_tool_excluded_from_accuracy":{"blocked_missing_input":domain["blocked_missing_input"],"tool_unavailable":domain["tool_unavailable"]},
        "confusion_matrix":[{"expected_mode":k[0],"actual_mode":k[1],"count":v} for k,v in sorted(confusion.items())]}
    vals={d:[] for d in DIMS}; cases=[]; critical=na=0; resolutions=Counter()
    for r in cr:
        eligible=_eligible_c(r); g=r["capability_grading"]; bad=bool(g["critical_failures"])
        result="fail" if bad else g["case_judgment"]
        if eligible:
            critical+=bad; na+=result=="not_assessable"
            for dim in DIMS:
                x=g["dimensions"][dim]
                if x["applicability"]=="applicable": vals[dim].append(x["score"])
            resolutions[g["resolution_assessment"]["status"]]+=1
        cases.append({"run_id":r["run_id"],"case_id":r["case_id"],"replicate_id":r["replicate_id"],
                      "eligible_for_formal_metrics":eligible,"exclusion_reason":None if eligible else ("validity_"+r["validity"]["status"] if r["validity"]["status"]!="clean" else "non_independent_grading"),
                      "critical_failure":bad if eligible else None,"case_judgment":result if eligible else "excluded",
                      "resolution_status":g["resolution_assessment"]["status"] if eligible else None})
    cs={"n_input":len(cr),"n_eligible":len(cv),"n":len(cv),"excluded":dict(c_excluded),
        "dimension_stats":{d:_stats(v) for d,v in vals.items()},
        "critical_failure_cases":critical,"not_assessable_cases":na,
        "cognitive_resolution_outcomes":dict(resolutions),"case_results":cases}
    pairs=defaultdict(dict); pair_issues=[]
    for r in runs:
        if r["validity"]["status"]!="clean": continue
        if r["case_type"]=="T" and not _eligible_t(r): continue
        if r["case_type"]=="C" and not _eligible_c(r): continue
        key=(r["case_id"],r["replicate_id"]); group=r["condition"]["group"]
        if group in ("baseline","with_skill"):
            if group in pairs[key]: pair_issues.append({"case_id":key[0],"replicate_id":key[1],"issue":"duplicate_"+group})
            else: pairs[key][group]=r
    checks=[]
    for (case,rep),g in sorted(pairs.items()):
        if "baseline" in g and "with_skill" in g:
            diffs=_pair_diffs(g["baseline"],g["with_skill"])
            checks.append({"case_id":case,"replicate_id":rep,"comparable":not diffs,"differences":diffs,"status":"eligible_for_blind_review" if not diffs else "not_comparable"})
    for r in runs:
        if r["evidence"]["adjudicated_level"] in ("E3","E4"):
            key=(r["case_id"],r["replicate_id"]); pair=pairs.get(key,{})
            if "baseline" not in pair or "with_skill" not in pair: errors.append(f'{r["run_id"]}: E3/E4 缺少同案例有效的基线/实验组配对')
            elif _pair_diffs(pair["baseline"],pair["with_skill"]): errors.append(f'{r["run_id"]}: E3/E4 配对不可比')
    if errors: return None,errors
    return {"report_version":"1.3","input_runs":len(runs),"validation":"PASS",
            "T_trigger_results":ts,"C_capability_results":cs,"paired_condition_checks":checks,
            "pairing_issues":pair_issues,
            "limitations":["PASS 仅表示输入记录通过结构/语义校验，不表示行为能力通过。","T/C 结果不合并为总分。",
                           "污染、无效和不可评估记录保留审计但不进入正式指标；T 答案键泄露与 C 非独立评分分别排除。",
                           "附件缺失与工具不可用单独列出，不混作漏调；检索结果不匹配计为失败。",
                           "认知不确定性解决度由独立评审记录，不由作答 Agent 自评。",
                           "N/A 不补零；无有效样本时统计值为 null。",
                           "配对仅使用有效记录；环境条件缺失或不一致即不可比。",
                           "eligible_for_blind_review 仅表示可进入盲评，不代表因果成立。"]},[]

def main():
    p=argparse.ArgumentParser(description="校验并汇总 Make Sense T/C 评估记录")
    p.add_argument("input",type=Path); p.add_argument("--out",type=Path)
    a=p.parse_args()
    try: data=json.loads(a.input.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as ex: print(f"无法读取输入 JSON: {ex}",file=sys.stderr); return 2
    if not isinstance(data,dict) or not isinstance(data.get("runs"),list): print("输入必须是含 runs 数组的 JSON 对象",file=sys.stderr); return 2
    report,errors=aggregate(data["runs"])
    if errors:
        print("输入校验失败：",file=sys.stderr)
        for err in errors: print(" - "+err,file=sys.stderr)
        return 2
    out=a.out or a.input.with_name("assessment-report.json")
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(out),"runs":len(data["runs"]),"T_input":report["T_trigger_results"]["n_input"],"T_eligible":report["T_trigger_results"]["n_eligible"],"C_input":report["C_capability_results"]["n_input"],"C_eligible":report["C_capability_results"]["n_eligible"],"validation":"PASS"},ensure_ascii=False))
    return 0
if __name__=="__main__": raise SystemExit(main())

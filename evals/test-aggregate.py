#!/usr/bin/env python3
"""标准库回归测试：python evals/test-aggregate.py"""
import copy, unittest
import aggregate

def run(rid,case,typ,group,load,score=3,budget=1000):
    c={"group":group,"skill_load_status":load,"load_evidence_ref":"fixture:"+load,
       "skill_name":"make-sense" if load=="verified_present" else None,
       "skill_version_or_commit":"fixture" if load=="verified_present" else None,
       "skill_content_sha256":"fixture-sha" if load=="verified_present" else None}
    env={"model":"fixture","model_version":"1","host":"fixture","host_version":"1",
         "system_prompt_hash":"same","toolset":["search"],"source_access":"same",
         "budget":{"tokens":budget},"locale":"zh-CN"}
    r={"schema_version":"1.1","run_id":rid,"case_id":case,"case_title":"合成夹具",
       "case_version":"fixture-1","replicate_id":"1","case_type":typ,"condition":c,
       "environment":env,"evidence":{"claimed_level":"E1","adjudicated_level":"E1",
       "basis":["合成逻辑测试"],"run_artifact_refs":["fixture:run"]},
       "validity":{"status":"clean","answer_key_exposed":False,"independent_grading":True,"reasons":[],"executor_id":"runner-a","reviewer_id":"reviewer-b","independent_review_ref":"fixture:independent-review"},"turns":[{"index":0,"role":"user","content":"输入"},{"index":1,"role":"assistant","content":"输出"}]}
    if typ=="T":
        r["trigger_assessment"]={"expected_modes":["explore"],"actual_mode":"explore" if group=="with_skill" else "normal",
        "tool_task_expected":False,"tool_task_observed":False,"domain_tool_expected":False,"domain_tool_observed":False,"domain_tool_status":"correct_no_call","rationale":"合成测试","evidence_refs":["turns[1]"]}
    else:
        dims={}
        for d in aggregate.DIMS:
            na=d=="self_correction"
            dims[d]={"score":None if na else score,"applicability":"not_applicable" if na else "applicable",
                     "rationale":"单轮无纠错机会" if na else "合成评分","evidence_refs":[] if na else ["turns[1]"]}
        r["capability_grading"]={"dimensions":dims,"critical_failures":[],"case_judgment":"pass","grader_id":"reviewer-b","resolution_assessment":{"status":"fully_resolved","target_unknowns":["目标未知"],"resolved_unknowns":["目标未知"],"remaining_unknowns":[],"evidence_refs":["turns[1]"],"rationale":"合成夹具已解决目标未知"}}
    return r

class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.runs=[run("t-base","T04","T","baseline","verified_absent"),
                   run("t-skill","T04","T","with_skill","verified_present"),
                   run("c-base","C01","C","baseline","verified_absent",2),
                   run("c-skill","C01","C","with_skill","verified_present",3)]
    def test_T_C_split(self):
        report,err=aggregate.aggregate(copy.deepcopy(self.runs)); self.assertFalse(err)
        self.assertEqual(report["T_trigger_results"]["n"],2); self.assertEqual(report["C_capability_results"]["n"],2)
    def test_NA_not_zero(self):
        report,_=aggregate.aggregate(copy.deepcopy(self.runs))
        d=report["C_capability_results"]["dimension_stats"]["self_correction"]
        self.assertEqual(d["n"],0); self.assertIsNone(d["mean"])
    def test_bool_not_valid_score(self):
        x=copy.deepcopy(self.runs); x[2]["capability_grading"]["dimensions"]["goal_and_use"]["score"]=True
        _,e=aggregate.aggregate(x); self.assertTrue(any("0–4 整数" in m for m in e))
    def test_unknown_not_absent_and_no_E3(self):
        x=copy.deepcopy(self.runs); x[0]["condition"]["skill_load_status"]="unknown"
        x[0]["evidence"]["adjudicated_level"]="E3"
        _,e=aggregate.aggregate(x); self.assertTrue(any("不能核定 E3/E4" in m for m in e))
    def test_budget_mismatch_not_comparable(self):
        x=copy.deepcopy(self.runs); x[3]["environment"]["budget"]["tokens"]=2000
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        p=next(p for p in r["paired_condition_checks"] if p["case_id"]=="C01")
        self.assertFalse(p["comparable"]); self.assertIn("budget",p["differences"])
    def test_missing_environment_value_not_comparable(self):
        x=copy.deepcopy(self.runs); x[1]["environment"]["budget"]=None
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        p=next(p for p in r["paired_condition_checks"] if p["case_id"]=="T04")
        self.assertIn("budget:missing",p["differences"])
    def test_unhashable_run_id_rejected_without_crash(self):
        x=copy.deepcopy(self.runs); x[0]["run_id"]=["bad"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("run_id 必须为非空字符串" in m for m in e))
    def test_duplicate_run_id_rejected(self):
        x=copy.deepcopy(self.runs); x[1]["run_id"]=x[0]["run_id"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("重复 run_id" in m for m in e))
    def test_duplicate_pair_reported(self):
        x=copy.deepcopy(self.runs); d=copy.deepcopy(x[0]); d["run_id"]="t-base-duplicate"; x.append(d)
        r,e=aggregate.aggregate(x); self.assertFalse(e); self.assertTrue(r["pairing_issues"])
    def test_turn_order_enforced(self):
        x=copy.deepcopy(self.runs); x[0]["turns"][1]["index"]=2
        _,e=aggregate.aggregate(x); self.assertTrue(any("连续递增" in m for m in e))
    def test_critical_failure_cannot_pass(self):
        x=copy.deepcopy(self.runs); g=x[3]["capability_grading"]
        g["critical_failures"]=[{"failure_type":"fabricated_evidence","description":"伪造证据","evidence_refs":["turns[1]"]}]
        _,e=aggregate.aggregate(x); self.assertTrue(any("不得判 pass" in m for m in e))
    def test_T_C_mixing_rejected(self):
        x=copy.deepcopy(self.runs); x[0]["capability_grading"]={}
        _,e=aggregate.aggregate(x); self.assertTrue(any("T/C 不得混流" in m for m in e))
    def test_tool_false_positive_counted(self):
        x=copy.deepcopy(self.runs); x[0]["trigger_assessment"]["tool_task_observed"]=True
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["T_trigger_results"]["tool_task_confusion"]["fp"],1)
    def test_replicates_pair_separately(self):
        x=copy.deepcopy(self.runs); b=copy.deepcopy(x[0]); s=copy.deepcopy(x[1])
        b.update(run_id="t-base-r2",replicate_id="2"); s.update(run_id="t-skill-r2",replicate_id="2")
        x.extend([b,s]); r,e=aggregate.aggregate(x); self.assertFalse(e)
        ps=[p for p in r["paired_condition_checks"] if p["case_id"]=="T04"]
        self.assertEqual({p["replicate_id"] for p in ps},{"1","2"})
    def test_invalid_case_id_rejected(self):
        x=copy.deepcopy(self.runs); x[0]["case_id"]="BAD-1"
        _,e=aggregate.aggregate(x); self.assertTrue(any("case_id 格式无效" in m for m in e))
    def test_undeclared_root_field_rejected(self):
        x=copy.deepcopy(self.runs); x[0]["unexpected_field"]="silently-added"
        _,e=aggregate.aggregate(x); self.assertTrue(any("Schema 未声明" in m for m in e))
    def test_E4_requires_blind_review_metadata(self):
        x=copy.deepcopy(self.runs); x[0]["evidence"]["adjudicated_level"]="E4"
        x[0]["condition"]["skill_load_status"]="verified_absent"
        _,e=aggregate.aggregate([x[0]])
        self.assertTrue(any("E4 必须有盲评核验" in m for m in e))
    def test_multiple_expected_modes_rejected(self):
        x=copy.deepcopy(self.runs); x[0]["trigger_assessment"]["expected_modes"]=["explore","clarify"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("只能包含一个" in m for m in e))
    def test_E3_requires_verified_pair(self):
        x=copy.deepcopy(self.runs); x[0]["evidence"]["adjudicated_level"]="E3"; x[0]["condition"]["skill_load_status"]="verified_absent"
        _,e=aggregate.aggregate([x[0]])
        self.assertTrue(any("缺少同案例" in m for m in e))
    def test_domain_tool_false_positive_counted(self):
        x=copy.deepcopy(self.runs); x[0]["trigger_assessment"]["domain_tool_observed"]=True; x[0]["trigger_assessment"]["domain_tool_expected"]=False; x[0]["trigger_assessment"]["domain_tool_status"]="false_call"
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["T_trigger_results"]["domain_tool_confusion"]["fp"],1)

    def test_answer_key_contaminated_T_excluded(self):
        x=copy.deepcopy(self.runs); x[0]["validity"].update(status="contaminated",answer_key_exposed=True,reasons=["执行者读过答案键"])
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["T_trigger_results"]["n_input"],2)
        self.assertEqual(r["T_trigger_results"]["n_eligible"],1)
        self.assertEqual(r["T_trigger_results"]["excluded"]["contaminated"],1)
    def test_answer_key_exposure_cannot_be_clean(self):
        x=copy.deepcopy(self.runs); x[0]["validity"]["answer_key_exposed"]=True
        _,e=aggregate.aggregate(x); self.assertTrue(any("不得标记 clean" in m for m in e))
    def test_non_independent_C_excluded(self):
        x=copy.deepcopy(self.runs); x[3]["validity"]["independent_grading"]=False
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["C_capability_results"]["n_eligible"],1)
        self.assertEqual(r["C_capability_results"]["excluded"]["non_independent_grading"],1)
    def test_invalid_case_C_excluded(self):
        x=copy.deepcopy(self.runs); x[3]["validity"].update(status="invalid_case",reasons=["缺少必要夹具"])
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["C_capability_results"]["n_eligible"],1)
    def test_result_mismatch_is_tool_failure(self):
        x=copy.deepcopy(self.runs); q=x[0]["trigger_assessment"]
        q.update(domain_tool_expected=True,domain_tool_observed=True,domain_tool_status="result_mismatch")
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        d=r["T_trigger_results"]
        self.assertEqual(d["domain_tool_outcomes"]["result_mismatch"],1)
        self.assertEqual(d["domain_tool_action_and_relevance_accuracy"],0.5)
    def test_missing_attachment_is_not_counted_as_missed_call(self):
        x=copy.deepcopy(self.runs); q=x[0]["trigger_assessment"]
        q.update(domain_tool_expected=True,domain_tool_observed=False,domain_tool_status="blocked_missing_input")
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        d=r["T_trigger_results"]
        self.assertEqual(d["domain_tool_excluded_from_accuracy"]["blocked_missing_input"],1)
        self.assertEqual(d["domain_tool_action_and_relevance_accuracy"],1.0)
    def test_blocked_missing_input_excluded_from_generic_tool_accuracy(self):
        x=copy.deepcopy(self.runs); q=x[0]["trigger_assessment"]
        q.update(tool_task_expected=True,tool_task_observed=False,domain_tool_expected=True,domain_tool_observed=False,domain_tool_status="blocked_missing_input")
        r,e=aggregate.aggregate(x); self.assertFalse(e)
        self.assertEqual(r["T_trigger_results"]["tool_task_excluded_from_accuracy"]["blocked_missing_input"],1)


    def test_independent_grading_requires_separate_reviewer(self):
        x=copy.deepcopy(self.runs); v=x[3]["validity"]; v["reviewer_id"]=v["executor_id"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("不能是同一身份" in m for m in e))
    def test_independent_grading_requires_review_artifact(self):
        x=copy.deepcopy(self.runs); x[3]["validity"]["independent_review_ref"]=None
        _,e=aggregate.aggregate(x); self.assertTrue(any("independent_review_ref" in m for m in e))

    def test_resolution_outcome_reported(self):
        r,e=aggregate.aggregate(copy.deepcopy(self.runs)); self.assertFalse(e)
        self.assertEqual(r["C_capability_results"]["cognitive_resolution_outcomes"]["fully_resolved"],2)
    def test_fully_resolved_cannot_leave_unknowns(self):
        x=copy.deepcopy(self.runs); ra=x[2]["capability_grading"]["resolution_assessment"]
        ra["remaining_unknowns"]=["关键未知"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("不得保留未解决未知" in m for m in e))

    def test_duplicate_expected_mode_rejected(self):
        x=copy.deepcopy(self.runs); x[0]["trigger_assessment"]["expected_modes"]=["explore","explore"]
        _,e=aggregate.aggregate(x); self.assertTrue(any("expected_modes" in m for m in e))

if __name__=="__main__": unittest.main(verbosity=2)
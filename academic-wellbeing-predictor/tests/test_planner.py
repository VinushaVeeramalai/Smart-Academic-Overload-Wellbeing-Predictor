from src.ml.study_planner import generate_plan
+
+def test_planner_output():
+    subjects = [{'name':'Math','difficulty':5,'deadline_days':2},{'name':'Hist','difficulty':3,'deadline_days':10}]
+    plan = generate_plan(subjects, available_hours_per_day=4, risk_band='Medium')
+    assert isinstance(plan, list) and len(plan)==7
+    for d in plan:
+        assert 'day' in d and 'sessions' in d
+
*** End Patch
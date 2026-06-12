def generate_recommendations(features: dict, risk_band: str):
+    recs = []
+    # Basic rules
+    if features.get('sleep_deficit', 0) > 1:
+        recs.append({'title':'Improve Sleep','text':'Aim for 7+ hours; wind down 1h before bed.'})
+    if features.get('workload_index', 0) > 1:
+        recs.append({'title':'Break Down Tasks','text':'Split large assignments into 25–50 minute blocks.'})
+    if features.get('missed_deadlines_week', 0) > 0:
+        recs.append({'title':'Deadline Review','text':'Use a short weekly review to catch missed deadlines.'})
+    if features.get('recovery_score', 0) < 1:
+        recs.append({'title':'Recovery','text':'Add light exercise or social time to boost recovery.'})
+
+    # risk-based nudges
+    if risk_band in ('High','Critical'):
+        recs.insert(0, {'title':'Reduce Load','text':'Consider lowering coursework load and scheduling rest days.'})
+    if not recs:
+        recs.append({'title':'Maintain','text':'Keep current routines; monitor weekly stress.'})
+    return recs
+
*** End Patch
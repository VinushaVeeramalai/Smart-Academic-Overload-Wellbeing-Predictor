import os
+import tempfile
+from src.ml.burnout_model import build_regressor, build_classifier
+import pandas as pd
+
+def test_models_build_and_predict():
+    reg = build_regressor()
+    clf = build_classifier()
+    # create tiny sample
+    df = pd.DataFrame({
+        'assignments_due':[1], 'daily_study_hours':[2.0], 'sleep_hours':[7.0], 'social_hours':[1.0],
+        'extracurricular_count':[0], 'days_to_next_exam':[7], 'missed_deadlines_week':[0], 'physical_activity_hrs':[0.5], 'perceived_stress_self':[3],
+        'workload_index':[0.14], 'sleep_deficit':[0], 'recovery_score':[1.5]
+    })
+    # fit minimal
+    reg.fit(df[[c for c in df.columns if c!='stress_score']], [10])
+    pred = reg.predict(df)
+    assert len(pred)==1
+
*** End Patch
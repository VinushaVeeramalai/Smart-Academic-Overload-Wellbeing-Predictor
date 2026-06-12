# Smart Academic Overload & Wellbeing Predictor
+
+Setup
+```
+python -m venv venv
+venv\Scripts\activate
+pip install -r requirements.txt
+```
+
+Train models
+```
+python train.py
+```
+
+Run server
+```
+python -m src.app
+```
+
+API examples
+```
+curl -X POST http://127.0.0.1:5000/api/predict -H "Content-Type: application/json" -d '{"user_id":"u","assignments_due":3,"daily_study_hours":3,"sleep_hours":6,"social_hours":1,"extracurricular_count":1,"days_to_next_exam":14,"missed_deadlines_week":0,"physical_activity_hrs":0.5,"perceived_stress_self":3}'
+
+curl -X POST http://127.0.0.1:5000/api/plan -H "Content-Type: application/json" -d '{"user_id":"u","subjects":[{"name":"Math","difficulty":5,"deadline_days":3}],"available_hours":4,"risk_band":"Medium"}'
+```
+
*** End Patch
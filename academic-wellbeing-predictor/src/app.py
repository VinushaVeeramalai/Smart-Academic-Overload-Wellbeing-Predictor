from flask import Flask, request, jsonify, render_template
+import os
+import datetime
+from src.ml.burnout_model import load_models, prepare, FEATURE_COLS
+from src.db.database import init_db, save_prediction, get_history
+from src.utils.recommendations import generate_recommendations
+from src.ml.study_planner import generate_plan
+from src.ml.trend_forecaster import forecast
+
+app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '..', 'templates'), static_folder=os.path.join(os.path.dirname(__file__), '..', 'static'))
+
+MODELS_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
+DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'predictions.db')
+
+init_db(DB_PATH)
+regressor = None
+classifier = None
+try:
+    regressor, classifier = load_models(MODELS_DIR)
+except Exception:
+    print('Models not loaded yet; train models first or run train.py')
+
+@app.route('/')
+def index():
+    return render_template('index.html')
+
+@app.route('/api/predict', methods=['POST'])
+def api_predict():
+    data = request.get_json()
+    user_id = data.get('user_id','anonymous')
+    df = {k: data.get(k) for k in ['assignments_due','daily_study_hours','sleep_hours','social_hours','extracurricular_count','days_to_next_exam','missed_deadlines_week','physical_activity_hrs','perceived_stress_self']}
+    # compute derived
+    tmp = {**df}
+    tmp['workload_index'] = tmp['assignments_due'] * (1.0 / max(tmp['days_to_next_exam'],1))
+    tmp['sleep_deficit'] = max(0, 7 - tmp['sleep_hours'])
+    tmp['recovery_score'] = tmp['physical_activity_hrs'] + tmp['social_hours'] - tmp['sleep_deficit']
+
+    # predict
+    if regressor is None or classifier is None:
+        return jsonify({'error':'Models not trained'}), 500
+    import pandas as pd
+    X = pd.DataFrame([tmp])[FEATURE_COLS]
+    stress_score = float(regressor.predict(X)[0])
+    risk_band = str(classifier.predict(X)[0])
+    # confidence from classifier prob
+    probs = classifier.predict_proba(X)[0]
+    # find index of predicted class
+    idx = list(classifier.classes_).index(risk_band)
+    confidence = float(probs[idx])
+
+    recs = generate_recommendations(tmp, risk_band)
+    out = {'stress_score': round(stress_score,2), 'risk_band': risk_band, 'confidence': round(confidence,2), 'recommendations': recs}
+    return jsonify(out)
+
+@app.route('/api/plan', methods=['POST'])
+def api_plan():
+    data = request.get_json()
+    user_id = data.get('user_id','anonymous')
+    subjects = data.get('subjects', [])
+    available_hours = float(data.get('available_hours', 4.0))
+    risk_band = data.get('risk_band','Medium')
+    plan = generate_plan(subjects, available_hours, risk_band)
+    return jsonify({'plan': plan})
+
+@app.route('/api/history/', methods=['GET'])
+def api_history():
+    h = get_history()
+    return jsonify(h)
+
+@app.route('/api/trend/', methods=['GET'])
+def api_trend():
+    user_id = request.args.get('user_id')
+    res = forecast(DB_PATH, user_id)
+    return jsonify(res)
+
+@app.route('/api/session', methods=['POST'])
+def api_session():
+    data = request.get_json()
+    user_id = data.get('user_id','anonymous')
+    timestamp = data.get('timestamp') or datetime.datetime.utcnow().isoformat()
+    stress_score = data.get('stress_score')
+    risk_band = data.get('risk_band')
+    workload_index = data.get('workload_index')
+    sleep_deficit = data.get('sleep_deficit')
+    recovery_score = data.get('recovery_score')
+    save_prediction(user_id, timestamp, stress_score, risk_band, workload_index, sleep_deficit, recovery_score, DB_PATH)
+    return jsonify({'saved':True})
+
+if __name__ == '__main__':
+    app.run(debug=True)
+
*** End Patch
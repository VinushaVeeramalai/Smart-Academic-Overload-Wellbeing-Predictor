import sqlite3
+import os
+from typing import List, Dict
+
+DEFAULT_DB = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'predictions.db')
+
+def get_conn(db_path=None):
+    if db_path is None:
+        db_path = DEFAULT_DB
+    os.makedirs(os.path.dirname(db_path), exist_ok=True)
+    return sqlite3.connect(db_path)
+
+def init_db(db_path=None):
+    conn = get_conn(db_path)
+    cur = conn.cursor()
+    cur.execute('''
+    CREATE TABLE IF NOT EXISTS predictions (
+      id INTEGER PRIMARY KEY AUTOINCREMENT,
+      user_id TEXT,
+      timestamp TEXT,
+      stress_score REAL,
+      risk_band TEXT,
+      workload_index REAL,
+      sleep_deficit REAL,
+      recovery_score REAL
+    )
+    ''')
+    conn.commit()
+    conn.close()
+
+def save_prediction(user_id, timestamp, stress_score, risk_band, workload_index, sleep_deficit, recovery_score, db_path=None):
+    conn = get_conn(db_path)
+    cur = conn.cursor()
+    cur.execute('''INSERT INTO predictions (user_id,timestamp,stress_score,risk_band,workload_index,sleep_deficit,recovery_score)
+    VALUES (?,?,?,?,?,?,?)''', (user_id, timestamp, stress_score, risk_band, workload_index, sleep_deficit, recovery_score))
+    conn.commit()
+    conn.close()
+
+def get_history(user_id=None, db_path=None):
+    conn = get_conn(db_path)
+    cur = conn.cursor()
+    if user_id:
+        cur.execute('SELECT timestamp, stress_score, risk_band FROM predictions WHERE user_id=? ORDER BY id', (user_id,))
+    else:
+        cur.execute('SELECT timestamp, stress_score, risk_band FROM predictions ORDER BY id')
+    rows = cur.fetchall()
+    conn.close()
+    return [{'timestamp': r[0], 'stress_score': r[1], 'risk_band': r[2]} for r in rows]
+
*** End Patch
import sqlite3
import numpy as np
from sklearn.linear_model import LinearRegression
from typing import Dict, Any, List

def load_history(db_path, user_id=None):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    if user_id:
        cur.execute('SELECT timestamp, stress_score FROM predictions WHERE user_id=? ORDER BY id', (user_id,))
    else:
        cur.execute('SELECT timestamp, stress_score FROM predictions ORDER BY id')
    rows = cur.fetchall()
    conn.close()
    return rows

def forecast(db_path, user_id=None):
    rows = load_history(db_path, user_id)
    scores = [r[1] for r in rows]
    if len(scores) < 3:
        return {'slope': 0.0, 'intercept': 0.0, 'forecast': [], 'trend_direction': 'stable'}
    y = np.array(scores)
    X = np.arange(len(y)).reshape(-1,1)
    model = LinearRegression()
    model.fit(X, y)
    slope = float(model.coef_[0])
    intercept = float(model.intercept_)
    future_X = np.arange(len(y), len(y)+7).reshape(-1,1)
    forecast = model.predict(future_X).tolist()
    if slope < -0.1:
        direction = 'improving'
    elif slope > 0.1:
        direction = 'worsening'
    else:
        direction = 'stable'
    return {'slope': slope, 'intercept': intercept, 'forecast': forecast, 'trend_direction': direction}

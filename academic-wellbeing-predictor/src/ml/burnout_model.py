import os
import joblib
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, classification_report

FEATURE_COLS = [
    'assignments_due', 'daily_study_hours', 'sleep_hours', 'social_hours',
    'extracurricular_count', 'days_to_next_exam', 'missed_deadlines_week',
    'physical_activity_hrs', 'perceived_stress_self',
    'workload_index', 'sleep_deficit', 'recovery_score'
]

def build_regressor():
    return Pipeline([
        ('scaler', StandardScaler()),
        ('reg', LinearRegression())
    ])

def build_classifier():
    return LogisticRegression(C=1.0, max_iter=500)

def prepare(df):
    # Ensure derived features exist
    df = df.copy()
    df['workload_index'] = df['assignments_due'] * (1.0 / df['days_to_next_exam'].replace(0,1))
    df['sleep_deficit'] = (7 - df['sleep_hours']).clip(lower=0)
    df['recovery_score'] = df['physical_activity_hrs'] + df['social_hours'] - df['sleep_deficit']
    return df

def band_from_score(score):
    if score < 25:
        return 'Low'
    if score < 50:
        return 'Medium'
    if score < 75:
        return 'High'
    return 'Critical'

def train_and_save(csv_path, models_dir='models'):
    os.makedirs(models_dir, exist_ok=True)
    df = pd.read_csv(csv_path)
    df = prepare(df)
    X = df[FEATURE_COLS]
    y_reg = df['stress_score']
    y_clf = df['stress_score'].apply(band_from_score)

    X_train, X_test, y_train_reg, y_test_reg, y_train_clf, y_test_clf = train_test_split(
        X, y_reg, y_clf, test_size=0.2, random_state=42
    )

    reg = build_regressor()
    reg.fit(X_train, y_train_reg)
    preds = reg.predict(X_test)
    print('Regressor MAE:', mean_absolute_error(y_test_reg, preds))
    print('Regressor R2:', r2_score(y_test_reg, preds))

    clf = build_classifier()
    clf.fit(X_train, y_train_clf)
    clf_preds = clf.predict(X_test)
    print('Classifier Accuracy:', accuracy_score(y_test_clf, clf_preds))
    print('Classification Report:\n', classification_report(y_test_clf, clf_preds))

    joblib.dump(reg, os.path.join(models_dir, 'stress_regressor.pkl'))
    joblib.dump(clf, os.path.join(models_dir, 'risk_classifier.pkl'))
    print('Saved models to', models_dir)

def load_models(models_dir='models'):
    reg = joblib.load(os.path.join(models_dir, 'stress_regressor.pkl'))
    clf = joblib.load(os.path.join(models_dir, 'risk_classifier.pkl'))
    return reg, clf

if __name__ == '__main__':
    import sys
    csv = sys.argv[1] if len(sys.argv) > 1 else 'data/training_data.csv'
    train_and_save(csv)

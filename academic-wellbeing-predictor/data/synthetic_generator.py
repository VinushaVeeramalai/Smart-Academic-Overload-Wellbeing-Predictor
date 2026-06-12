import numpy as np
import pandas as pd
import os

rng = np.random.default_rng(42)

def generate_row(n=1):
    assignments_due = rng.integers(0, 21, size=n)
    daily_study_hours = rng.uniform(0, 16, size=n)
    sleep_hours = rng.uniform(2, 12, size=n)
    social_hours = rng.uniform(0, 8, size=n)
    extracurricular_count = rng.integers(0, 11, size=n)
    days_to_next_exam = rng.integers(0, 91, size=n)
    missed_deadlines_week = rng.integers(0, 11, size=n)
    physical_activity_hrs = rng.uniform(0, 4, size=n)
    perceived_stress_self = rng.integers(1, 11, size=n)

    workload_index = assignments_due * (1.0 / np.maximum(days_to_next_exam, 1))
    sleep_deficit = np.maximum(0, 7 - sleep_hours)
    recovery_score = physical_activity_hrs + social_hours - sleep_deficit

    # Base stress correlates
    stress = (
        15.0 * workload_index
        + 8.0 * sleep_deficit
        + 5.0 * missed_deadlines_week
        - 6.0 * recovery_score
        - 2.0 * sleep_hours
        + 3.0 * perceived_stress_self
    )
    # noise and scaling
    stress = stress + rng.normal(0, 5.0, size=n)
    stress = np.clip(stress, 0, 100)

    df = pd.DataFrame({
        'assignments_due': assignments_due,
        'daily_study_hours': daily_study_hours,
        'sleep_hours': sleep_hours,
        'social_hours': social_hours,
        'extracurricular_count': extracurricular_count,
        'days_to_next_exam': days_to_next_exam,
        'missed_deadlines_week': missed_deadlines_week,
        'physical_activity_hrs': physical_activity_hrs,
        'perceived_stress_self': perceived_stress_self,
        'workload_index': workload_index,
        'sleep_deficit': sleep_deficit,
        'recovery_score': recovery_score,
        'stress_score': stress,
    })
    return df

def generate_and_save(n=2000, out_path=None):
    if out_path is None:
        out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'training_data.csv')
    out_path = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df = generate_row(n=n)
    df.to_csv(out_path, index=False)
    print(f'Saved synthetic dataset to {out_path} (n={n})')

if __name__ == '__main__':
    generate_and_save()

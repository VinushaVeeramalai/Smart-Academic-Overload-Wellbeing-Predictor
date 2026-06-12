from typing import List, Dict
+import math
+
+def prioritize(subjects):
+    # urgency × difficulty where urgency = 1 / max(deadline_days,1)
+    scored = []
+    for s in subjects:
+        urgency = 1.0 / max(s.get('deadline_days', 1), 1)
+        score = urgency * s.get('difficulty', 1)
+        scored.append((score, s))
+    scored.sort(key=lambda x: x[0], reverse=True)
+    return [s for _, s in scored]
+
+def generate_plan(subjects: List[Dict], available_hours_per_day: float, risk_band: str) -> List[Dict]:
+    days = [{'day': i+1, 'sessions': []} for i in range(7)]
+    subjects = [dict(s) for s in subjects][:5]
+    subjects_sorted = prioritize(subjects)
+
+    max_daily = available_hours_per_day
+    rest_day_idx = None
+    breaks = []
+    if risk_band in ('High', 'Critical'):
+        max_daily = min(max_daily, 6)
+        # force 2x30-min breaks (represented as sessions)
+        breaks = [0.5, 0.5]
+        rest_day_idx = 6  # make last day a rest day
+
+    # assign a simple greedy allocation: allocate hours per subject proportional to difficulty
+    total_difficulty = sum(s.get('difficulty',1) for s in subjects_sorted) or 1
+    # target total study hours over week
+    weekly_hours = max_daily * 7
+    allocated = {s['name']: weekly_hours * (s.get('difficulty',1)/total_difficulty) for s in subjects_sorted}
+
+    # distribute across days
+    for i in range(7):
+        if rest_day_idx is not None and i == rest_day_idx:
+            days[i]['sessions'].append({'subject': 'rest', 'hours': 24, 'type': 'rest'})
+            continue
+        remaining = max_daily
+        # add breaks first
+        for b in breaks:
+            if remaining >= b:
+                days[i]['sessions'].append({'subject': 'break', 'hours': b, 'type': 'rest'})
+                remaining -= b
+        # allocate sessions greedily to highest-priority subjects with remaining allocation
+        for s in subjects_sorted:
+            name = s['name']
+            if allocated.get(name,0) <= 0:
+                continue
+            take = min(remaining, allocated[name], 2.0)  # cap single session to 2h
+            if take <= 0:
+                continue
+            # choose type by difficulty
+            typ = 'deep_work' if s.get('difficulty',1) >=4 else 'practice' if s.get('difficulty',1) >=3 else 'review'
+            days[i]['sessions'].append({'subject': name, 'hours': round(take,2), 'type': typ})
+            allocated[name] -= take
+            remaining -= take
+            if remaining <= 0:
+                break
+
+    # ensure structure
+    for d in days:
+        if not d['sessions']:
+            d['sessions'].append({'subject': 'rest', 'hours': 0, 'type': 'rest'})
+
+    return days
+
+if __name__ == '__main__':
+    sample = [{'name':'Math','difficulty':5,'deadline_days':3},{'name':'History','difficulty':3,'deadline_days':10}]
+    plan = generate_plan(sample, 4.0, 'Medium')
+    for d in plan:
+        print(d)
+
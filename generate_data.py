from pathlib import Path
import random
import csv
rng = random.Random(42)
with (Path(__file__).parent / 'students.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['study_hours','attendance','previous_marks','final_marks'])
    for _ in range(300):
        h = round(rng.uniform(0,12),1)
        a = rng.randint(0,100)
        p = rng.randint(0,100)
        y = max(0,min(100, 5+2.5*h+0.25*a+0.4*p+rng.gauss(0,4)))
        writer.writerow([h,a,p,round(y,2)])

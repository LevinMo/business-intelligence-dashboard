"""Deterministische, synthetische Verkaufsdaten; keine Kundendaten."""
import csv, random, calendar
from pathlib import Path

def generate(path, seed=42):
    rng=random.Random(seed)
    products=[('Software','Analytics Basic',149,38),('Software','Analytics Pro',299,86),('Service','Onboarding',590,300),('Service','Support',119,65),('Hardware','Sensor Kit',219,135)]
    regions=['Süd','Nord','West','Ost']
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['order_id','date','region','category','product','customer_id','quantity','unit_price_cents','unit_cost_cents','discount_bps'])
        n=0
        for y in (2024,2025):
            for m in range(1,13):
                for _ in range(85+(m//3)*12+(y-2024)*20):
                    n+=1; cat,p,price,cost=rng.choice(products)
                    w.writerow([f'O{n:05}',f'{y}-{m:02}-{rng.randint(1,calendar.monthrange(y,m)[1]):02}',rng.choice(regions),cat,p,f'C{rng.randint(1,420):04}',rng.randint(1,6),price*100,cost*100,rng.choice([0,0,500,1000,1500])])
    return n

if __name__=='__main__':
    print(f'{generate(Path(__file__).parent / "data/sales.csv")} synthetic orders generated')

import csv, json, sqlite3, argparse
from pathlib import Path
BASE=Path(__file__).resolve().parent

def load(path):
    db=sqlite3.connect(':memory:'); db.row_factory=sqlite3.Row
    db.executescript((BASE/'sql/schema.sql').read_text())
    with Path(path).open(encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f))
    with db:
        db.executemany('INSERT INTO sales VALUES (?,?,?,?,?,?,?,?,?,?)',[[r[k] for k in ('order_id','date','region','category','product','customer_id','quantity','unit_price_cents','unit_cost_cents','discount_bps')] for r in rows])
    return db

def dataset(db):
    return [dict(r) for r in db.execute('SELECT order_id,substr(date,1,7) AS month,region,category,product,customer_id,revenue,cost FROM fact_sales ORDER BY date,order_id')]

def build(source,output):
    with load(source) as db:
        data=dataset(db)
    html=(BASE/'dashboard.template.html').read_text(encoding='utf-8').replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('<','\u003c'))
    output=Path(output); output.parent.mkdir(parents=True,exist_ok=True); output.write_text(html,encoding='utf-8')
    return len(data)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--source',default=BASE/'data/sales.csv'); p.add_argument('--output',default=BASE/'dashboard.html'); a=p.parse_args(); print(f'{build(a.source,a.output)} orders rendered to {a.output}')

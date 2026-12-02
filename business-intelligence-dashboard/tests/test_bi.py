import tempfile,unittest,csv
from pathlib import Path
from generate_data import generate
from build_dashboard import load, dataset, build
class TestBI(unittest.TestCase):
    def test_data_and_kpis(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'sales.csv'; n=generate(p)
            with load(p) as db:
                rows=dataset(db); self.assertEqual(len(rows),n)
                self.assertEqual(len({r['order_id'] for r in rows}),n)
                self.assertTrue(all(r['revenue']>=0 and r['cost']>=0 for r in rows))
                total=db.execute('SELECT SUM(revenue) FROM fact_sales').fetchone()[0]
                self.assertAlmostEqual(total,sum(r['revenue'] for r in rows),places=5)
            out=Path(d)/'dashboard.html'; self.assertEqual(build(p,out),n); self.assertNotIn('__DATA__',out.read_text())
    def test_discount(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'sales.csv'; p.write_text('order_id,date,region,category,product,customer_id,quantity,unit_price_cents,unit_cost_cents,discount_bps\nO1,2025-01-01,Süd,A,P,C1,2,10000,5000,1000\n')
            with load(p) as db:
                r=dataset(db)[0];self.assertEqual(r['revenue'],180);self.assertEqual(r['cost'],100)

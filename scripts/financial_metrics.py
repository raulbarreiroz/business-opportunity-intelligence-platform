"""MET-SYN-v1: exact synthetic metrics over validated financial snapshots."""
import sqlite3
from contextlib import closing
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from fractions import Fraction
from financial_synthetic import read

def ratio(n, d):
    if n is None or d is None or d <= 0:
        return None
    f = Fraction(n, d)
    return {"numerator": f.numerator, "denominator": f.denominator}

def calculate(workspace, digest, year, sector, *, authorized=False, start_year=None):
    if type(year) is not int or year not in (2023, 2024, 2025) or sector not in ("SYN-A", "SYN-B"):
        raise ValueError("SELECTION")
    if start_year is not None and (type(start_year) is not int or start_year not in (2023, 2024, 2025) or start_year >= year):
        raise ValueError("INTERVAL")
    source = read(workspace, digest, authorized=authorized)
    fields = ("entity_id","fiscal_year","sector_code","revenue_cents","net_income_cents","closing_assets_cents","closing_equity_cents","closing_liabilities_cents","employee_count")
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE f (entity TEXT, year INTEGER, sector TEXT, revenue INTEGER, profit INTEGER, assets INTEGER, equity INTEGER, liabilities INTEGER, employees INTEGER, PRIMARY KEY(entity,year))")
        db.executemany("INSERT INTO f VALUES (?,?,?,?,?,?,?,?,?)", [tuple(r[k] for k in fields) for r in source["rows"]])
        count, observed, total = db.execute("SELECT COUNT(DISTINCT entity),COUNT(revenue),SUM(revenue) FROM f WHERE year=? AND sector=?", (year,sector)).fetchone()
        rows = db.execute("SELECT entity,revenue,profit,assets,equity,liabilities,employees FROM f WHERE year=? AND sector=? ORDER BY entity", (year,sector)).fetchall()
        complete = count > 0 and count == observed and total > 0
        result = {"contract_version":"MET-SYN-v1","source_kind":"synthetic","financial_contract_version":source["contract_version"],"snapshot_sha256":digest,"sector_version":"SYN-SECTOR-v1","currency":"USD","statement_scope":"standalone","year":year,"sector":sector,"company_count":count,"revenue_cents":total,"coverage":{"observed":observed,"expected":count,"status":"EMPTY" if not count else "COMPLETE" if count==observed else "PARTIAL"},"hhi":ratio(sum(r[1]**2 for r in rows),total**2) if complete else None,"cr4":ratio(sum(sorted((r[1] for r in rows),reverse=True)[:4]),total) if complete else None,"companies":[]}
        for entity,rev,profit,assets,equity,liabilities,employees in rows:
            result["companies"].append({"entity_id":entity,"revenue_cents":rev,"roa":ratio(profit,assets),"roe":ratio(profit,equity),"net_margin":ratio(profit,rev),"debt_ratio":ratio(liabilities,assets),"revenue_cents_per_employee":ratio(rev,employees),"share":ratio(rev,total) if complete else None})
        if start_year is not None:
            initial_count = db.execute("SELECT COUNT(*) FROM f WHERE year=? AND sector=?", (start_year,sector)).fetchone()[0]
            matched, initial, final = db.execute("SELECT COUNT(*),SUM(a.revenue),SUM(b.revenue) FROM f a JOIN f b ON a.entity=b.entity AND a.sector=b.sector WHERE a.year=? AND b.year=? AND a.sector=? AND a.revenue IS NOT NULL AND b.revenue IS NOT NULL",(start_year,year,sector)).fetchone()
            n=year-start_year
            cagr=None
            if initial is not None and initial>0 and final>0:
                with localcontext() as ctx:
                    ctx.prec=50
                    ctx.rounding=ROUND_HALF_EVEN
                    cagr=str(((Decimal(final)/Decimal(initial))**(Decimal(1)/Decimal(n))-1).quantize(Decimal("0.000000000001")))
            result["growth"]={"start_year":start_year,"end_year":year,"initial_count":initial_count,"final_count":count,"matched_count":matched,"status":"EMPTY" if not matched else "COMPLETE" if matched==initial_count==count else "PARTIAL","initial_revenue_cents":initial,"final_revenue_cents":final,"annual_growth":ratio(final-initial,initial) if n==1 and matched else None,"cagr":cagr}
        return result

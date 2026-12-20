from pathlib import Path
import sqlite3,json,os
os.chdir(Path(__file__).parent)
db=sqlite3.connect(':memory:')
db.executescript(Path('case.sql').read_text())
def rows(sql):
    return list(db.execute(sql))
def snapshot():
    return rows('SELECT sku,bin,erp,counted,counted-erp FROM stock ORDER BY sku,bin')
def simulate(ref):
    with db:
        matches=rows("SELECT * FROM candidates")
        if len(matches)!=1 or matches[0][0]!=ref:
            return False
        _,sku,src,dst,qty,_,_=matches[0]
        for loc,delta in [(src,-qty),(dst,qty)]:
            db.execute('UPDATE stock SET erp=erp+? WHERE sku=? AND bin=?',(delta,sku,loc))
        db.execute("UPDATE transfers SET status='posted' WHERE ref=?",(ref,))
        if rows('SELECT * FROM exceptions'):
            raise ValueError('Reconciliation failed')
    return True
for query in Path('investigate.sql').read_text().split(';'):
    if query.strip(): print(rows(query))
before=snapshot()
assert not simulate('T103')
assert len(rows('SELECT * FROM exceptions'))==2
ok=simulate('T104')
after=snapshot()
assert ok and not simulate('T104') and snapshot()==after
assert sum(r[2] for r in before)==sum(r[2] for r in after)==65
assert all(r[2]==r[3] for r in after)
Path('index.html').write_text(Path('template.html').read_text().replace('DATA_HERE',json.dumps([before,after])))
print('PASS | posted transfer blocked, two exceptions, recovery, replay blocked, total preserved, all bins match')

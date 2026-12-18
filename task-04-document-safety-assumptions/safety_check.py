import csv
rows=list(csv.DictReader(open('practice-data.csv')))
assert len(rows)==24
assert all(0<float(r['voltage_v'])<=24 for r in rows)
assert all(float(r['resistance_ohm'])>0 and float(r['load_ohm'])>0 for r in rows)
print('PASS 24 cases within 0-24V, positive resistance')

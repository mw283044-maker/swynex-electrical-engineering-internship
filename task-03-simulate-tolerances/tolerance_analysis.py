import csv
def calc(v,r,rl):
 i=v/(r+rl); vl=v*rl/(r+rl); return i,vl,vl*i
rows=list(csv.DictReader(open('practice-data.csv'))); out=[]
for x in rows:
 v=float(x['voltage_v']); r=float(x['resistance_ohm']); tol=float(x['tolerance_pct'])/100; rl=float(x['load_ohm'])
 nom=calc(v,r,rl); lo=calc(v,r*(1-tol),rl); hi=calc(v,r*(1+tol),rl)  # lo R -> higher I/Vload
 out.append({**x,'r_min_ohm':round(r*(1-tol),2),'r_max_ohm':round(r*(1+tol),2),
 'i_nominal_a':f'{nom[0]:.6f}','i_min_a':f'{hi[0]:.6f}','i_max_a':f'{lo[0]:.6f}',
 'vload_nominal_v':f'{nom[1]:.4f}','vload_min_v':f'{hi[1]:.4f}','vload_max_v':f'{lo[1]:.4f}',
 'pload_nominal_w':f'{nom[2]:.6f}','pload_min_w':f'{hi[2]:.6f}','pload_max_w':f'{lo[2]:.6f}',
 'vload_variation_pct':f'{(lo[1]-hi[1])/nom[1]*100:.2f}'})
with open('tolerance-results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=out[0].keys());w.writeheader();w.writerows(out)
print(len(out)); print(out[0])

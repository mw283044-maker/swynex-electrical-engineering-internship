import csv, math
# Ideal low-voltage resistor network: Vs in series with R (resistance_ohm) feeding load RL (load_ohm) to ground.
# I = Vs/(R+RL); Vload = Vs*RL/(R+RL); VR = Vs*R/(R+RL); Pload=Vload*I
def simulate(v,r,rl):
    if v is None or r is None or rl is None: raise ValueError('missing input')
    if not (0 < v <= 24): raise ValueError('voltage outside 0-24V educational limit')
    if r<=0 or rl<=0: raise ValueError('resistance must be positive')
    i=v/(r+rl); vl=v*rl/(r+rl); vr=v*r/(r+rl)
    return i,vr,vl,vl*i,vr*i
if __name__=='__main__':
    rows=list(csv.DictReader(open('practice-data.csv')))
    out=[]
    for x in rows:
        i,vr,vl,pl,pr=simulate(float(x['voltage_v']),float(x['resistance_ohm']),float(x['load_ohm']))
        out.append({**x,'current_a':f'{i:.6f}','voltage_resistor_v':f'{vr:.4f}','voltage_load_v':f'{vl:.4f}','power_load_w':f'{pl:.6f}','power_resistor_w':f'{pr:.6f}'})
    with open('simulation-results.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=out[0].keys());w.writeheader();w.writerows(out)
    print(f'Simulated {len(out)} cases')
    for x in out[:3]: print(x)

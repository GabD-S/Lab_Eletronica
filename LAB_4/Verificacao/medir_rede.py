from pathlib import Path
exec((Path(__file__).resolve().parent/'analisar.py').read_text().split('for item in (4,5,6):')[0])
import bisect
n5,r5=readraw(RAW_DIR/'item_5.raw');n6,r6=readraw(RAW_DIR/'item_6.raw');t5=[r[0] for r in r5];t6=[r[0] for r in r6]
def at(ts,rs,j,t):
 k=bisect.bisect_left(ts,t);k=max(1,min(k,len(ts)-1));a=(t-ts[k-1])/(ts[k]-ts[k-1]);return rs[k-1][j]*(1-a)+rs[k][j]*a
for node in ['V(vout_ina)','V(vout_ganho)','V(vout_ecg)']:
 j5=n5.index(node);j6=n6.index(node);ts=[1+i*.0001 for i in range(20001)];ys=[at(t6,r6,j6,t)-at(t5,r5,j5,t) for t in ts];print(node,sinefit(ts,ys))

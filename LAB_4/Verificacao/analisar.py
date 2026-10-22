from pathlib import Path
import struct, math, re, json, sys
RAW_DIR=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()

def readraw(path):
 b=Path(path).read_bytes(); marker='Binary:\n'.encode('utf-16le'); p=b.find(marker); h=b[:p].decode('utf-16le'); n=int(re.search(r'No. Variables:\s*(\d+)',h)[1]); m=int(re.search(r'No. Points:\s*(\d+)',h)[1]); names=[line.split()[1] for line in h.split('Variables:\n')[1].splitlines() if line.strip()]; payload=b[p+len(marker):]; complexdata='complex' in h
 if complexdata:
  vals=struct.unpack('<'+'d'*(n*m*2),payload[:n*m*16]); rows=[[complex(vals[(j*n+i)*2], vals[(j*n+i)*2+1]) for i in range(n)] for j in range(m)]
 else:
  stride=8+4*(n-1); rows=[struct.unpack_from('<d'+'f'*(n-1),payload,j*stride) for j in range(m)]
 return names,rows

def interp(xs,ys,x):
 for i in range(1,len(xs)):
  if xs[i]>=x:
   a=(math.log(x)-math.log(xs[i-1]))/(math.log(xs[i])-math.log(xs[i-1]));return ys[i-1]*(1-a)+ys[i]*a
 return ys[-1]
def crossing(xs,ys,target):
 out=[]
 for i in range(1,len(xs)):
  if (ys[i]-target)*(ys[i-1]-target)<0:
   a=(target-ys[i-1])/(ys[i]-ys[i-1]);out.append(math.exp(math.log(xs[i-1])+a*(math.log(xs[i])-math.log(xs[i-1]))))
 return out

def sinefit(ts,ys,f=60):
 # Time-weighted least squares on adaptive time grid, sin/cos/DC.
 A=[[0.0]*3 for _ in range(3)]; B=[0.0]*3
 for i,(t,y) in enumerate(zip(ts,ys)):
  w=((ts[min(i+1,len(ts)-1)]-ts[max(0,i-1)]))/2; q=[1,math.sin(2*math.pi*f*t),math.cos(2*math.pi*f*t)]
  for k in range(3):
   B[k]+=w*q[k]*y
   for l in range(3): A[k][l]+=w*q[k]*q[l]
 for k in range(3):
  d=A[k][k]; A[k]=[v/d for v in A[k]];B[k]/=d
  for l in range(3):
   if l!=k:
    d=A[l][k];A[l]=[v-d*u for v,u in zip(A[l],A[k])];B[l]-=d*B[k]
 return {'dc':B[0],'60Hz_peak':math.hypot(B[1],B[2])}
for item in (4,5,6):
 path=RAW_DIR/f'item_{item}.raw'
 if not Path(path).exists():continue
 names,rows=readraw(path); print('ITEM',item,'points',len(rows))
 if item==4:
  xs=[r[0].real for r in rows]; ys=[abs(r[names.index('V(vout_ecg)')]) for r in rows]; pk=max(ys); sixty=interp(xs,ys,60)
  print(json.dumps({'peak_gain':pk,'peak_frequency':xs[ys.index(pk)],'3dB_cuts':crossing(xs,ys,pk/math.sqrt(2)),'gain_10Hz':interp(xs,ys,10),'gain_60Hz':sixty,'60Hz_vs_peak_db':20*math.log10(sixty/pk)},indent=2))
 else:
  for node in ['V(entrada_esquerda)','V(entrada_direita)','V(vout_ina)','V(vout_hp)','V(vout_ganho)','V(vout_ecg)']:
   if node not in names:continue
   j=names.index(node)
   for start in [0,1,2]:
    rs=[r for r in rows if r[0]>=start]; ts=[r[0] for r in rs]; ys=[r[j] for r in rs]
    print(node,'start',start,json.dumps({'min':min(ys),'max':max(ys),'peak_to_peak':max(ys)-min(ys),**sinefit(ts,ys)}))

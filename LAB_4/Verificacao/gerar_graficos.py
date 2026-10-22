from pathlib import Path
exec((Path(__file__).resolve().parent/'analisar.py').read_text().split('for item in (4,5,6):')[0])
import html,bisect
OUT_DIR=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path.cwd()
OUT_DIR.mkdir(parents=True,exist_ok=True)
W=1100;L=90;R=1030
class SVG:
 def __init__(self,title,height):self.h=height;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}"><rect width="1100" height="{height}" fill="white"/><style>text{{font-family:Arial,sans-serif;fill:#172536}}.grid{{stroke:#dce2e8;stroke-width:1}}.curve{{fill:none;stroke-width:1.5;stroke-linejoin:round}}</style>'];self.text(90,36,title,24)
 def text(self,x,y,t,size=14,color=None):self.s.append(f'<text x="{x}" y="{y}" font-size="{size}"'+(f' style="fill:{color}"' if color else '')+'>'+html.escape(t)+'</text>')
 def line(self,x1,y1,x2,y2,color='#dce2e8',dash=''):self.s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def axes(self,top,bottom,ymin,ymax,label,xticks,log=False):
  def X(x):return L+(math.log10(x)+2)/6*(R-L) if log else L+x/3*(R-L)
  def Y(y):return bottom-(y-ymin)/(ymax-ymin)*(bottom-top)
  for x in xticks:self.line(X(x),top,X(x),bottom);self.text(X(x)-12,bottom+23,f'{x:g}')
  for k in range(5):
   y=ymin+(ymax-ymin)*k/4;self.line(L,Y(y),R,Y(y));self.text(20,Y(y)+5,f'{y:g}')
  self.text(L,top-13,label,17);return X,Y
 def curve(self,xs,ys,X,Y,color):self.s.append('<polyline class="curve" stroke="'+color+'" points="'+' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in zip(xs,ys))+'"/>')
 def save(self,name):(OUT_DIR/name).write_text('\n'.join(self.s+['</svg>']))

def envelope(ts,ys,bins=1100):
 # Retain extrema and endpoints in each time bin, preserving narrow QRS and60Hz.
 out=[];bucket=[];last=None
 for i,t in enumerate(ts):
  k=int(t/3*bins)
  if last is not None and k!=last:
   out.extend(sorted(set([bucket[0],bucket[-1],min(bucket,key=lambda j:ys[j]),max(bucket,key=lambda j:ys[j])])));bucket=[]
  bucket.append(i);last=k
 if bucket:out.extend(sorted(set([bucket[0],bucket[-1],min(bucket,key=lambda j:ys[j]),max(bucket,key=lambda j:ys[j])])))
 # two points per bucket generally; cap at3000 using bin count680 if needed.
 if len(out)>3000:return envelope(ts,ys,680)
 return [ts[i] for i in out],[ys[i] for i in out]

n,r=readraw(RAW_DIR/'item_4.raw');xs=[z[0].real for z in r];ys=[20*math.log10(abs(z[n.index('V(vout_ecg)')])) for z in r];s=SVG('Roteiro 4 — resposta em frequência da cadeia',560);X,Y=s.axes(95,455,0,65,'Ganho (dB)',[.01,.1,1,10,100,1000,10000],True);s.curve(xs,ys,X,Y,'#155fa0')
for x,label,y in [(.098999,'fHP = 0,0990 Hz',180),(40.9923875,'fLP = 40,99 Hz',210)]:s.line(X(x),95,X(x),455,'#b54d2c','6 5');s.text(X(x)+8,y,label,15,'#b54d2c')
s.text(90,515,'Frequência (Hz), escala logarítmica · ganho máximo 980,81 (59,83 dB) · 60 Hz: 552,85',16);s.save('bode.svg')

n5,r5=readraw(RAW_DIR/'item_5.raw');n6,r6=readraw(RAW_DIR/'item_6.raw');t5=[z[0] for z in r5];t6=[z[0] for z in r6];jout5=n5.index('V(vout_ecg)');jout6=n6.index('V(vout_ecg)');a=n5.index('V(eletrodo_esq)');b=n5.index('V(eletrodo_dir)');diff=[1000*(z[a]-z[b]-.32) for z in r5];o5=[z[jout5] for z in r5];o6=[z[jout6] for z in r6]
s=SVG('Roteiro 4 — eletrocardiograma e interferência de rede',1170)
for top,bottom,lo,hi,label,ts,ys,col in [(110,310,-.75,1.5,'Entrada diferencial (mV), removido offset de 320 mV',t5,diff,'#16736b'),(385,585,-.7,1.3,'Item 5 — saída da cadeia (V), eletrodos iguais',t5,o5,'#155fa0'),(660,860,-.9,1.3,'Saída (V): item 5 azul · item 6 laranja (eletrodos desiguais)',t6,o6,'#bd5a20')]:
 X,Y=s.axes(top,bottom,lo,hi,label,[0,.5,1,1.5,2,2.5,3]);xx,yy=envelope(ts,ys);s.curve(xx,yy,X,Y,col)
 if top==660:xx,yy=envelope(t5,o5);s.curve(xx,yy,X,Y,'#155fa0')

def at(t):
 k=max(1,min(bisect.bisect_left(t5,t),len(t5)-1));f=(t-t5[k-1])/(t5[k]-t5[k-1]);return o5[k-1]+f*(o5[k]-o5[k-1])
delta=[z[jout6]-at(z[0]) for z in r6];X,Y=s.axes(935,1095,-.3,.3,'Item 6 − item 5 (V) — rede introduzida: 0,229 V pico em 60 Hz',[0,.5,1,1.5,2,2.5,3]);xx,yy=envelope(t6,delta);s.curve(xx,yy,X,Y,'#793b88');s.text(90,1150,'Tempo (s) · QRS na saída ≈ 0,88 V relativo à linha de base · ambos os transientes: 3 s',16);s.save('ecg.svg')

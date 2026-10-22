from pathlib import Path
exec((Path(__file__).resolve().parent/'analisar.py').read_text().split('for item in (4,5,6):')[0])
n,r=readraw(RAW_DIR/'item_5.raw'); j=n.index('V(vout_ecg)')
for expected in [.333,1.167,2,2.833]:
 s=[x for x in r if abs(x[0]-expected)<.015];hi=max(s,key=lambda x:x[j]);t=hi[0]
 def sample(time):return min(r,key=lambda x:abs(x[0]-time))[j]
 b1=sample(t-.065);b2=sample(t+.065);baseline=(b1+b2)/2
 print('R',t,'peak',hi[j],'baseline +/-65ms',baseline,'local amplitude',hi[j]-baseline,'baseline endpoints',b1,b2)
print('LP theoretical 60Hz',1/math.sqrt(1+(60/(1/(2*math.pi*3900e-6)))**2),'dB',20*math.log10(1/math.sqrt(1+(60/(1/(2*math.pi*3900e-6)))**2)))

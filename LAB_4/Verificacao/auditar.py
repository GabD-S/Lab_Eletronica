from pathlib import Path
import re, math, sys
base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
allowed={round(m*10**e,6) for e in range(3,7) for m in [1,1.2,1.5,1.8,2.2,2.7,3.3,3.9,4.7,5.6,6.8,8.2] if m*10**e<=2.2e6}
def value(t):
 m=re.fullmatch(r'([\d.]+)(meg|k|m)?',t.lower());return float(m[1])*{None:1,'k':1e3,'meg':1e6,'m':1e-3}[m[2]]
for i in range(1,7):
 a=(base/f'item_{i}.asc').read_text();n=(base/f'item_{i}.net').read_text(encoding='utf-8')
 assert len(re.findall(r'^TEXT .* !\.(?:tran|ac|op|dc|noise|tf)\b',a,re.M))==1,(i,'analyses')
 assert 'Gabriel de Sousa' in a and '211056000' in a
 assert not re.search(r'\b(?:NC_\d+|N\d{3})\b',n),(i,'unnamed/disconnected')
 for line in n.splitlines():
  if re.match('R',line):
   v=value(line.split()[3]);assert round(v,6) in allowed,(i,line)
  if line.startswith('X'):
   nodes=line.split(';')[0].split()
   if nodes[-1]=='TL064':assert nodes[-3:-1]==['VCC','VEE'],(i,line)
   elif nodes[-1]=='INA118':assert nodes[3:5]==['VCC','VEE'] and nodes[6]=='0',(i,line)
 assert re.search(r'^Vpos VCC 0 15$',n,re.M) and re.search(r'^Vneg 0 VEE 15$',n,re.M)
 print(f'item_{i}: analise unica, identificacao, E12, nos, alimentacao e ordem de pinos OK')
s=(base/'item_7.asy').read_text();assert 'SYMATTR Prefix X' in s and 'SYMATTR ModelFile ene0046.lib' in s and 'SYMATTR Value INA118' in s
names=re.findall(r'PINATTR PinName (.*)\nPINATTR SpiceOrder (\d+)',s)
assert names==list(zip(['IN+','IN-','V+','V-','OUT','REF','RG1','RG2'],map(str,range(1,9))))
print('item_7: atributos e oito terminais em ordem OK')

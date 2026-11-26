* Gabriel de Sousa - 211056000 - Turma 04
Vpos vpos 0 15
Vneg vneg 0 -15
Rtop vpos topo 120k
Ralto topo ref {10k*(1-frac)}
Rbaixo ref 0 {10k*frac}
XU1 ref sensor vpos vneg comando LM741
Rb comando base 1k
Q1 porta base sensor BD139_DC
Rs sensor 0 10
Cp vpos 0 100n
Cn vneg 0 100n
.model BD139_DC NPN(Is=1e-13 Bf=100 Vaf=100 Rc=0.3 Re=0.1)
.lib ene0046.lib
.save V(porta) V(sensor) V(base) I(Vdut) V(ref)

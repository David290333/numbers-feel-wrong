import sys,lib,json
from lib import *
import scenes
NM={'04':('04-pizza__claim-hook__voice1'),'05':('05-birthday__imperative-hook__voice4'),'06':('06-one-percent__claim-hook__voice1'),'08':('08-trees-stars__claim-hook__voice4')}
for n in sys.argv[1:]:
    do,wo=lib.load(n);dn,wn=lib.load(n+'n');assert len(wo)==len(wn)
    A=[(0,0)]
    for (w,o,_),(w2,v,_) in zip(wo,wn):
        if o-A[-1][0]>=.45 and v-A[-1][1]>=.3 and do-o>.5 and dn-v>.5:A.append((o,v))
    A.append((do,dn));O=[a for a,_ in A];N=[b for _,b in A]
    r=[(N[i+1]-N[i])/(O[i+1]-O[i]) for i in range(len(A)-1)];print(n,'stretch',round(min(r),2),round(max(r),2))
    fwd=lambda t:float(np.interp(t,O,N));inv=lambda t:float(np.interp(t,N,O))
    class WS(lib.Snd):
        def __init__(s,d):super().__init__(dn)
        def add(s,t,x):super().add(fwd(t),x)
    scenes.Snd=WS
    s=scenes.ALL[n]();render(n+'n',lambda c,t:s.draw(c,inv(t)),dn,s.snd,S+'../out2/'+NM[n]+'.mp4')

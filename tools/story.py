"""Hand-drawn story kit: wobbly ink, the bean character, captions, music + reels 09 and 10."""
from lib import *
import lib
_sd=[0]
def rnd(k):return random.Random(hash((k,_sd[0])))
def boil(t):_sd[0]=int(t*7)%4
def smooth(c,p,closed=False):
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))])
    c.new_sub_path();c.move_to(*p[0])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed:c.close_path()
def dense(p,step=45):
    o=[p[0]]
    for a,b in zip(p,p[1:]):
        n=max(1,int(math.dist(a,b)/step));o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(1,n+1)]
    return o
def ink(c,p,w=9,col=K,prog=1,fill=None,closed=False,j=2.2,k=0,st=True):
    "draw p as a wobbly pen line; prog 0..1 draws it on"
    if prog<=0:return
    if closed:p=list(p)+[p[0]]
    p=dense(p);r=rnd(k);p=[(x+r.uniform(-j,j),y+r.uniform(-j,j)) for x,y in p]
    if closed:p=p[:-1]
    if fill and prog>.55:smooth(c,p,closed);c.set_source_rgba(*fill,cl((prog-.55)/.3));c.fill()
    if not st:return
    if prog<1:
        if closed:p=p+[p[0]]
        m=prog*(len(p)-1);i=int(m);q=p[:i+1]
        if i<len(p)-1:q=q+[(p[i][0]+(p[i+1][0]-p[i][0])*(m-i),p[i][1]+(p[i+1][1]-p[i][1])*(m-i))]
        p=q
        if len(p)<2:return
        smooth(c,p)
    else:smooth(c,p,closed)
    c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
def circ(x,y,rx,ry=None,n=14):ry=ry or rx;return [(x+rx*math.cos(i*2*math.pi/n-1.5),y+ry*math.sin(i*2*math.pi/n-1.5)) for i in range(n)]
def box(x,y,w,h):return [(x,y),(x+w*.5,y),(x+w,y),(x+w,y+h*.5),(x+w,y+h),(x+w*.5,y+h),(x,y+h),(x,y+h*.5)]
def rbox(c,x,y,w,h,prog=1,fill=Wh,lw=8,k=0,r=18,col=K):
    if prog<=0:return
    q=rnd(k);a=q.uniform(-2,2);b=q.uniform(-2,2);s=back(prog);c.save();c.translate(x+w/2,y+h/2);c.scale(s,s);c.rotate(a*.003)
    rrect(c,-w/2+a,-h/2+b,w,h,r,fill);rrect(c,-w/2+a,-h/2+b,w,h,r);c.set_source_rgb(*col);c.set_line_width(lw);c.stroke();c.restore()
BODY=[(0,-212),(38,-204),(62,-176),(68,-130),(70,-85),(64,-42),(36,-20),(0,-16),(-36,-20),(-64,-42),(-70,-85),(-68,-130),(-62,-176),(-38,-204)]
def bean(c,x,y,s=1,num=None,mood='ok',hero=False,prog=1,look=(0,0),arms=((-95,-50),(95,-50)),hair=0,col=Wh,wide=1,t=0,k=0,nc=None,tilt=0,sq=0,glasses=False,crown=False):
    "feet at (x,y); arms = hand positions; sq = squash"
    if prog<=0 or s<=.01:return
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s*(1+sq*.5),s*(1-sq));k=(k,x//400)
    f=cl((prog-.6)/.4);lw=9
    for q in(-1,1):ink(c,[(q*26,-26),(q*28,-2),(q*44,0)],lw,prog=prog,k=(k,q),j=1.2)
    ink(c,[(a*wide,b) for a,b in BODY],lw,prog=prog,fill=col,closed=True,k=(k,'b'),j=1.6)
    for q,h in zip((-1,1),arms):
        a=(q*66*wide,-96);m=((a[0]+h[0])/2+q*16,(a[1]+h[1])/2+10);ink(c,[a,m,h],lw,prog=f,k=(k,q,'a'),j=1.2);disc(c,h[0],h[1],8*f,K)
    if f>0:
        if hair==0:[ink(c,[(i*9,-210),(i*15,-236)],7,prog=f,k=(k,i,'h'),j=1) for i in(-1,0,1)]
        elif hair==1:[disc(c,i*26,-208+abs(i)*9,19*f,K) for i in(-2,-1,0,1,2)]
        elif hair==2:poly(c,[(-52,-194),(52,-194),(30,-222),(0,-236*f if f<1 else -236),(-30,-222)],R);disc(c,0,-240,11,Wh)
        elif hair==3:ink(c,[(-48,-200),(-20,-228),(20,-226),(50,-198)],16,prog=f,k=(k,'h'),j=1)
        if crown:poly(c,[(-44,-206),(-52,-262),(-22,-236),(0,-272),(22,-236),(52,-262),(44,-206)],R)
        lx,ly=look;bl=(t*.37+x*.0013)%1<.03
        for q in(-1,1):
            ex,ey=q*25+lx*8,-158+ly*7
            if mood=='wow':disc(c,ex,ey,16,K);disc(c,ex,ey,11,Wh);disc(c,ex+lx*4,ey+ly*4,5.5,K)
            elif mood=='joy':ink(c,[(ex-12,ey+4),(ex,ey-8),(ex+12,ey+4)],7,j=.5)
            elif bl:ink(c,[(ex-9,ey),(ex+9,ey)],6,j=.3)
            else:disc(c,ex,ey,8.5,K);disc(c,ex+3,ey-3,2.6,Wh)
            if mood=='sad':ink(c,[(q*12+lx*8,-184),(q*38+lx*8,-174)],6,j=.4)
            if glasses:ink(c,circ(ex,ey,20),5,closed=True,j=.4)
        if glasses:ink(c,[(-6+lx*8,-158),(6+lx*8,-158)],5,j=.3)
        mx,my=lx*8,-128+ly*4
        if mood in('ok','joy'):
            if mood=='joy':c.set_source_rgb(*K);c.new_sub_path();c.arc(mx,my-4,19,0,math.pi);c.close_path();c.fill();disc(c,mx,my+7,7,R)
            else:ink(c,[(mx-15,my-3),(mx,my+6),(mx+15,my-3)],6.5,j=.5)
        elif mood=='sad':ink(c,[(mx-15,my+5),(mx,my-4),(mx+15,my+5)],6.5,j=.5)
        elif mood=='wow':disc(c,mx,my+2,10,K)
        elif mood=='flat':ink(c,[(mx-14,my),(mx+14,my)],6.5,j=.5)
        if hero:
            ink(c,[(-66,-103),(-20,-95),(20,-95),(66,-103)],21,R,k=(k,'s'),j=1);ink(c,[(40,-98),(52,-70),(48,-48)],17,R,k=(k,'s2'),j=1)
        if num is not None:text(c,str(num),0 if not hero else -6,-56,62 if len(str(num))<3 else 50,nc or (R if hero else K),f)
    c.restore()
def stroke_text(c,s,x,y,size,col,sc=1,out=Wh,w=14,maxw=None):
    if sc<=.01:return
    if maxw and tw(s,size)>maxw:size*=maxw/tw(s,size)
    g,wd=shape(s);c.save();c.translate(x,y);c.scale(sc,sc);c.set_font_face(cairo.ToyFontFace('Inter Display Black'));c.set_font_size(size)
    c.glyph_path([cairo.Glyph(i,-wd*size/2+q*size,.364*size) for i,q in g]);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgb(*out);c.set_line_width(w);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.restore()
def music(snd,dur,bars,gain=.05,seed=1):
    "soft original mallet loop that wraps round the end, so the reel loops"
    bl=dur/bars;r=random.Random(seed);n=int(round(dur*SR));b=np.zeros(n)
    hz=lambda m:440*2**((m-69)/12)
    def note(t,m,g,d=.9,br=1):
        L=int(d*3*SR);x=np.arange(L)/SR;f=hz(m);y=g*(np.sin(2*np.pi*f*x)+.28*br*np.sin(2*np.pi*f*2.0*x)*np.exp(-x*5)+.16*br*np.sin(2*np.pi*f*3.99*x)*np.exp(-x*14))*np.exp(-x*3/d)*np.minimum(1,x*250)*np.minimum(1,(L-np.arange(L))/2000)
        np.add.at(b,(int(t*SR)+np.arange(L))%n,y)
    ch=[(60,64,67,74),(59,62,67,71),(57,60,64,71),(53,57,60,67)];pat=[0,2,1,3,2,1,3,2]
    for i in range(bars):
        h=ch[i%4];note(i*bl,h[0]-12,1.0,1.5,.3);note((i+.5)*bl,h[0]-12,.6,1.1,.3)
        for q in range(8):
            if r.random()<.14 and q:continue
            note((i+q/8)*bl+r.uniform(0,.008),h[pat[q]]+12*(q in(3,6)),.42*(1.15 if q%4==0 else .85)*r.uniform(.85,1.05),.7)
    b*=gain/np.sqrt(np.mean(b**2));snd.b[:n]+=b
def caps(c,t,C,y=1420,size=66):
    for a,b,s in C:
        if a<=t<b:
            sc=min(1,.86+.14*back((t-a)/.12));z=size;w=tw(s,z)
            if w>820:z*=820/w;w=820
            c.save();c.translate(540,y);c.scale(sc,sc);rrect(c,-w/2-34,-58,w+68,116,22,K);text(c,s,0,0,z,Wh);c.restore();break
def chunks(words,lst,dur):
    i=0;o=[]
    for s,n in lst:o.append([words[i][1],0,s]);i+=n
    assert i==len(words),(i,len(words))
    for q in range(len(o)):o[q][1]=min(o[q+1][0] if q+1<len(o) else dur,1e9)
    return o
pg=lambda t,a,d=.35:cl((t-a)/d)
def bounce(t,a,h=30,d=.3):return -h*math.sin((t-a)/d*math.pi) if a<t<a+d else 0
# ---------------------------------------------------------------- 10 friendship paradox
class S10:
    def __init__(s):
        s.dur,w=load('10');d=s.dur;s.d=d
        s.cap=chunks(w,[('COUNT YOUR FRIENDS.',3),('NOW COUNT THEIRS.',3),('THEY PROBABLY HAVE MORE.',4),("DON'T WORRY,",2),("IT ISN'T YOU.",3),("IT'S MATH.",2),('SOMEONE WITH 20 FRIENDS',4),('SHOWS UP ON 20 LISTS.',5),('SOMEONE WITH 2',3),('SHOWS UP ON 2.',4),('SO WHEN YOU LOOK AROUND,',5),('YOU MOSTLY SEE',3),('THE POPULAR ONES.',3),('SCIENTISTS TESTED THIS',3),('ON FACEBOOK.',2),('IT WAS TRUE',3),('FOR 93% OF PEOPLE.',6),("AND IT'S NOT JUST FRIENDS.",5),('THE GYM LOOKS',3),('FULL OF ATHLETES,',3),('BECAUSE ATHLETES',2),('ARE ALWAYS THERE.',3),('YOUR BUS FEELS PACKED,',4),('BECAUSE THE PACKED BUS',4),('IS THE ONE',3),('MOST PEOPLE ARE ON.',4),('YOUR FEED IS ALL BEACHES,',5),('BECAUSE NOBODY POSTS',3),('THEIR LAUNDRY.',2),("IT'S CALLED",2),('THE FRIENDSHIP PARADOX.',3),("SO YOU'RE NOT BEHIND.",4),("YOU'RE JUST LOOKING",3),('AT THE FRONT ROW.',4),("AND ON SOMEBODY'S LIST,",4),('THE POPULAR ONE',3),('IS YOU.',2),('WANT PROOF?',2)],d)
        s.cap=[(a if i else -1,b,x) for i,(a,b,x) in enumerate(s.cap)]
        s.cut=[0,4.0,6.45,11.0,14.0,18.02,19.33,22.63,26.63,29.78,31.7,34.36,37.05]
        s.sc=[s.A,s.B,s.C,s.D,s.E,s.F,s.G,s.Hh,s.I,s.J,s.Kk,s.L,s.A]
        n=s.snd=Snd(d)
        for q in s.cut[1:]:n.whoosh(q-.05,.34,.13)
        for q in(.4,.62,.84):n.pop(q,420+500*q,.28)
        n.ticks(2.0,2.9,18,900,2300,.08);n.thump(3.44,.55);n.pop(4.77,500);n.thump(5.85,.6)
        n.ticks(7.63,8.8,20,1100,2100,.1);n.pop(9.9,500);n.pop(10.4,600)
        for i in range(7):n.pop(12.25+i*.14,350+40*i,.2)
        n.ticks(14.4,15.5,30,900,1400,.05);n.ticks(16.0,17.3,50,900,2600,.06);n.thump(17.35,.6)
        for q in(18.1,18.35,18.6):n.pop(q,520,.24)
        for q in(19.9,20.6,21.3,22.0):n.thump(q,.32)
        n.pop(23.3,300);n.pop(25.0,420);n.thump(26.0,.35)
        for q in(26.9,27.4,27.9):n.pop(q,700,.2)
        n.thump(28.95,.5);n.thump(30.3,.45);n.thump(30.75,.65);n.pop(32.2,600);n.whoosh(33.0,.9,.16);n.ticks(33.3,34.2,24,700,1500,.05)
        n.ticks(34.6,35.3,10,1500,1900,.06);n.pop(35.66,500)
        for i,m in enumerate((1047,1319,1568,2093)):n.add(36.45+i*.07,.12*np.sin(2*np.pi*m*np.arange(SR)/SR)*np.exp(-np.arange(SR)/SR*6))
        music(n,d,16,.05)
    def draw(s,c,t):
        boil(t);rect(c,0,0,W,H,Y)
        i=max(k for k,q in enumerate(s.cut) if t>=q or k==0);a=s.cut[i];u=eio((t-a)/.3) if i else 1
        def sc(k,dx):
            tt=t if k<12 else -1
            c.save();c.translate(dx,0);s.sc[k](c,tt);c.restore()
        if u<1:sc(i-1,-1150*u)
        sc(i,1150*(1-u))
        # fixed title
        rect(c,0,0,W,372,Y)
        pu=1+.07*math.sin(pg(t,30.26,.9)*math.pi*3) if 30.26<t<31.16 else 1
        c.save();c.translate(540,300);c.scale(pu,pu);text(c,'THE FRIENDSHIP PARADOX',0,0,90,K,maxw=900);ink(c,[(-440,54),(-200,48),(60,56),(440,47)],9,R,k='ttl');c.restore()
        caps(c,t,s.cap);handle(c)
    FR=[(225,1000,1,'sad',14),(540,930,2,'ok',31),(855,1000,3,'ok',22)]
    def A(s,c,t):
        T=max(t,0);hx,hy=540,1335;cnt=pg(T,2.0,.95)
        for i,(x,y,h,_,n) in enumerate(s.FR):
            a=.4+.22*i;hot=a<T<a+.25
            ink(c,[(hx+(x-hx)*.28,hy-250+(y-hy+250)*.3),(hx+(x-hx)*.72,hy-250+(y-hy+250)*.78)],13 if hot else 7,R if T>a and T<2 else K,k=i)
            if cnt>0:
                for q in range(int(n*cnt)):
                    an=-math.pi*(.0+1.0*((q*.618)%1));rr=170+34*(q%3);px,py=x+rr*math.cos(an)*.82,y-110+rr*math.sin(an)*.98
                    if 20<px<1060 and py>640:disc(c,px,py,13*back(pg(T,2.0+.95*q/n,.15)),K);disc(c,px,py,8*back(pg(T,2.0+.95*q/n,.15)),(R,Wh)[q%2])
        for i,(x,y,h,_,n) in enumerate(s.FR):
            a=.4+.22*i;v='?' if cnt<=0 else max(1,int(round(n*cnt)))
            bean(c,x,y+bounce(T,a,34)+(8*math.sin(T*9+i) if T>2 and T<3.9 else 0),1.22,v,'joy' if T>2.0 else 'ok',hair=h,t=T,k=i,look=(0,.6),arms=((-100,-150 if T>2 else -50),(100,-150 if T>2 else -50)))
            if a<T<2.0:text(c,str(i+1),x+(112 if i<2 else -112),y-235,92,R,back((T-a)/.2))
        m='ok' if T<2.3 else 'wow' if T<3.44 else 'sad'
        hp=(-92,-205) if .3<T<1.3 else (-95,-50);ang=kf(T,[(.3,-1),(.6,0),(.84,1),(1.3,0)])
        sh=3*math.sin(T*50) if 3.44<T<3.75 else 0
        bean(c,hx+sh,hy,1.3,3,m,True,t=T,look=(ang if T<1.3 else math.sin(T*6)*.8 if T>2 else 0,-1),arms=((-95,-50),(70+45*ang,-235)) if .3<T<1.3 else ((-95,-50),(95,-50)),sq=.13*pg(T,3.44,.12))
        h=1 if t<0 else hook(T,3.95,99)
        text(c,'YOUR FRIENDS PROBABLY',540,440,92,K,h,maxw=900);text(c,'HAVE MORE FRIENDS',540,550,110,R,h,maxw=900)
        if 2.0>T:text(c,'YOU',hx-170,hy-150,54,K);ink(c,[(hx-118,hy-140),(hx-100,hy-120)],7,k='y')
    def B(s,c,t):
        jo=t>5.66
        for i,(p) in enumerate([[(140,620),(140,900),(430,900)],[(150,880),(220,850),(290,780),(350,690),(420,600)],[(700,640),(760,700),(820,640),(760,700),(760,800)],[(860,720),(940,720),(900,720),(900,680),(900,760)]]):
            ink(c,p,9,R if i==1 else K,pg(t,5.5+.12*i,.35),k=i)
        for i,(x,y,q) in enumerate([(200,1050,'÷'),(900,920,'%'),(880,1120,'='),(170,1200,'+')]):text(c,q,x,y,120,K if i%2 else R,back(pg(t,5.75+.07*i,.2)),rot=.15*(-1)**i)
        sh=.05*math.sin(t*16) if 4.77<t<5.4 else 0
        bean(c,540,1310+bounce(t,5.66,70,.35),2.7,3,'joy' if jo else 'sad' if t<4.77 else 'flat',True,t=t,look=(math.sin(t*16)*.9 if 4.77<t<5.4 else 0,0),tilt=sh,arms=((-105,-175),(105,-175)) if jo else ((-90,-40),(90,-40)))
        tag(c,None,"IT'S MATH.",540,490,vis(t,5.66,7),R,c2=Wh,s2=130)
    def C(s,c,t):
        bean(c,190,960,1.5,20,'joy' if t>7.6 else 'ok',hair=2,prog=pg(t,6.55,.4),t=t,arms=((-95,-60),(100,-150)),k=1)
        for q in range(20):
            x,y=405+(q%5)*122,520+(q//5)*116;p=pg(t,7.63+q*.058,.18);rbox(c,x-48,y-46,96,100,p,k=q,lw=6)
            if p>=1:c.save();c.translate(x-14,y+36);c.scale(.27,.27);bean(c,0,0,1,hair=2,k=q,arms=((-60,-60),(60,-60)));c.restore();ink(c,[(x+16,y-16),(x+36,y-16)],5,k=q);ink(c,[(x+16,y+8),(x+34,y+8)],5,k=q+50)
        ink(c,[(70,1010),(1010,1006)],7,prog=pg(t,9.1,.3),k='l')
        bean(c,190,1330,1.25,2,'ok',hair=3,prog=pg(t,9.2,.35),t=t,k=2)
        for q in range(2):
            x,y=440+q*190,1190;p=pg(t,9.9+.5*q,.2);rbox(c,x-75,y-75,150,160,p,k=q+70)
            if p>=1:c.save();c.translate(x-20,y+58);c.scale(.45,.45);bean(c,0,0,1,hair=3,k=q);c.restore();[ink(c,[(x+26,y-24+e*32),(x+56,y-24+e*32)],7,k=(q,e)) for e in range(2)]
        text(c,'×20',950,1075,.1,K,0);text(c,'×2',860,1190,130,R,back(pg(t,10.4,.2)))
        n=int(20*pg(t,7.63,1.17))
        if n:tag(c,None,f'×{n}',190,560,back(pg(t,7.63,.2)),R,c2=Wh,s2=96)
    def D(s,c,t):
        P=[(205,800,1.35,1,24),(875,800,1.35,2,31),(540,720,1.25,3,45),(165,1130,1.3,2,20),(915,1130,1.3,1,38)]
        for i,(x,y,z,h,n) in enumerate(P):
            a=12.1+i*.17
            if t>a:bean(c,x,y+bounce(t,a+.1,26)-8*abs(math.sin(t*7+i)),z*back(pg(t,a,.25)),n,'joy',hair=h,t=t,k=i,arms=((-100,-160),(100,-60)) if i%2 else ((-95,-60),(105,-165)))
        q=pg(t,13.0,.3)
        if q>0:bean(c,800,1345,.5*q,2,'ok',hair=3,t=t,k=9,arms=((-95,-170+20*math.sin(t*18)),(95,-50)));text(c,'(hi)',885,1290,44,K,q)
        bean(c,540,1290,1.75,3,'wow' if t>12.4 else 'ok',True,t=t,look=(math.sin((t-11.1)*5.2),-.5))
        text(c,'WHO DO YOU SEE?',540,455,92,K,vis(t,11.3,12.2))
    def E(s,c,t):
        bean(c,185,1330,1.45,None,'joy' if t>17.3 else 'ok',hair=3,prog=pg(t,14.1,.4),t=t,look=(.9,-.5),glasses=True,arms=((-90,-50),(120,-190)),k=3)
        ink(c,[(365,1060),(300,1050),(330,1060)],.1,k=0);text(c,'FACEBOOK STUDY, 2011',640,455,62,K,back(pg(t,14.9,.25)))
        for q in range(100):
            x,y=385+(q%10)*66,560+(q//10)*72;p=pg(t,14.3+q*.011,.15)
            if p>0:
                on=q<93*pg(t,16.0,1.3);rn=q>=93
                disc(c,x,y,25*back(p),K);disc(c,x,y,19*back(p),R if on and not rn else Wh)
                for e in(-1,1):disc(c,x+e*6,y-2,3,K)
        z=pg(t,16.5,.2)
        if z>0:stroke_text(c,f'{int(93*pg(t,16.0,1.35))}%',680,890,300,K,back(z)*(1+.06*math.sin(pg(t,17.35,.3)*math.pi)),w=34)
    def F(s,c,t):
        bean(c,540,1310,2.2,3,'wow',True,t=t,look=(math.sin(t*9),-.6),arms=((-130,-150),(130,-150)))
        x,y=215,660;p=pg(t,18.15,.3);ink(c,[(x-90,y),(x+90,y)],14,prog=p,k=1);[ink(c,box(x+e-16,y-52,32,104),8,prog=p,fill=R,closed=True,k=e) for e in(-90,90)]
        s.bus(c,540,690,.42,pg(t,18.4,.3),3);x=865;p=pg(t,18.65,.3);rbox(c,x-60,560,120,200,p,k=8,r=22)
        if p>=1:ink(c,[(x,690),(x-32,655),(x-16,628),(x,645),(x+16,628),(x+32,655)],6,R,fill=R,closed=True,k=5)
        text(c,'NOT JUST FRIENDS',540,455,100,K,back(pg(t,18.3,.2)),maxw=900)
    def G(s,c,t):
        ink(c,[(50,1335),(540,1331),(1030,1336)],8,k='g')
        p=pg(t,20.8,.3)
        if p>0:
            x,y=540,560;ink(c,circ(x,y,88),9,prog=p,fill=Wh,closed=True,k='c');a=(t-20.8)*9
            ink(c,[(x,y),(x+62*math.sin(a),y-62*math.cos(a))],9,R,p);ink(c,[(x,y),(x+38*math.sin(a/12),y-38*math.cos(a/12))],11,K,p)
        for i,(x,h) in enumerate([(215,1),(540,2),(865,3)]):
            yb=1325 if i!=1 else 1010;yb=(1040,1010,1040)[i];l=.5+.5*math.sin((t-19.9)*2*math.pi/.7+i*.5);hy=-215-70*l
            bean(c,x,yb,1.35,None,'joy' if i!=1 else 'ok',hair=h,prog=pg(t,19.4+.08*i,.3),t=t,k=i,wide=1.35,arms=((-95,hy),(95,hy)))
            if t>19.75:
                Yb=yb+hy*1.35;ink(c,[(x-150,Yb),(x+150,Yb)],11,k=i)
                for e in(-1,1):ink(c,box(x+e*140-15,Yb-58,30,116),8,fill=R,closed=True,k=(i,e))
                [disc(c,x+e*64*1.35,yb-118*1.35,24,Wh) or ink(c,circ(x+e*64*1.35,yb-118*1.35,24),6,closed=True,k=(i,e,7)) for e in(-1,1)]
        l=.5+.5*math.sin(t*14);hh=(95,-150-20*l)
        bean(c,540,1325,1.15,3,'wow' if t<21.1 else 'flat',True,t=t,look=(math.sin(t*3),-1),arms=((-90,-50),hh))
        hx,hy2=540+hh[0]*1.15,1325+hh[1]*1.15;ink(c,[(hx-26,hy2),(hx+26,hy2)],8,k=3);[disc(c,hx+e*26,hy2,13,R) for e in(-1,1)]
        text(c,'YOUR GYM',540,440,.1,K,0);tag(c,None,'STILL HERE',855,1200,vis(t,21.6,30),K,s2=58);tag(c,None,'STILL HERE',215,1200,vis(t,21.75,30),K,s2=58,rot=.05)
    def bus(s,c,x,y,z,p,n,t=0):
        if p<=0:return
        c.save();c.translate(x,y);c.scale(z,z)
        ink(c,box(-400,-250,800,250),11,prog=p,fill=R,closed=True,k='bus',j=2)
        if p>=.8:
            for i in range(5):
                wx=-365+i*138;rrect(c,wx,-215,118,110,14,Wh)
            for i in range(n):
                hx,hy=-345+(i%10)*72+(i//10)*30,-140-(i//10)*38+4*math.sin(t*12+i)
                disc(c,hx,hy,33,K);disc(c,hx,hy,26,Wh);[disc(c,hx+e*9,hy-3,4.5,K) for e in(-1,1)]
                ink(c,[(hx-8,hy+12),(hx,hy+(9 if n>5 else 16)),(hx+8,hy+12)],4,j=.3)
            rect(c,-395,-100,790,18,K)
            for e in(-230,230):disc(c,e,5,58,K);disc(c,e,5,26,Wh)
            disc(c,372,-40,16,Wh)
        c.restore()
    def Hh(s,c,t):
        sh=5*math.sin(t*22);s.bus(c,540,830+sh*.5,1.05,pg(t,22.68,.45),20,t);ink(c,[(50,896),(1030,892)],8,k='r1')
        if t>23.3:
            for e in range(5):ink(c,[(160+e*190,535-8*math.sin(t*12+e)),(150+e*195,500-8*math.sin(t*12+e))],8,K,k=e)
        tag(c,None,'MOST PEOPLE SEE THIS ONE',540,962,vis(t,25.3,40),K,s2=60,rot=-.02)
        q=pg(t,24.05,.4);s.bus(c,540+kf(t,[(24.05,500),(24.7,0)]),1270,.72,q and 1,1,t)
        if q>0:ink(c,[(50,1318),(1030,1314)],8,prog=q,k='r2')
        text(c,'1 PERSON SEES THIS ONE',540,1052,.1,K,0);text(c,'(ALMOST NOBODY SEES THIS ONE)',540,1060,44,K,vis(t,25.7,40))
        text(c,'YOUR BUS',540,440,90,K,vis(t,22.9,40))
    def I(s,c,t):
        x=kf(t,[(28.0,540),(28.35,300)]);rbox(c,x-210,450,420,850,pg(t,26.6,.25),K,k=1,r=56);
        if t>26.8:
            c.save();rrect(c,x-184,480,368,790,36);c.clip();rect(c,x-190,470,380,810,Wh);off=(eio(pg(t,26.95,.3))+eio(pg(t,27.4,.3))+eio(pg(t,27.85,.3)))*345
            for i in range(5):
                y=500+i*345-off+60;rect(c,x-184,y,368,265,(Y,Wh)[0]);rect(c,x-184,y+175,368,90,K);disc(c,x+90,y+70,42,R)
                ink(c,[(x-184,y+182),(x-100,y+168),(x-20,y+186),(x+70,y+168),(x+184,y+184)],10,Wh,k=i)
                bx=x-70;ink(c,[(bx,y+175),(bx+14,y+70)],9,k=i+9);poly(c,[(bx-60,y+92),(bx+14,y+38),(bx+92,y+98)],R if i%2 else Wh)
                ink(c,[(x-160,y+290),(x-145,y+278),(x-130,y+290),(x-145,y+308)],5,R,fill=R,closed=True,k=i);ink(c,[(x-105,y+292),(x+60,y+292)],6,k=i+3)
            c.restore()
        p=pg(t,28.3,.4)
        if p>0:
            r=random.Random(6)
            bean(c,905,1180,1.15*p,3,'flat',True,t=t,look=(-1,.2),k=5) if 0 else bean(c,770,1010,1.35*min(1,p*1.2),None,'flat' if t<28.95 else 'joy',True,t=t,look=(-1,.3),k=5)
            for i in range(26):
                q=pg(t,28.45+i*.02,.15);lv=i//7;xx=590+(i%7)*62+lv*26+r.uniform(-16,16);yy=1290-lv*78+r.uniform(-12,12)-90*(1-q)
                if q>0:
                    co=(Wh,R,K,Wh,Y)[i%5];a=r.uniform(-.6,.6);c.save();c.translate(xx,yy);c.rotate(a)
                    ink(c,[(-52,-28),(-20,-38),(20,-38),(52,-28),(40,2),(26,-6),(28,40),(-28,40),(-26,-6),(-40,2)],6,K if co!=K else Wh,fill=co,closed=True,k=i);c.restore()
            tag(c,None,'NOT POSTED',775,620,vis(t,28.95,40),R,c2=Wh,s2=74)
    def J(s,c,t):
        pts=[(540,1010)]+[(540+370*math.cos(a),900+300*math.sin(a)) for a in [math.pi*(1+q) for q in(.12,.5,.88)]]
        r=random.Random(2)
        for i,(x,y) in enumerate(pts[1:]):
            ink(c,[(540+(x-540)*.25,1010),(x,y+80)],7,R,pg(t,29.95+.1*i,.25),k=i);bean(c,x,y+110,1.15,(14,31,22)[i],'joy',hair=1+i%3,prog=pg(t,30.0+.1*i,.25),t=t,k=i)
        bean(c,540,1320,1.7,3,'ok' if t<30.7 else 'joy',True,t=t,look=(0,-1),arms=((-60,-235),(60,-235)) if t>30.2 else ((-95,-50),(95,-50)))
        text(c,'IT HAS A NAME',540,455,.1,K,0)
        for q in range(8):
            a=q*math.pi/4;
        p=pg(t,30.26,.3);[ink(c,[(540+e*40,470),(540+e*70,420)],10,R,p,k=e) for e in(-4,-2,0,2,4)]
    def Kk(s,c,t):
        z=kf(t,[(32.95,2.3),(34.0,1)]);c.save();c.rectangle(0,380,W,1000);c.clip();c.translate(540,1330);c.scale(z,z);c.translate(-540,-1330)
        for row in range(6,-1,-1):
            n=6+row;y=1330-row*112;sz=(.98-.085*row)
            if row==0:n=5
            for i in range(n):
                x=540+(i-(n-1)/2)*(980/n);hero=row==3 and i==4;f=row==0
                yy=y+(-22*abs(math.sin(t*8+i)) if f else 0)+(-34*abs(math.sin(t*7)) if hero and t>33.6 else 0)
                bean(c,x,yy,(1.15 if f else .7*sz+.1),(24,45,31,38,20)[i] if f else (3 if hero else (2,1,4,3,2,5,1)[(i+row)%7]),'joy' if f or hero or t>33.9 else 'ok',hero,hair=(i+row)%4 if not hero else 0,t=t,k=(row,i),arms=((-95,-200),(95,-200)) if hero and t>33.5 else ((-80,-50),(80,-50)))
            if row==1:rect(c,-200,1240,1500,0,K)
        c.restore()
        v=pg(t,33.55,.2)
        if v>0:
            bean(c,540,1000-30*abs(math.sin((t-33.55)*7)),.9,3,'joy',True,t=t,arms=((-95,-200),(95,-200)),k=77)
            ink(c,circ(540,890,140,150),14,R,v,closed=True,k='o');ink(c,[(540,560),(530,640),(540,725)],14,R,v,k=8);ink(c,[(505,690),(540,728),(572,686)],14,R,v,k=9);tag(c,None,'YOU',540,510,back(v),R,c2=Wh,s2=90)
    def L(s,c,t):
        bean(c,225,1330,1.35,1,'joy' if t>36.4 else 'ok',hair=3,prog=pg(t,34.45,.3),t=t,look=(.9,-.3),arms=((-85,-50),(120,-150)),k=4)
        p=pg(t,34.5,.3);rbox(c,395,480,580,830,p,k=2,r=26)
        if p>=1:
            text(c,'MY FRIENDS',685,560,70,K);ink(c,[(470,612),(690,606),(900,613)],7,R,pg(t,34.9,.25),k=1)
            q=pg(t,35.5,.5);g=pg(t,36.45,.3)
            if g>0:
                for i in range(12):a=i*math.pi/6+t*.6;ink(c,[(685+235*math.cos(a),890+235*math.sin(a)),(685+(235+45*g)*math.cos(a),890+(235+45*g)*math.sin(a))],11,R,k=i)
            bean(c,685,1075+bounce(t,36.45,40),1.75,3,'joy' if t>36.3 else 'ok',True,prog=q,t=t,crown=t>36.45,arms=((-110,-170),(110,-170)) if t>36.4 else ((-95,-50),(95,-50)),k=6)
            text(c,'#1',475,700,80,K,back(pg(t,35.66,.2)))
            tag(c,None,'THAT’S YOU',685,1215,vis(t,36.49,40),R,c2=Wh,s2=86)
# ---------------------------------------------------------------- 09 say hi
class S09:
    def __init__(s):
        s.dur,w=load('09');d=s.dur;n=s.snd=Snd(d)
        s.hi=[.05+i*.3 for i in range(7)]
        for i,q in enumerate(s.hi):n.pop(q,420+45*(i%4),.26)
        n.whoosh(2.2,.9,.2);n.ticks(2.35,3.55,48,700,2600,.07);n.thump(3.6,.7);n.thump(4.27,.45);n.thump(4.99,.45);n.whoosh(5.4,.4);n.ticks(5.7,6.3,14,1800,900,.07);n.thump(6.05,.5);n.thump(6.6,.6);n.whoosh(7.5,.5);n.ticks(7.7,8.4,10,1400,2000,.05)
        n.thump(9.13,.5)
        for i,m in enumerate((1047,1319,1568,2093)):n.add(9.13+i*.06,.13*np.sin(2*np.pi*m*np.arange(SR)/SR)*np.exp(-np.arange(SR)/SR*6))
        n.whoosh(9.75,.6,.2,up=False)
    G0=[(x,y) for y in range(-60,61) for x in range(-60,61)]
    def crowd(s,c,z,t,friend=0):
        "grid of people around the hero; z = zoom (1 = close)"
        cx,cy=540,1235;sx,sy=215*z,255*z;nx=int(560/sx)+2;up=int(520/sy)+2;dn=int(330/sy)+2
        if z<.16:
            sx2=max(sx,11.5);sy2=max(sy,11.5);nx=int(540/sx2)+1
            c.set_source_rgb(*K);m=min(up,int(470/sy2)) if sy2>11 else 40
            for j in range(-int(480/sy2),int(345/sy2)+1):
                for i in range(-nx,nx+1):
                    if i or j:c.new_sub_path();c.arc(cx+i*sx2,cy+j*sy2-20,sx2*.36,0,7)
            c.fill();disc(c,cx,cy-20,max(9,sx2*.5),R)
            if friend:
                fx,fy=cx-23*sx2,cy-24*sy2-20;disc(c,fx,fy,9+34*friend,Wh);ink(c,circ(fx,fy,9+34*friend),9,R,closed=True);disc(c,fx,fy,9,R)
            return
        HI={}
        order=[(1,0),(-1,0),(0,-1),(1,-1),(-1,-1),(2,0),(-2,0)]
        for i,q in enumerate(s.hi):
            if t>=q:HI[order[i]]=t-q
        for j in range(-up,dn+1):
            for i in range(-nx,nx+1):
                if (i,j)==(0,0):continue
                x,y=cx+i*sx,cy+j*sy
                if y<700-60 or y-212*z>1560:continue
                a=HI.get((i,j));g=a is not None and a<5 and t<5;k=(i*7+j*3)%4
                if y-240*z*.9<745:continue
                bean(c,x,y+(bounce(a,0,36*z,.26) if g else 0),.86*z,None,'joy' if g else 'ok',hair=k,t=0 if z>.9 else t,k=(i,j),look=(-cl(i,-1,1),-cl(j,-1,1)),arms=((-95,-50),(95,-175)) if g else ((-88,-50),(88,-50)),col=Wh)
                if g and a<.5 and z>.6:
                    bx,by=x+62*z,y-236*z;rrect(c,bx-52,by-38,104,72,26,K);text(c,'HI!',bx,by-2,46,Y)
        l=(0,0)
        for i,q in enumerate(s.hi):
            if q<=t<q+.3:l=order[i]
        bean(c,cx,cy,1.0*z,None,'joy',True,t=0,look=l,arms=((-95,-50),(95+10*math.sin(t*21),-195)),k='me')
    def draw(s,c,t):
        d=s.dur;boil(t);e=d-.1
        dk=kf(t,[(5.42,0),(5.6,1),(7.38,1),(7.56,0)]);rect(c,0,0,W,H,Y)
        z=kf(t,[(2.2,0),(3.4,1),(9.75,1),(e,0)]);Z=math.exp(math.log(.053)*z)
        fr=kf(t,[(7.9,0),(8.45,1)]) if 7.5<t<9.76 else 0
        cl_=pg(t,8.55,.3)*(1-pg(t,9.78,.25))
        if dk<1 and cl_<1:s.crowd(c,Z,t if t<9.7 else -1,fr)
        if cl_>0:
            c.save();r=1500*eio(cl_);c.new_path();c.arc(540,1100,max(1,r),0,7);c.clip();rect(c,0,0,W,H,Y)
            hf=pg(t,8.95,.18);up=hf*(1-.0)
            for i in range(14):a=i*math.pi/7+t*.4;p=pg(t,9.13,.2);ink(c,[(540+(95)*math.cos(a),870+95*math.sin(a)),(540+(95+80*p)*math.cos(a),870+(95+80*p)*math.sin(a))],12,R,p,k=i)
            b=bounce(t,9.05,50,.35)
            bean(c,330,1400+b,2.0,None,'joy',True,t=0,look=(1,0),arms=((-95,-60),(70+35*up,-120-145*up)),k=1);bean(c,750,1400+b,2.0,None,'joy',hair=2,t=0,look=(-1,0),arms=((-70-35*up,-120-145*up),(95,-60)),k=2)
            c.restore()
        # text
        h=hook(t,2.2,d-.72)
        text(c,'SAY HI TO EVERYONE',540,310,104,K,h,maxw=930);text(c,'ON EARTH. 1 A SECOND.',540,425,90,K,h,maxw=930);text(c,'IT TAKES 260+ YEARS',540,560,110,R,h,maxw=940)
        v=vis(t,2.4,5.45)
        if v>0:stroke_text(c,f'{int(264*eo((t-2.4)/1.2))}',540,430,330,R,v*(1+.08*math.sin(pg(t,3.6,.25)*math.pi)),K,0.01);text(c,'YEARS',540,640,130,K,v)
        for a,x,lb,ro in((4.2,310,'NO SLEEP',-.07),(4.92,735,'NO BREAKS',.06)):tag(c,None,lb,x,1000 if a<4.5 else 1170,vis(t,a,5.45),K,s2=100,rot=ro)
        if dk>0:
            rect(c,0,0,W,H,K,dk);v=vis(t,5.55,7.45)
            text(c,'START IN',540,330,100,Wh,v);yr=int(round(2026-264*eo((t-5.6)/.5)))
            text(c,str(yr),540,520,300,Y,v)
            x=lambda y:130+(y-1762)*(820/264);p=eo((t-5.7)/.6)
            if v>0:
                ink(c,[(130,1000),(540,1000),(130+820*1,1000)],16,Wh,p*dk,k=1);disc(c,130,1000,26*v,Y);text(c,'YOU START',104,925,54,Y,v,al=0)
                q=vis(t,6.45,7.45);ink(c,[(x(1776),985),(x(1776),1030),(x(1776)+30,1110)],9,R,q and 1,k=2) if q>0 else None
                tag(c,'USA FOUNDED','1776',370,1180,q,R,Wh,Wh,46,110,rot=-.04)
                text(c,'TODAY',950,930,54,Wh,vis(t,6.1,7.45));disc(c,950,1000,26*vis(t,6.1,7.45),R)
                text(c,'14 YEARS BEFORE THE USA',540,1400,72,Wh,vis(t,6.95,7.45),maxw=900)
        text(c,'OUT OF 8.3 BILLION',540,330,104,K,vis(t,7.56,8.6),maxw=920);text(c,'PEOPLE…',540,450,104,K,vis(t,7.66,8.6))
        v=vis(t,8.65,d-.75);text(c,'YOU FOUND YOUR',540,330,104,K,v,maxw=900);text(c,'BEST FRIEND',540,475,140,R,vis(t,8.86,d-.75),maxw=920)
        rect(c,0,1560,W,360,K);handle(c,Wh)
SC={'09':(S09,'09-say-hi__imperative-hook__voice1'),'10':(S10,'10-friendship-paradox__story__voice4')}
if __name__=='__main__':
    import sys
    n,mode=sys.argv[1:3];s=SC[n][0]()
    if mode=='r':render(n,s.draw,s.dur,s.snd,S+'../out/'+SC[n][1]+'.mp4')
    else:
        from PIL import Image
        ts=[float(x) for x in sys.argv[3:]];ims=[]
        for t in ts:
            f=frame(s.draw,t);ims.append(Image.frombytes('RGB',(W,H),bytes(f.get_data()),'raw','BGRX').resize((360,640)))
        cols=8;o=Image.new('RGB',(360*min(cols,len(ims)),640*((len(ims)+cols-1)//cols)));[o.paste(m,((i%cols)*360,(i//cols)*640)) for i,m in enumerate(ims)];o.save(f'/tmp/st{n}.png')

from lib import *
# ---------- 03 Cleopatra: a timeline with two distances
def cleo(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    rrect(c,-62,-150,124,170,55,K);rect(c,-62,-60,124,80,K)           # hair
    rrect(c,-36,-112,72,96,34,(.93,.66,.42));rect(c,-36,-112,72,22,K)  # face, fringe
    rect(c,-64,-122,128,15,R);disc(c,0,-128,13,R)
    for q in(-17,17):rrect(c,q-12,-72,24,9,4,K)
    rrect(c,-12,-40,24,8,4,R)
    poly(c,[(-22,-20),(22,-20),(62,40),(-62,40)],(.93,.66,.42));poly(c,[(-40,6),(40,6),(66,46),(-66,46)],Wh)
    c.restore()
def pyr(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-120,46),(0,-140),(120,46)],K);poly(c,[(0,-140),(120,46),(34,46)],(.2,.2,.2))
    c.set_source_rgb(*Y);c.set_line_width(4)
    for q in(-94,-48,0):
        w=120*(q+140)/186;c.move_to(-w,q);c.line_to(w,q);c.stroke()
    c.restore()
def phone(c,x,y,s,rot=0):
    c.save();c.translate(x,y-50);c.rotate(rot);c.scale(s,s);rrect(c,-50,-98,100,194,20,K);rrect(c,-40,-86,80,170,12,Wh)
    for i in range(3):
        for j in range(4):rrect(c,-32+i*23,-66+j*26,18,18,5,(R,K,Y)[(i+j)%3])
    c.restore()
class S03:
    def __init__(s):
        s.dur,w=load('03');s.out=4.0;s.inn=s.dur-.75
        n=s.snd=Snd(s.dur);n.whoosh(.75,.7);n.pop(1.75,500);n.whoosh(2.35,.8);n.thump(3.35,.5);n.ticks(4.6,6.3,22);n.thump(6.4,.4);n.ticks(7.0,8.3,18);n.thump(8.4,.5);n.whoosh(8.8,.5);n.thump(9.75,.7);n.whoosh(s.dur-.95,.6,up=False)
    def draw(s,c,t):
        d=s.dur;u=kf(t,[(d-1.0,0),(d-.35,1)])
        rect(c,0,0,W,H,Y);rect(c,0,1560,W,360,K);handle(c,Wh)
        yb=1300;X0,XC,X1=150,540,865
        z=kf(t,[(4.0,1),(4.5,1.45),(6.7,1.45),(7.1,1.5),(8.7,1.5),(9.1,1),(d-1,1)]);fx=kf(t,[(4.0,540),(4.5,370),(6.7,370),(7.1,690),(8.7,690),(9.1,540)])
        c.save();c.translate(540,yb);c.scale(z,z);c.translate(-fx,-yb)
        rect(c,-900,yb,2900,12,K)
        g1=kf(t,[(.75,.16),(1.7,1),(d-1.0,1),(d-.4,.16)]);g0=kf(t,[(2.35,.16),(3.35,1),(d-1.0,1),(d-.4,.16)])
        rect(c,XC-(XC-X0)*g0,yb+34,(XC-X0)*g0,44,K);rect(c,XC,yb+34,(X1-XC)*g1,44,R)
        hop=lambda a,h=26:-h*abs(math.sin((t-a)*math.pi/.3)) if a<t<a+.6 else 0
        anc=kf(t,[(9.5,0),(9.75,1),(d-1.0,1),(d-.6,0)])
        pyr(c,X0+5,yb-46*(1+.75*anc)+hop(3.3),1.0+.75*anc);cleo(c,XC,yb-46+hop(.05,34)+hop(2.35,24),1.15);phone(c,X1,yb-46+hop(1.65),1.05,.12*math.sin(t*60)*(1 if 1.65<t<2.2 or 7.0<t<7.5 else 0))
        c.restore()
        h=hook(t,s.out,s.inn)
        text(c,'CLEOPATRA LIVED',540,330,112,K,h,maxw=960);text(c,'CLOSER TO THE',540,455,112,K,h);text(c,'iPHONE',540,590,150,R,h)
        text(c,'THAN TO THE BUILDING',540,735,68,K,h);text(c,'OF THE GREAT PYRAMID',540,815,68,K,h)
        v=vis(t,4.3,6.8);n=int(2500*eo((t-4.5)/1.8))
        text(c,'PYRAMID → CLEOPATRA',540,360,72,K,v);text(c,'~'+f'{n:,}',540,540,240,K,v);text(c,'YEARS',540,775,110,K,v)
        v=vis(t,6.95,8.85);n=int(2075*eo((t-7.0)/1.35))
        text(c,'CLEOPATRA → iPHONE',540,360,72,K,v);text(c,f'{n:,}',540,540,250,R,v);text(c,'YEARS',540,775,110,R,v)
        v=vis(t,9.0,d-.85)
        text(c,'TO HER, IT WAS',540,350,92,K,v);tag(c,None,'ALREADY ANCIENT',540,570,vis(t,9.7,d-.85),R,s2=100,c2=Wh)
# ---------- 04 Pizza
CR,CH=(.72,.36,.07),(1,.95,.76)
def pizza(c,x,y,r,rot=0,a=1,seed=1,n=9):
    if r<=1:return
    disc(c,x,y,r,CR,a);disc(c,x,y,r*.9,CH,a)
    for i in range(n):
        q=rot+i*2.39996;p=r*.76*math.sqrt((i+.5)/n);disc(c,x+p*math.cos(q),y+p*math.sin(q),r*.115,R,a)
class S04:
    def __init__(s):
        s.dur,w=load('04');d=s.dur;s.out=4.1;s.inn=d-.72
        n=s.snd=Snd(d);n.thump(.12,.45);n.pop(1.9,520);n.pop(2.2,620);n.thump(3.4,.5);n.thump(3.75,.6);n.whoosh(4.3,.6);n.thump(5.0,.6);n.pop(5.9,700,.3);n.whoosh(6.9,.5);n.ticks(7.2,8.1,16);n.thump(8.15,.4);n.pop(8.95,450);n.thump(9.5,.6);n.whoosh(d-.75,.5,up=False)
    def draw(s,c,t):
        d=s.dur;rect(c,0,0,W,H,Y);rect(c,0,1560,W,360,K);handle(c,Wh)
        BX,BY,BR=320,1180,250;sm=[(790,1000),(790,1350)];r12=BR*12/18
        # phases: m melt, k crust, o offer
        m=kf(t,[(4.2,0),(4.95,1),(6.85,1),(7.15,0)]);k=kf(t,[(6.85,0),(7.2,1),(8.6,1),(8.85,0)])
        o=kf(t,[(8.7,0),(8.95,1),(d-.7,1),(d-.25,0)])
        bou=lambda a:1+.1*math.sin((t-a)*math.pi/.25) if a<t<a+.25 else 1
        rot=kf(t,[(0,0),(3.8,1.5),(d-.8,1.5),(d-.15,0)],lambda x:cl(x) if t<3.8 else eio(x))
        bx=kf(t,[(4.2,BX),(4.95,540),(6.85,540),(7.15,BX)])
        by=kf(t,[(4.2,BY),(4.95,1080),(6.85,1080),(7.15,BY)])
        br=(BR+(440-BR)*m)*(1-.45*k)*bou(.1)
        byy=by-260*k
        # ring highlight
        if m>.99 and 5.5<t<6.9:
            pass
        fade=kf(t,[(8.7,1),(8.95,.25),(d-.7,.25),(d-.3,1)]) if False else 1
        pizza(c,bx,byy,br,rot)
        if m>.99 and t>5.3:disc(c,bx,byy,br*(1+.03*max(0,math.sin((t-5.3)*11))),R)
        rr=440*math.sqrt(2)*12/18
        for i,(x,y) in enumerate(sm):
            a=1.9+.3*i;q=bou(a)*bou(3.37+.35*i)
            X=x+(540-x)*m;Yy=y+(1080-y)*m
            r=(r12+(rr-r12)*m)*q
            if k>0:X=x+(BX-x)*k+(-95+190*i)*k;Yy=y+(1210-y)*k;r*=(1-.45*k)
            pizza(c,X,Yy,r,rot*(-1)+i,1,n=7)
            if m<.05 and k<.05:q2=hook(t,4.1,d-.6);disc(c,X,Yy,80*q2,K);text(c,'12″',X+4,Yy,80,Y,q2)
        if m<.05 and k<.05:q2=hook(t,4.1,d-.6);disc(c,bx,byy,118*q2,K);text(c,'18″',bx+6,byy,122,Y,q2)
        # crust bars, 9 px per inch
        if k>.9:
            g=eo((t-7.2)/.9);L=8*g
            rect(c,BX+215,byy-40,18*math.pi*L*.7,80,CR);rect(c,BX+215,1210-40,24*math.pi*L*.7,80,CR)
            text(c,f'{18*math.pi*g:.0f}″',BX+215,byy-90,84,K,1,al=0);text(c,f'{24*math.pi*g:.0f}″',BX+215,1210+92,84,K,1,al=0)
        h=hook(t,s.out,s.inn)
        text(c,'ONE 18″ PIZZA',540,350,136,K,h,maxw=940);text(c,'IS BIGGER THAN',540,490,84,K,h);text(c,'TWO 12″ PIZZAS',540,630,136,R,h,maxw=940)
        tag(c,None,'YES, TWO.',290,800,vis(t,3.35,4.15),K,s2=84)
        v=vis(t,4.5,6.85);text(c,'BOTH 12″ PIZZAS',540,330,96,K,v);text(c,'MELTED TOGETHER',540,440,96,K,v)
        tag(c,'STILL LEFT OVER','+12% PIZZA',540,1080,vis(t,5.75,6.85),R,Wh,Wh,48,104)
        v=vis(t,7.0,8.75);text(c,'AND THE BIG ONE HAS',540,350,80,K,v);tag(c,None,'LESS CRUST',540,500,vis(t,7.75,8.75),R,c2=Wh,s2=124)
        v=vis(t,8.9,d-.72);text(c,'“TWO MEDIUMS FOR',540,350,92,K,v);text(c,'THE PRICE OF ONE?”',540,460,92,K,v)
        q=vis(t,9.45,d-.72,.18)
        if q>0:
            c.set_source_rgb(*R);c.set_line_width(44);c.set_line_cap(cairo.LINE_CAP_ROUND);L=300*q
            for a,b in((1,1),(1,-1)):c.move_to(790-L*.6*a,1175-L*b);c.line_to(790+L*.6*a,1175+L*b);c.stroke()
            tag(c,None,'NOPE',540,620,q,K,s2=110)
# ---------- 05 Birthday
def man(c,x,y,s,col):
    disc(c,x,y-14*s,13*s,col);c.set_source_rgb(*col);c.new_sub_path();c.arc(x,y+24*s,22*s,math.pi,0);c.close_path();c.fill()
def hat(c,x,y,s):
    poly(c,[(x-13*s,y-24*s),(x+13*s,y-24*s),(x,y-60*s)],R);disc(c,x,y-60*s,5*s,Wh)
class S05:
    def __init__(s):
        s.dur,w=load('05');d=s.dur;s.out=3.55;s.inn=d-.72
        n=s.snd=Snd(d);n.ticks(.1,1.1,23,700,1900,.09);n.pop(1.8,500);n.pop(2.1,650);n.thump(3.05,.6);n.ticks(3.75,4.7,23,900,1500,.07);n.whoosh(5.0,.6);n.ticks(5.0,6.3,40,900,2600,.06);n.thump(6.5,.6);n.whoosh(7.7,.5);n.ticks(7.9,8.9,57,900,2800,.05);n.thump(9.0,.8);n.pop(10.25,500);n.whoosh(d-.85,.6,up=False)
        s.pa=[(i,j) for i in range(57) for j in range(i)];random.Random(3).shuffle(s.pa)
    def draw(s,c,t):
        d=s.dur;dk=kf(t,[(7.6,0),(7.85,1),(d-.9,1),(d-.55,0)]);bg=mix(Y,K,dk);fg=mix(K,Wh,dk)
        rect(c,0,0,W,H,bg);rect(c,0,1560,W,360,K);handle(c,Wh)
        cx,cy,r=540,1175,335
        N=kf(t,[(7.75,23),(8.8,57),(d-.9,57),(d-.4,23)]);M=int(math.ceil(N-1e-6))
        def P(i,rr=r):a=-math.pi/2+2*math.pi*i/N;return cx+rr*math.cos(a),cy+rr*math.sin(a)
        ln=kf(t,[(5.0,0),(6.4,1),(d-.9,1),(d-.55,0)],lambda x:cl(x))
        if ln>0:
            c.set_source_rgba(*(mix(K,Y,dk)),.75 if N<24 else .28);c.set_line_width(3 if N<24 else 1.3)
            lim=ln*len(s.pa)
            for q,(i,j) in enumerate(s.pa):
                if q>lim:break
                if i<M:c.move_to(*P(i,r-50));c.line_to(*P(j,r-50))
            c.stroke()
        A,B=3,17
        pr=kf(t,[(1.8,0),(2.6,1),(3.6,1),(3.8,0),(8.9,0),(9.2,1),(d-.9,1),(d-.6,0)])
        if pr>0:
            a,b=P(A,r-50),P(B,r-50);c.set_source_rgb(*R);c.set_line_width(14);c.set_line_cap(cairo.LINE_CAP_ROUND);c.move_to(*a);c.line_to(a[0]+(b[0]-a[0])*pr,a[1]+(b[1]-a[1])*pr);c.stroke()
        sz=kf(N,[(23,1.35),(57,.72)],lambda x:x)
        for i in range(M):
            x,y=P(i);hp=0
            for a0 in(.1,1.15,2.2):
                q=(t-a0-i*.043)/.25
                if 0<q<1:hp=-30*math.sin(q*math.pi)
            sel=i in(A,B);man(c,x,y+hp,sz,R if sel else fg)
            if sel:hat(c,x,y+hp,sz)
            if 3.75+i*.042<t<4.95:text(c,str(i+1),*P(i,r-66),44,K,back((t-3.75-i*.042)/.15))
        h=hook(t,s.out,s.inn)
        text(c,'23 PEOPLE',540,330,170,R,h,maxw=940);text(c,'IN A ROOM.',540,480,120,K,h);text(c,'2 PROBABLY SHARE',540,600,82,K,h);text(c,'A BIRTHDAY.',540,690,82,K,h)
        if t<3.6 or t>s.inn:tag(c,'CHANCE','50.7%',540,1175,vis(t,2.95,3.6),K,s1=46,s2=130)
        v=vis(t,3.7,4.95);text(c,'PEOPLE',540,400,180,K,v)
        if 3.95<t<4.95:rect(c,150,392,780*eo((t-4.25)/.3),20,R)
        v=vis(t,5.05,7.65);text(c,'PAIRS.',540,360,190,R,v);tag(c,None,f'{int(253*cl((t-5.0)/1.4))}',540,590,vis(t,5.7,7.65),K,s2=170)
        v=vis(t,7.85,d-.85);text(c,f'{M} PEOPLE',540,340,150,Wh,v)
        tag(c,None,'99%',540,560,vis(t,9.0,d-.85),R,c2=Wh,s2=220);tag(c,None,'TRY IT TONIGHT',540,1175,vis(t,10.2,d-.85),Wh,c2=K,s2=90)
# ---------- 06 1 %
class S06:
    def __init__(s):
        s.dur,w=load('06');d=s.dur;s.out=1.75;s.inn=d-.7
        n=s.snd=Snd(d);n.ticks(.1,3.2,60,500,2600,.07);n.thump(3.3,.8);n.pop(4.35,350);n.thump(5.0,.4);n.thump(5.45,.9);n.whoosh(6.05,.4,up=False);n.ticks(6.4,8.0,36,1800,500,.07);n.pop(8.2,900,.3);n.whoosh(d-.8,.5)
    def draw(s,c,t):
        d=s.dur;dk=kf(t,[(6.05,0),(6.3,1),(d-.85,1),(d-.5,0)]);bg=mix(Y,K,dk);fg=mix(K,Wh,dk)
        rect(c,0,0,W,H,bg);rect(c,0,1500,W,420,mix(K,(.22,.22,.22),dk));handle(c,Wh)
        day=kf(t,[(.1,0),(3.25,365),(6.05,365),(6.3,0)],lambda x:cl(x) if t<4 else eio(x))
        B=116
        if t<6.3:v=1.01**day
        elif t<d-.8:day=365*cl((t-6.4)/1.6);v=.99**day
        else:v=kf(t,[(d-.8,.99**365),(d-.3,1)]);day=kf(t,[(d-.8,365),(d-.3,0)])
        
        if 4<t<6.05:v=kf(t,[(4.15,1.01**365),(4.4,4.65),(5.38,4.65),(5.5,1.01**365)])
        sd=B*math.sqrt(v);g=1500;z=kf(t,[(6.05,1),(6.35,3.2),(d-.85,3.2),(d-.35,1)])
        x=540;wob=1+.05*math.sin((t-5.43)*38)*math.exp(-(t-5.43)*7) if 5.43<t<6.05 else 1
        if .0<t<.35:wob=1+.18*math.sin(t/.35*math.pi)
        def guy(x,sd,col,wy=1):
            w,h=sd/math.sqrt(wy),sd*wy;c.set_source_rgb(*col);rrect(c,x-w/2,g-h,w,h,sd*.09,col)
            e=sd*.09;sad=t>6.6 and t<d-.7
            for q in(-1,1):disc(c,x+q*w*.2,g-h*.6,e,Wh);disc(c,x+q*w*.2,g-h*.6+(e*.35 if sad else -e*.2),e*.5,K)
            c.set_source_rgb(*Wh);c.set_line_width(sd*.05);c.set_line_cap(cairo.LINE_CAP_ROUND);c.new_sub_path()
            if sad:c.arc(x,g-h*.2,w*.13,math.pi*1.15,math.pi*1.85)
            else:c.arc(x,g-h*.38,w*.17,math.pi*.15,math.pi*.85)
            c.stroke()
        if 6.35<t<d-.8:
            c.set_source_rgb(*Wh);c.set_line_width(6);c.set_dash([18,12]);c.rectangle(x-B*1.6,g-B*3.2,B*3.2,B*3.2);c.stroke();c.set_dash([]);
            xo=9*math.sin(t*30)*cl((t-8)*4) if t<d-.8 else 0;c.save();c.translate(x+xo,g);c.scale(z,z);c.translate(-x,-g);guy(x,sd,R);c.restore()
            text(c,'YOU ON DAY 1',540,g-B*3.2-50,46,Wh,vis(t,6.4,d-.8))
        else:c.save();c.translate(x,g);c.scale(z,z);c.translate(-x,-g);guy(x,sd,R,wob);c.restore()
        if False: # expected size
            q=eo((t-4.25)/.25);e=B*math.sqrt(4.65);c.set_source_rgba(*Wh,q);c.set_line_width(10);c.set_dash([26,16]);c.rectangle(x-e/2,g-e,e,e);c.stroke();c.set_dash([])
        h=hook(t,99,0) if t<3.35 else hook(t,3.35,s.inn)
        text(c,'1% BETTER',540,330,160,K,h,maxw=940);text(c,'EVERY DAY =',540,475,110,K,h);text(c,'38× IN A YEAR',540,615,130,R,h,maxw=940)
        if .1<t<3.3 :pass
        if 1:text(c,f'DAY {max(1,round(day))}',540,1560,72,Wh,1)
        v=vis(t,3.5,5.35);text(c,'YOU EXPECTED',540,350,96,K,v);text(c,'5×',540,540,240,K,vis(t,4.3,5.35))
        if 4.8<t<5.35:c.save();c.translate(540,540);c.rotate(-.12);rect(c,-230,-13,460*eo((t-4.8)/.2),26,R);c.restore()
        v=vis(t,5.4,6.1,.16);text(c,'38×',540,480,400,R,v)
        v=vis(t,6.35,d-.8);text(c,'1% WORSE',540,340,150,Wh,v);text(c,'EVERY DAY',540,480,110,Wh,v)
        tag(c,'YOU KEEP',f'{max(3,round(100*.99**day))}%',540,720,vis(t,6.6,d-.8),R,Wh,Wh,50,170)
# ---------- 07 Deck
RK=['A','2','3','4','5','6','7','8','9','10','J','Q','K'];SU='♠♥♣♦'
def card(c,x,y,i,w=72,rot=0,sc=1,back_=False):
    h=w*1.42;c.save();c.translate(x,y);c.rotate(rot);c.scale(sc,sc);rrect(c,-w/2-2,-h/2-2,w+4,h+4,11,K);rrect(c,-w/2,-h/2,w,h,9,Wh)
    if back_:rrect(c,-w/2+7,-h/2+7,w-14,h-14,6,R)
    else:
        s=i//13;col=R if s in(1,3) else K;text(c,RK[i%13],0,-h*.2,w*.52,col)
        c.set_font_face(cairo.ToyFontFace('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD));c.set_font_size(w*.62);c.set_source_rgb(*col);e=c.text_extents(SU[s]);c.move_to(-e.width/2-e.x_bearing,h*.23-e.height/2-e.y_bearing);c.show_text(SU[s])
    c.restore()
class S07:
    def __init__(s):
        s.dur,w=load('07');d=s.dur;s.out=2.35;s.inn=d-.72
        n=s.snd=Snd(d)
        for b in(.05,.62,1.2,1.78):n.whoosh(b,.45,.12);n.ticks(b+.1,b+.45,9,1500,2300,.06)
        n.ticks(2.6,4.4,68,900,2600,.07);n.thump(4.4,.8);n.whoosh(4.75,.4);n.ticks(5.9,8.0,34,1200,2400,.06);n.thump(9.35,.8);n.pop(10.1,500);n.whoosh(d-1.0,.7)
        rg=random.Random(11);s.pm=[list(range(52))]
        for _ in range(4):q=list(range(52));rg.shuffle(q);s.pm.append(q)
        s.stars=[(rg.uniform(60,1020),rg.uniform(880,1500)) for _ in range(9)]
    def pos(s,k):return 540+(k%13-6)*76,960+(k//13)*122
    def draw(s,c,t):
        d=s.dur;dk=kf(t,[(4.7,0),(4.95,1),(d-1.05,1),(d-.75,0)]);rect(c,0,0,W,H,mix(Y,K,dk));rect(c,0,1560,W,360,K);handle(c,Wh)
        # cards
        T=[.05,.62,1.2,1.78,2.35]
        out=kf(t,[(2.4,0),(2.8,1),(d-1.0,1),(d-.2,0)],lambda x:x)
        for i in range(52):
            p=s.pos(s.pm[0][i]);rot=0
            if t<3:
                for k in range(4):
                    u=eio((t-T[k]-.002*i)/.42)
                    if u>0:
                        q=s.pos(s.pm[k+1][i]);p0=p;p=(p0[0]+(q[0]-p0[0])*u,p0[1]+(q[1]-p0[1])*u-70*math.sin(math.pi*u));rot=.5*math.sin(math.pi*u)*(1 if i%2 else -1)
            o=eio(out*1.25-.25*(i%13)/13)
            if o>0:
                a=i*2.4;p=(p[0]+math.cos(a)*1300*o,p[1]+math.sin(a)*1500*o);rot+=3*o*(1 if i%2 else -1)
            if o<.98:card(c,*p,i,rot=rot)
        # 52!
        ds=str(math.factorial(52));ds=(' '*((3-len(ds)%3)%3)+ds);gr=[ds[i:i+3].strip() for i in range(0,len(ds),3)]
        v=vis(t,2.55,4.8)
        if v>0:
            text(c,'POSSIBLE ORDERS:',540,330,96,K,v);nn=int(cl((t-2.6)/1.8)*len(gr))+1
            for q in range(min(nn,len(gr))):
                r,co=divmod(q,4);text(c,gr[q],180+co*240,490+r*165,108,R if q==0 else K,vis(t,2.6+1.8*q/len(gr)-.02,4.8,.12))
        # everyone shuffles
        v=vis(t,4.95,8.5)
        if v>0:
            text(c,'EVERYONE ON EARTH',540,340,100,Wh,v,maxw=940);text(c,'1 SHUFFLE A SECOND',540,470,86,Y,vis(t,5.95,8.5))
            text(c,'SINCE THE BIG BANG',540,590,86,R,vis(t,7.1,8.5))
            for q in range(70):
                x=135+(q%10)*90;y=790+(q//10)*108;a=t-4.95-.006*q
                if a>0:
                    j=-14*abs(math.sin((t*7+q*1.7))) if t>5.9 else 0
                    col=Wh if t<5.9 or int(t*8+q*.37)%3 else R
                    man_(c,x,y+j,1.2*min(1,a/.15),col)
        v=vis(t,8.55,d-1.0)
        if v>0:
            text(c,'ORDERS SEEN SO FAR:',540,330,88,Wh,v)
            z='0.'+'0'*38+'4%';k=max(2,int(cl((t-8.6)/.75)*len(z)));z=z[:k]
            for q in range(0,len(z),9):text(c,z[q:q+9],110,500+q//9*160,138,R if '4' in z[q:q+9] else Wh,1,al=0)
            tag(c,None,'BASICALLY NONE',540,1380,vis(t,9.35,d-1.0),R,c2=Wh,s2=100)
        h=hook(t,s.out,s.inn)
        text(c,'SHUFFLE A DECK.',540,320,126,K,h,maxw=940);text(c,'THAT ORDER HAS',540,460,96,K,h);text(c,'NEVER EXISTED',540,590,132,R,h,maxw=940);text(c,'BEFORE. (ALMOST CERTAINLY)',540,715,60,K,h)
def man_(c,x,y,s,col):
    if s>.05:man(c,x,y,s,col)
# ---------- 08 Trees
def tree(c,x,y,s,k=0):
    if s<=.02:return
    c.save();c.translate(x,y);c.scale(s,s);rect(c,-7,-30,14,30,(.45,.25,.08))
    g=((.05,.45,.2),(.08,.55,.25),(.03,.37,.17))[k%3]
    if k%2:
        for q,w in((-24,40),(-52,32),(-78,23)):poly(c,[(-w,q),(w,q),(0,q-44)],g)
    else:disc(c,0,-66,38,g);disc(c,-22,-48,26,g);disc(c,22,-48,26,g)
    c.restore()
def star(c,x,y,r,rot=0,col=Wh):poly(c,[(x+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5),y-(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5)) for i in range(10)],col)
class S08:
    def __init__(s):
        s.dur,w=load('08');d=s.dur;s.out=2.8;s.inn=d-.7;rg=random.Random(5)
        s.st=[(rg.uniform(0,W),rg.uniform(0,1560),rg.uniform(1.5,5),rg.random()) for _ in range(420)]
        s.tr=sorted([(rg.uniform(-10,W+10),rg.uniform(0,1),rg.uniform(.75,1.25),rg.randrange(6)) for _ in range(330)],key=lambda q:q[1])
        n=s.snd=Snd(d);n.ticks(.08,.7,9,600,1200,.1);n.pop(.45,350);n.ticks(1.5,2.3,14,2000,3200,.06);n.whoosh(2.75,.5);n.thump(3.95,.5);n.whoosh(5.05,.6);n.ticks(5.2,6.2,30,500,1100,.08);n.thump(6.25,.8);n.whoosh(6.75,.4)
        for i in range(7):n.pop(7.2+i*.19,380+i*60,.28)
        n.thump(8.65,.6);n.whoosh(9.3,.5);n.whoosh(d-.75,.5,up=False)
    def draw(s,c,t):
        d=s.dur
        hz=kf(t,[(2.75,960),(3.1,1700),(5.05,1700),(5.6,60),(6.7,60),(7.0,1700),(9.2,1700),(9.6,1330),(d-.7,1330),(d-.15,960)])
        rect(c,0,0,W,H,K)
        for x,y,r,p in s.st:
            tw_=(math.sin(t*7+p*40)-math.sin(p*40))*.35 if t<d-.35 else 0
            if y<hz and not(r>2.6 and 270<y<1150 and 60<x<1020):disc(c,x,y,r*(1+tw_),Wh,.35+.6*p)
        if hz<1900:rect(c,0,hz,W,H-hz,Y)
        if hz<1650:
            den=kf(t,[(4.9,.2),(6.2,1),(6.9,1),(7.0,.2)])
            for i,(x,q,sz,k) in enumerate(s.tr):
                if (i*37%330)/330>den:continue
                y=hz+90+q*(1560-hz-90);dep=.7+.9*q
                if hz>900 and y>1540:continue
                pop=1
                if t<2.75:
                    w=((t-.03)%.9-(x/W)*.55)/.33;pop=1+.35*math.sin(w*math.pi) if 0<w<1 and t>.03 else 1
                pop*=back((t-5.1-(i*37%330)/330*1.0)/.2) if 4.9<t<6.6 and (i*37%330)/330>.2 else 1
                if hz<900 and y<960 and t<6.8:continue
                tree(c,x,y,sz*dep*pop,k)
        rect(c,0,1560,W,360,K if t<0 else (K));handle(c,Wh)
        h=hook(t,s.out,s.inn)
        text(c,'THERE ARE MORE',540,1040,0.01,K,0)
        text(c,'MORE TREES',540,340,165,Y,h,maxw=940);text(c,'ON EARTH',540,475,96,Y,h)
        text(c,'THAN STARS',540,625,150,Wh,h,maxw=900);text(c,'IN THE MILKY WAY',540,755,88,Wh,h)
        v=vis(t,2.95,5.1);text(c,'STARS IN THE MILKY WAY',540,560,72,Wh,v);text(c,'UP TO',540,700,90,Wh,vis(t,3.65,5.1));text(c,'400',540,880,300,Wh,vis(t,3.9,5.1));text(c,'BILLION',540,1090,170,Wh,vis(t,4.65,5.1))
        v=vis(t,5.4,6.8);text(c,'TREES ON EARTH',540,300,96,K,v);text(c,'3 TRILLION',540,460,190,R,vis(t,5.85,6.8),maxw=960);text(c,'= 3,000 BILLION',540,620,90,K,vis(t,6.2,6.8))
        v=vis(t,7.0,9.3)
        if v>0:
            text(c,'FOR EVERY STAR',540,340,104,Wh,v);star(c,540,1040,130*v*(1+.05*math.sin(t*9)),.1*math.sin(t*3),Y)
            for i in range(7):
                a=-math.pi/2+i*2*math.pi/7;tree(c,540+330*math.cos(a),1040+330*math.sin(a)+70,2.0*min(v,back((t-7.2-i*.19)/.2)) if t>7.2+i*.19 else 0,i)
            tag(c,None,'7+ TREES',540,510,vis(t,8.35,9.3),R,c2=Wh,s2=130)
        v=vis(t,9.55,d-.7);tag(c,None,'LOOK UP TONIGHT',540,620,v,Y,c2=K,s2=100)
ALL={'03':S03,'04':S04,'05':S05,'06':S06,'07':S07,'08':S08}

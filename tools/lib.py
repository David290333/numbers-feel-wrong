import cairo,math,json,subprocess,os,random,numpy as np,uharfbuzz as hb,soundfile as sf
S=os.path.dirname(os.path.abspath(__file__))+'/'
W,H,FPS,SR=1080,1920,30,44100
Y=(1,212/255,0);K=(20/255,)*3;R=(1,59/255,31/255);Wh=(1,1,1);G=(.45,.38,.05)
FP='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
_b=hb.Blob.from_file_path(FP);_f=hb.Font(hb.Face(_b));UPM=_f.face.upem
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def eo(x):x=cl(x);return 1-(1-x)**3
def eio(x):x=cl(x);return x*x*(3-2*x)
def back(x):
    x=cl(x);c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def kf(t,ks,e=eio):
    if t<=ks[0][0]:return ks[0][1]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b:return u+(v-u)*e((t-a)/(b-a))
    return ks[-1][1]
def mix(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def vis(t,a,b,i=.22,o=.13):
    "0..1 pop scale, visible from a to b"
    if t<a or t>b:return 0
    return min(back((t-a)/i) if t<a+i else 1,(b-t)/o if t>b-o else 1)
def hook(t,out,inn,o=.15,i=.25):
    if t<=out:return 1
    if t<out+o:return 1-(t-out)/o
    if t<inn:return 0
    return back((t-inn)/i)
_c={}
def shape(s,trk=-.012):
    k=(s,trk)
    if k not in _c:
        b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(_f,b,{'kern':True,'case':True,'tnum':False})
        x=0;g=[]
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            g.append((i.codepoint,x/UPM));x+=p.x_advance+trk*UPM
        _c[k]=(g,x/UPM-trk)
    return _c[k]
def tw(s,size):return shape(s)[1]*size
_face=None
def text(c,s,x,y,size,col,sc=1,al=.5,rot=0,maxw=None,a=1):
    "y = vertical centre of the caps"
    if sc<=.01:return
    if maxw and tw(s,size)>maxw:size*=maxw/tw(s,size)
    g,w=shape(s);c.save();c.translate(x,y);c.rotate(rot);c.scale(sc,sc)
    c.set_font_face(cairo.ToyFontFace('Inter Display Black'));c.set_font_size(size);c.set_source_rgba(*col,a)
    ox=-w*size*al;oy=.364*size
    c.show_glyphs([cairo.Glyph(i,ox+q*size,oy) for i,q in g]);c.restore()
def rect(c,x,y,w,h,col,a=1):c.set_source_rgba(*col,a);c.rectangle(x,y,w,h);c.fill()
def rrect(c,x,y,w,h,r,col=None):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
    if col:c.set_source_rgb(*col);c.fill()
def disc(c,x,y,r,col,a=1):
    if r>0:c.set_source_rgba(*col,a);c.new_sub_path();c.arc(x,y,r,0,2*math.pi);c.fill()
def poly(c,pts,col):
    c.set_source_rgb(*col);c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.fill()
def tag(c,l1,l2,x,y,s,bg=K,c1=Wh,c2=Y,s1=42,s2=70,rot=-.05):
    if s<=.01:return
    w=max(tw(l1,s1) if l1 else 0,tw(l2,s2))+80;h=(s1*1.15 if l1 else 0)+s2*1.0+62
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rect(c,-w/2,-h/2,w,h,bg)
    if l1:text(c,l1,0,-h/2+34+s1*.4,s1,c1);text(c,l2,0,h/2-34-s2*.38,s2,c2)
    else:text(c,l2,0,0,s2,c2)
    c.restore()
def handle(c,col=K,a=.55,y=1640):text(c,'@numbers.feel.wrong',540,y,42,col,a=a)
class Snd:
    def __init__(s,d):s.n=int(round(d*SR));s.b=np.zeros(s.n+SR*2);s.r=np.random.default_rng(4)
    def add(s,t,x):
        i=int(max(0,t)*SR)
        if i<s.n:s.b[i:i+len(x)]+=x[:len(s.b)-i]
    def tick(s,t,f=1800,g=.12):
        n=np.arange(int(.03*SR))/SR;s.add(t,g*np.sin(2*np.pi*f*n)*np.exp(-n*180))
    def pop(s,t,f=420,g=.25):
        n=np.arange(int(.12*SR))/SR;s.add(t,g*np.sin(2*np.pi*(f*n+f*3*n*n))*np.exp(-n*35)*np.minimum(1,n*800))
    def thump(s,t,g=.6):
        n=np.arange(int(.4*SR))/SR;s.add(t,g*np.sin(2*np.pi*(48*n+7*(1-np.exp(-n*28))))*np.exp(-n*10)*np.minimum(1,n*700)+.12*g*s.r.normal(size=len(n))*np.exp(-n*70))
    def whoosh(s,t,d=.45,g=.16,up=True):
        m=int(d*SR);x=s.r.normal(size=m);o=np.zeros(m);y1=0
        fc=np.linspace(.02,.22,m) if up else np.linspace(.22,.02,m)
        for i in range(m):y1+=fc[i]*(x[i]-y1);o[i]=y1
        s.add(t,g*2.2*o*np.sin(np.pi*np.arange(m)/m)**2)
    def ticks(s,a,b,n,f0=900,f1=2200,g=.08):
        for i in range(n):s.tick(a+(b-a)*i/n,f0+(f1-f0)*i/n,g)
def load(n):
    d=json.load(open(S+n+'.json'));return d['dur'],d['words']
def frame(draw,t,path=None):
    sf_=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf_);c.set_antialias(cairo.ANTIALIAS_GOOD);draw(c,t)
    if path:sf_.write_to_png(path)
    return sf_
def nfr(d):return int(math.ceil(d*FPS-1e-6))
def render(name,draw,dur,snd,out):
    N=nfr(dur);tmp=S+name+'_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
    for i in range(N):
        s=frame(draw,0 if i==N-1 else i/FPS);s.flush();p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0
    v,_=sf.read(S+name+'_v.wav');n=int(N/FPS*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n]
    e=np.convolve(np.abs(v),np.ones(2205)/2205,'same');duck=1-.6*np.clip(e/ (e.max()*.35),0,1)
    fx=snd.b[:n];f=np.minimum(1,(n-np.arange(n))/(0.01*SR));x=v/np.abs(v).max()*.8+fx*duck*.75*f
    sf.write(S+name+'_mix.wav',x*.7,SR)
    m=subprocess.run(['ffmpeg','-i',S+name+'_mix.wav','-af','loudnorm=I=-16:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(m[m.rindex('{'):m.rindex('}')+1]);gain=-15.2-float(j['input_i'])
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',S+name+'_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={gain}dB,alimiter=limit=0.76:level=false:latency=true','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart',out],check=True)
    print(name,'done',N/FPS,'gain',round(gain,1))

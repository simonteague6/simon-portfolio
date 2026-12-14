import cairo as C, random, re
from math import *
from random import uniform as U, choice as pick
from PIL import Image
random.seed(403)
S=3
W,H=1100,810
img=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S)
c=C.Context(img)
c.scale(S,S)
c.set_line_cap(C.LINE_CAP_ROUND)
c.set_line_join(C.LINE_JOIN_ROUND)
ink='211b14'
black='151510'
sepia='543820'
bone='fff0c1'
def col(h):
    if type(h)==tuple: return (*col(h[0])[:3],h[1])
    return tuple(int(h[i:i+2],16)/255 for i in [0,2,4])+(1,)
def grad(g,colors):
    for i,h in enumerate(colors):
        f=i/(len(colors)-1)
        if type(h)==list:f,h=h
        g.add_color_stop_rgba(f,*col(h))
    return g
def L(x,y,a,b,*colors):return grad(C.LinearGradient(x,y,a,b),colors)
def R(x,y,r,*colors):return grad(C.RadialGradient(x,y,0,x,y,r),colors)
def src(h):
    if isinstance(h,C.Pattern):c.set_source(h)
    else:c.set_source_rgba(*col(h))
def draw(fill=None,s=None,w=1):
    if fill:
        src(fill)
        c.fill_preserve()
    if s and w:
        src(s)
        c.set_line_width(w)
        c.stroke_preserve()
    c.new_path()
def path(p):
    c.new_path()
    if type(p)==str:
        q=iter(re.findall(r'[MLCQZ]|-?[\d.]+',p))
        for b in q:
            if b=='Z': c.close_path();continue
            a=[float(next(q)) for _ in range({'M':2,'L':2,'Q':4,'C':6}[b])]
            if b=='M':c.move_to(*a)
            if b=='L':c.line_to(*a)
            if b=='C':c.curve_to(*a)
            if b=='Q':
                x,y=c.get_current_point()
                u,v,X,Y=a
                c.curve_to((x+2*u)/3,(y+2*v)/3,(X+2*u)/3,(Y+2*v)/3,X,Y)
    else:
        for pt in p:
            if len(pt)==6:c.curve_to(*pt)
            else:c.line_to(*pt)
def P(p,*a):
    path(p)
    if type(p)!=str:c.close_path()
    draw(*a)
def line(p,h=ink,w=1):path(p);draw(None,h,w)
def rect(x,y,w,h,r=0):
    r=min(r,w/2,h/2)
    c.new_path()
    if r==0:c.rectangle(x,y,w,h)
    else:
        for i,(u,v) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):
            c.arc(u,v,r,(i-1)*pi/2,i*pi/2)
        c.close_path()
def box(x,y,w,h,r,*a):
    rect(x,y,w,h,r)
    draw(*a)
def oval(x,y,w,h):
    c.new_path()
    c.save();c.translate(x,y);c.scale(w,h)
    c.arc(0,0,1,0,2*pi);c.restore()
def E(x,y,w,h,*a):
    oval(x,y,w,h)
    draw(*a)
def clip(p=None):
    c.save()
    if p is not None:path(p)
    c.clip()
def end():c.restore()
def place(x,y,ux=1,uy=0,vx=0,vy=1):
    c.save();c.transform(C.Matrix(ux,uy,vx,vy,x,y))
def wash(h):
    src(h);c.paint()
def mix(a,b,t):return a+(b-a)*t
def hatch(x,y,w,h,d,ang,weight=.9,tone=(ink,.74),bend=0,broken=.05):
    # individually warped copperplate strokes
    m=cos(radians(ang));n=sin(radians(ang))
    r=abs(w*m)+abs(h*n);b=abs(w*n)+abs(h*m)
    place(x+w/2,y+h/2,m,n,-n,m)
    for i in range(ceil(b/d)+2):
        if random.random()<broken:continue
        Y=i*d-b/2+U(-.15,.15)*d
        X=-r/2
        while X<r/2:
            X2=X+U(44,148)
            F=lambda a:Y+bend*(2*a/r)**2+U(-.29,.29)
            line([(X,F(X)),(mix(X,X2,.33),F(mix(X,X2,.33)),mix(X,X2,.66),F(mix(X,X2,.66)),X2,F(X2))],tone,weight*U(.48,1.4))
            X=X2+pick([0,0,0,0,0,U(1,6)])
    end()
def freckle(x,y,w,h,num,tone=(ink,.52),r=1):
    for i in range(num):
        u,v=U(x,x+w),U(y,y+h)
        k=U(.15,r)
        E(u,v,k*U(.6,1.55),k*.74,tone)
def shadow(x,y,w,h,rot=0):
    place(x,y,cos(rot),sin(rot),-sin(rot),cos(rot))
    c.scale(w,h)
    E(0,0,1,1,R(0,0,1,('0e0c09',.96),('100f0b',.7),('0e0d0a',0)))
    end()
def ground():
    shadow(521,591,544,138,-.04)
    shadow(530,678,459,88,-.19)
    shadow(872,546,224,100)
    shadow(870,737,219,66,.04)
    for x,y,w,h in [(457,548,410,92),(425,657,378,71),(871,541,198,66),(865,737,198,53),(350,742,211,50)]:
        for i in range(int(h*5)):
            a=U(0,6.28);f=U(.01,1)**.65
            xx=x+cos(a)*f*w; yy=y+sin(a)*f*h
            ll=U(10,100)*(1.16-.78*f)
            tint=pick(['100e0b','100e0b','14120e','a17847','cfac6f','18130f'])
            line([(xx-ll/2,yy),(xx+ll/2,yy+ll*U(-.03,.07))],(tint,U(.24,.8)*(1.18-f)),U(.45,1.9))
    for i in range(180):
        x=U(10,1072);y=U(530,784)
        if (x-550)**2/554**2+(y-644)**2/161**2<1:
            line([(x,y),(x+U(1,8),y-U(.2,3.2))],(pick(['bc945c',black]),U(.26,.64)),U(.5,1.4))
ground()

random.seed(73)
shadow(473,600,486,108,-.21)
shadow(536,702,382,36,-.223)
shadow(164,679,136,41,.95)
for x,y,w,h in [(808,617,142,40),(319,743,146,49),(491,699,293,67),(907,567,143,28)]:
    shadow(x,y,w,h,-.13)
    for i in range(195):
        a=U(0,6.28)
        u=x+w*cos(a)*U(.27,1)
        v=y+h*sin(a)*U(.27,1)
        line([(u,v),(u+U(5,49),v+U(-3,1))],(pick([black,black,'c8a065','9f7746']),U(.09,.41)),U(.46,1.56))

# Keep the original plant's random sequence independent of the desk objects.
random.seed(403)
random.getrandbits(32 * 242871)  # words consumed before the pot in the first plate
place(72,-6,.933,0,0,.89)
# wheel-thrown terra cotta
shadow(870,616,171,45,-.06)
place(854,410)
def glaze(w):
    return L(-w,0,w,0,'8c482d',[.082,'bb6940'],[.19,'e19b65'],[.28,'d68d57'],[.47,'b26239'],[.69,'833e24'],[.86,'562e20'],[.94,'673720'],'bd7749')
def clay(p,x,y,w,h,taper=0):
    P(p,glaze(w/2),black,3.4)
    clip(p)
    wash(L(0,y,0,y+h,('26130d',.7),('431e0d',0),('411c0d',.11),('1d120d',.56)))
    hatch(x,y,w,h,3.1,-56,.89,L(x,0,x+w,0,(ink,.76),(ink,.39),(ink,.57),(black,.88),(ink,.81)),2,.072)
    hatch(x,y,w,h,3.7,28,.9,L(x,0,x+w,0,(ink,.46),(ink,.07),(ink,.27),(black,.82),(ink,.66)),3,.11)
    for i in range(int(h*2.1)):
        Y=U(y,y+h)
        X=U(x,x+w-16)
        X2=X+U(5,127)
        f=lambda x:Y-(x/w)**2*82
        path([(X,f(X)),(mix(X,X2,.33),f(mix(X,X2,.33)),mix(X,X2,.66),f(mix(X,X2,.66)),X2,f(X2))])
        draw(None,(pick(['ffd593','e9aa68',ink,ink]),U(.08,.49)),U(.28,1.4))
    for i in range(18):
        u=-x-U(0,30)
        v=-x-U(0,14)
        line([(u,y),(u-taper,y+h)],(black,U(.24,.71)),U(.44,1.44))
        line([(-v,y),(-v+taper,y+h)],(pick([ink,'fad093']),U(.14,.65)),U(.38,1.38))
    freckle(x,y,w,h,int(h*7),('ffdfa4',.54),1.07)
    freckle(x,y,w,h,int(h*10),(black,.64),1.25)
    end()
clay('M-120 178 L-113 207 C-103 247 105 244 113 207 L120 178 Z',-121,178,242,64,7)
line('M-111 207 C-101 242 104 239 111 207',('f7b271',.69),1.97)
E(0,178,121,30,glaze(121),black,3.5)
E(0,178,120,29,None,L(-120,0,120,0,'f5ad74','ffdc9c','bb6d37','a46a38'),3.5)
E(0,178,111,23,'361b12',ink,2.6)
for i in range(4):
    E(0,178,113+i*2,25+i*.8,None,(ink,.47),1)
clay('M-117 31 L-94 173 C-88 205 89 207 94 173 L118 31 Z',-118,33,236,171,25)
line('M-94 169 C-88 201 89 203 94 169',('432012',.91),2.5)
line('M-94 165 C-88 197 89 199 94 165',('dc9752',.85),1.5)
line('M-110 77 C-102 107 104 113 110 77',(ink,.68),1.4)
line('M-110 80 C-102 110 104 116 110 80',('edad6b',.63),1.2)
P('M-117 38 L116 39 L110 76 C92 107 -96 102 -114 57 Z',L(0,50,0,99,('180d07',.94),('1c1109',.36)))
clay('M-130 0 L-126 44 C-120 85 112 87 126 44 L130 0 Z',-130,0,260,78,4)
for j,v,w in [(0,ink,2.2),(2,'ffbe81',2),(4,ink,1.8),(7,'f7ae64',1.9),(10,ink,1.3),(27,ink,1.6),(29,'ffce88',1.9)]:
    line([(-125,42-j),(-113,82-j,109,84-j,125,42-j)],L(-127,0,122,0,(v,.61),(v,.85),(v,.61),(v,.37)),w)
E(0,0,131,34,glaze(130),black,3.6)
E(0,-1,129,33,None,L(-120,0,120,0,'efa56f','ffdf9c','ad653d','c68147'),3.4)
E(0,-1,123,29,None,(ink,.79),1.4)
E(0,-1,118,26,L(-100,0,110,0,'4f2c17','38180e','582b14','ac6032'),ink,2.3)
oval(0,-1,117,26);clip()
hatch(-118,-27,236,54,3,-59,1.2,(black,.83))
E(0,14,115,29,'241811',black,3)
for i in range(458):
    x=U(-112,112);y=U(-11,29)+x*x*.0015;r=U(.45,5)
    E(x,y,r,r*U(.33,.91),pick(['322318','4e351a','775631','251610','b28c52','553721','71603c']),black,1.1)
    if random.random()<.55:line([(x-r*.68,y-r*.48),(x,y-r*.63)],('ffe6a1',.76),.93)
end()
end()
# Laurus. Local coordinates across the lamina, curved lateral veins.
olive=['383d1f','626837','8f9550','b4b962','d1ce79','e7dc92']
def leaf(x,y,X,Y,width,bow,light=1,fold=1,twist=.18,skew=0):
    bow*=.81
    twist*=.57
    width*=U(.9,1.27)
    light+=pick([-.5,0,.25,.5])
    a,b=X-x,Y-y
    n=hypot(a,b)
    place(x,y,a/n,b/n,-b/n,a/n)
    phase=U(0,6.28)
    spread=U(.75,1.17)
    skew=skew or U(-.28,.28)
    def pt(t,v):
        f=max(0,sin(pi*t))**spread
        cen=bow*4*t*(1-t)*(1+.27*cos(pi*t))+twist*width*sin(t*pi*2)*.53
        w=width*.5*f*(1+skew*(2*t-1))*(1+.04*cos(t*29+phase+v))
        return (n*t,cen+w*(v+twist*abs(v)*cos(t*4)))
    sides=(fold,-fold)
    rail=lambda s:[pt(i/64,s) for i in range(65)]
    P(rail(1)+rail(-1)[::-1],olive[0],black,2.94)
    for s in sides:
        bright=(s==fold)
        dex=max(0,round(light+int(bright)*1.7))
        ramp=['121b0d','283018','354422','526433','78894a','a4ad5a','c2c679','e2da81','f4e6a3']
        hi=ramp[dex+3]
        lo=ramp[dex]
        md=ramp[dex+2]
        ribbon=rail(s)+rail(0)[::-1]
        P(ribbon,L(0,0,n,0,lo,md,hi,md,hi))
        clip(ribbon)
        wash(L(0,bow,0,bow+s*width*.45,(ink,.36),(ink,0),('edea8e',.14)))
        count=round(n/3.06)
        gap=pick([4,5,6])
        for j in range(count):
            t=(j+U(-.22,.22))/count
            vein=j%gap==0
            v0=.025 if vein else U(-.1,.27)
            v1=U(.7,1.05) if not vein else .91
            step=(1-t)*(.17+sin(pi*t)*.20)*U(.9,1.16)
            def curve(base):
                return [pt(base+step*(u*.65+.35*u*u),u**.86*s) for i in range(13) if (u:=max(.006,mix(v0,v1,i/12)))>0]
            if vein:
                line(curve(t-.011),('eee391',.7 if bright else .46),1.28)
            elif not bright:
                line(curve(t-.009),('e4d782',.31),.94)
            line(curve(t),(black,.73 if vein else U(.4,.74)),U(.78,1.42) if vein else U(.31,.88))
        if not bright:
            for i in range(round(n/3.3)):
                t=i/(n/3.3)
                line([pt(t+(1-u)*.133,u*s) for u in [0,.23,.46,.63,U(.69,1.04)]],(black,U(.28,.61)),.78)
        freckle(0,-abs(bow)-width/2,n,abs(bow)*2+width,round(n*1.5),pick([('fff7b3',.54),(black,.53)]),.93)
        end()
        line(rail(s),ink,1.37)
        line(rail(s*.972),('ffeb9a',.69 if bright else .24),1.54)
        line(rail(s*.91),('302e14',.64),.61)
    line(rail(0),ink,1.97)
    line([pt(t/64,.053*fold) for t in range(58)],'d6cf85',1.41)
    line([pt(t/64,0) for t in range(26)],'dedc94',1.44)
    end()
def twig(p,w):
    for col,weight,v in [(black,w+2.3,0),('7f6939',w,0),('423921',.32*w,.23),('e2c580',.19*w,-.22)]:
        place(v*w,0);line(p,col,weight);end()
leaf(839,358,954,210,46,-10,0,-1)
leaf(855,310,904,171,44,20,0,-1)
leaf(806,298,739,150,49,37,0,-1)
leaf(918,264,1046,230,38,-5,0,-1)
twig('M841 418 C826 388 819 353 844 308 Q886 226 822 161',11)
twig('M837 320 Q799 301 777 252 Q748 189 695 191',6)
twig('M833 377 Q876 311 949 328 Q999 335 1013 361',6)
twig('M853 291 C894 274 929 263 951 211 L970 176',6)
twig('M825 165 Q789 123 832 86',5)
twig('M832 385 C800 322 717 356 692 317',5.3)
for p,w in [
('M840 417 Q828 374 844 333 Q855 303 883 295',4.25),
('M839 408 Q851 385 884 378',3.8),
('M830 402 Q812 369 771 376',3.5),
('M772 245 Q764 212 772 170',3),
('M802 292 Q761 260 720 259',3.2),
('M806 131 L777 103',3),
('M842 189 Q848 158 856 158',3),
('M948 212 L944 167',4),
('M905 267 L904 236',2.8),
('M851 282 L819 268',3.4),
('M837 311 L792 314',2.9),
('M893 330 L896 294',3.1),
('M939 327 L981 310',3.7),
('M815 360 L786 356',3.5),
('M925 325 Q951 334 955 358',3),
('M870 361 L917 358',3),
('M868 341 Q903 346 912 363',4),
('M851 240 L836 230',3.6)]:
    twig(p,w)
leaf(817,103,866,28,26,-12,2,-1,.33)
leaf(810,122,756,48,29,17,2,1,-.37)
leaf(807,123,919,82,35,-10,1,-1,.33)
leaf(788,112,696,101,28,15,2,1,-.25)
leaf(851,164,916,109,27,10,1,-1,.51)
leaf(837,182,777,116,29,-12,2,1,.18)
leaf(772,213,749,123,26,13,1,1,.52)
leaf(723,198,633,126,33,14,2,1,-.28)
leaf(714,193,604,214,42,22,2,1,.39)
leaf(756,219,643,251,35,16,1,1,.31)
leaf(743,261,632,281,36,18,2,1,-.33)
leaf(791,279,690,233,37,-7,1,1,.41)
leaf(809,294,768,187,42,17,2,1,.55)
leaf(945,204,928,103,31,6,2,-1,-.5)
leaf(957,199,1029,97,35,-10,2,-1,.56)
leaf(965,190,1064,162,37,-18,2,-1,.21)
leaf(938,234,1071,230,43,-23,1,-1,.37)
leaf(909,247,900,146,25,-11,2,-1,.3)
leaf(911,262,958,178,28,-13,2,-1,.51)
leaf(869,289,915,200,38,-1,1,-1,.29)
leaf(856,267,875,171,32,-8,1,-1,.23)
leaf(981,311,1075,309,35,-21,1,-1,-.34)
leaf(943,326,1030,255,36,9,2,-1,.42)
leaf(999,344,1082,398,31,-23,1,-1,.4)
leaf(1000,349,1060,455,42,-18,1,-1,-.38)
leaf(985,340,1085,350,35,-22,2,-1,.44)
leaf(927,327,945,431,50,-20,1,1,-.49)
leaf(909,325,1002,314,32,-12,2,-1,.4)
leaf(868,349,943,250,38,-4,2,-1,.37)
leaf(890,348,983,385,43,-18,2,-1,.23)
leaf(908,356,915,436,33,-13,1,1,.21)
leaf(703,328,618,302,27,12,2,1,.47)
leaf(719,336,610,380,41,19,1,1,.41)
leaf(747,342,657,421,46,25,1,1,-.31)
leaf(773,344,671,290,37,-7,2,1,.46)
leaf(806,353,748,450,48,26,1,1,.41)
leaf(821,362,756,290,34,4,1,1,.4)
leaf(834,318,800,231,45,-13,1,1,.32)
leaf(839,320,855,238,24,14,2,-1,-.37)
leaf(855,307,925,324,25,-18,2,-1,-.43)
leaf(813,371,738,390,32,15,2,1,-.3)
leaf(813,371,798,453,35,12,1,1,-.36)
leaf(855,385,934,352,29,-12,2,-1,.46)
leaf(855,385,904,455,41,-19,1,1,.43)
def fruit(x,y,rot,r=1):
    place(x,y,cos(rot)*r,sin(rot)*r,-sin(rot)*r,cos(rot)*r)
    E(0,0,10,14,R(-4,-8,21,'ebc571','ab902d','827128','4a4818','222411'),black,2)
    oval(0,0,10,14)
    clip()
    for i in range(-5,7):
        line([(0,-14),(i*2.8,-11,i*2.8,10,1,15)],(ink,.34 if i<0 else .7),U(.5,1.19))
    hatch(-10,-15,21,30,2.5,32,.73,L(-5,-10,9,6,(ink,.06),(black,.72)))
    freckle(-10,-15,20,30,37,('ffda79',.64),.79)
    end()
    line('M-8 -1 Q-7 -10 0 -13',('fffac6',.81),1.31)
    E(-4,-7,1.65,2.92,('fff1b5',.8))
    E(1,12,1.9,1.42,black)
    end()
twig('M733 200 Q709 192 690 217',2.54)
twig('M710 202 Q714 214 709 220',2.19)
fruit(685,222,.62,.91)
fruit(706,226,.31,.96)
twig('M849 166 Q842 139 826 136',2.35)
fruit(831,141,-.3,.78)
twig('M944 238 Q965 245 977 267',2.7)
twig('M960 249 L957 260',2.2)
fruit(953,267,.52,.95)
fruit(981,272,-.49,.88)
twig('M800 344 Q780 316 763 317',2.86)
twig('M776 320 Q792 318 791 306',2.1)
fruit(757,316,1.31,.87)
fruit(787,301,-.71,.92)
end()

# Pick up just the silhouettes of the foliage in the glass.
foliage=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S)
mirror=C.Context(foliage)
mirror.set_source_surface(img,0,0)
mirror.paint()

# Both planes share a vanishing point and the same 655-unit hinge line.
def lid(x,y,z=0):
    d=1+.000133*x-.00008*y
    return (29+(x+.12*y)/d,103+(.995*y-.137*x)/d+z)

def deck(x,y,z=0):
    d=1+.000133*x-.00008*431-.000215*y
    return (29+(x+.12*431+.222*y)/d,103+(.995*431-.137*x+.302*y)/d+z)

def panel(project,x,y,w,h,r,z=0):
    # Project the control points too, so even the corner radii recede.
    rect(x,y,w,h,r)
    p=[]
    for op,pts in c.copy_path():
        if op==C.PATH_CLOSE_PATH:break
        p.append(tuple(v for u,t in zip(pts[::2],pts[1::2]) for v in project(u,t,z)))
    return p

def local(project,x,y,z=0):
    a,b=project(x,y,z)
    u,v=project(x+1,y,z)
    s,t=project(x,y+1,z)
    place(a,b,u-a,v-b,s-a,t-b)

random.seed(117)
steel='b0a895'
silver='ede3c7'
glint='fff5d9'
graphite='252420'
umber='675645'

# The back shell shows along the left edge, just beyond the polished lip.
case=panel(lid,0,0,655,434,19)
place(-8,-2)
P(case,L(30,98,90,550,'f7e4b5','ad9980','625847','ad9472','4e402e'),black,4)
clip(case)
hatch(21,90,89,465,3,-42,1.18,(ink,.81))
end()
P(panel(lid,2,2,651,430,17),None,L(38,119,98,561,glint,steel,umber,'eac485'),1.7)
end()
P(case,L(25,109,577,386,silver,steel,umber,'76634b'),black,3.5)
clip(case)
hatch(19,13,697,545,3.4,-51,.95,(ink,.7))
end()
P(panel(lid,2,2,651,430,17),None,L(67,102,655,21,glint,'cab99c',glint,'bc956e'),3.7)
P(panel(lid,5,5,645,424,14),L(167,68,398,477,'343328','22241b','13150f','302e23'),black,2)
P(panel(lid,8,8,639,417,12),None,('bdae84',.38),1.35)
P(panel(lid,13,15,629,393,9),None,L(337,60,399,481,'080905','554d39','c5b18c'),1.7)
screen=panel(lid,14,16,627,390,8)
P(screen,L(214,48,461,462,'323928','27311b','1d2817','1b2112'),black,3)
clip(screen)
wash(R(205,239,389,('7b8538',.12),('1b2014',.07),('070902',.26)))
place(1456,149,-.94/S,-.032/S,-.1/S,.94/S)
src(L(740*S,0,1100*S,0,('b0ac5c',.15),('99a059',.088),('a6a257',0)))
c.mask_surface(foliage,0,0)
end()
# Broken, slanting window light on the matte glass.
for x,w,a in [(267,408,.148),(298,16,.06),(477,135,.064)]:
    pane=[lid(x-w,0),lid(x,0),lid(x-266,431),lid(x-w-266,431)]
    P(pane,L(135,71,256,357,('f3e0a0',a),('dcda9d',a*.34),('c2b573',0)))
    clip(pane)
    hatch(25,42,449,427,3.6,-65,1.05,('eed99d',a),2,.24)
    end()
hatch(32,57,428,422,3.35,-67,.97,L(95,-216,-61,-44,('f5e7b3',.32),('ecd89a',.07),('fff2b0',0)),1,.16)
for i in range(154):
    y=15+i*2.6
    line([lid(12,y),lid(643,y+U(-.6,.6))],(pick(['101405','0d1005','c9c587']),U(.04,.135)),U(.51,1.05))
hatch(37,18,658,531,3.5,-44,1.15,L(74,-125,100,248,(ink,0),('090c03',.21),('060901',.6)),3,.21)
hatch(38,23,653,506,4.4,38,.97,L(5,-113,252,-86,(ink,0),('090c03',.17),('060901',.47)),4,.16)
freckle(41,24,658,512,5200,('ece098',.18),.87)
P(screen,None,('0b1007',.62),5)
end()
# Camera and the two narrow seams around the display.
local(lid,327.5,10)
E(0,0,4.7,4.7,'100f0c','685f49',1)
E(0,0,3,3,R(-1,-1,3.5,'7e8e69','262e1f','0a0c08'),black,1)
E(-.8,-1,.9,.8,silver)
end()
line([lid(15,412),lid(640,412)],('cfbb8b',.46),1.25)
line([lid(15,414),lid(640,414)],black,1.6)
local(lid,65,69)
for p in [[(0,0),(35,27),(0,54)],[(54,56),(99,56)]]:
    line(p,'b1d45d',13)
    line(p,'daff79',10)
    line([(x,y-4) for x,y in p],('fcffb2',.9),1.8)
end()

# Undercut base: warm bounce from the desktop and ports on the near side.
rim=panel(deck,0,0,655,450,18)
for z,tone in [(25,black),(21,'4c3b29'),(19,umber)]:
    P(panel(deck,4,4,647,442,17,z),tone,black,3)
wall=[deck(0,17),deck(655,17),deck(655,431),
      (*deck(655,431,19),*deck(653,450,18),*deck(638,450,18)),
      deck(18,450,18),(*deck(6,450,18),*deck(0,444,18),*deck(0,432,18)),
      deck(0,17,16)]
P(wall,L(177,725,858,576,'66513e','bb9c70','79694e','978061','51412e'),black,2.7)
clip(wall)
P([deck(0,0),deck(0,450),deck(18,450,19),deck(0,450,24),deck(0,0,24)],'695238')
hatch(83,424,798,365,3.1,-54,.91,(ink,.58))
hatch(82,460,150,317,3.4,40,.86,(black,.45))
for j,t,w in [(4,ink,1.6),(7,'efd098',1.7),(12,ink,.82),(15,'efc489',1.37)]:
    P(panel(deck,0,0,655,450,18,j),None,(t,.72),w)
end()
for y,w in [(39,43),(101,32),(150,32)]:
    x1,y1=deck(0,y,5)
    x2,y2=deck(0,y+w,5)
    place(x1,y1,(x2-x1)/w,(y2-y1)/w,0,1)
    box(0,0,w,9,4,'171610','dec190',1.5)
    box(2,.6,w-4,6,3,'080805',black,1.2)
    line([(5,4),(w-6,4)],steel,1.5)
    end()

# Brushed aluminium. Two families of scratches, with denser cuts in shadow.
P(rim,L(211,530,766,639,'f3e5c4','c1b79f','e6dabe','a99d85','82735e'),ink,3.5)
clip(rim)
wash(L(403,482,455,686,('261906',.74),('514532',.12),('e8d5ab',.06),('ffe6b1',.21)))
hatch(74,416,821,346,3.6,-49,.84,L(-285,-103,159,204,(sepia,.32),(ink,.16),(ink,.64)),2,.17)
hatch(75,415,835,354,3.5,32,.82,L(78,-64,238,-127,(ink,.02),(ink,.44)),2,.19)
for i in range(440):
    x,y=U(0,655),U(7,451)
    line([deck(x,y),deck(x+U(7,136),y+U(-1,1))],(pick([glint,glint,sepia]),U(.07,.35)),U(.35,1.14))
freckle(75,417,814,345,2500,(ink,.49),.81)
P(panel(deck,2,3,651,444,16),None,L(192,744,851,602,glint,silver,glint,'d9bf93'),3.1)
P(panel(deck,5,8,645,435,15),None,(ink,.55),.93)
end()
# Finger recess and trackpad, each following the front chamfer.
P([deck(264,450),deck(271,439),deck(384,439),deck(391,450),deck(383,450,6),deck(272,450,6)],
  L(539,666,542,681,'453c2b','726852','ddbe8d'),ink,1.7)
line([deck(272,450,7),deck(383,450,7)],bone,1.7)
pad=panel(deck,207,278,241,153,10)
P(panel(deck,207,280,241,153,10,1),None,glint,2.2)
P(pad,L(358,657,604,604,'c3b89e','dacbb0','afa38b'),ink,2.5)
clip(pad)
P(panel(deck,210,281,235,147,8),None,silver,1.9)
hatch(339,553,294,166,4,-49,.71,(ink,.22),1,.15)
freckle(355,563,259,147,338,(ink,.34),.89)
end()

# Piano hinge, with separate knuckles and hairline highlights.
for a,b in [(28,628),(28,79),(577,628)]:
    small=b-a<60
    for z,t,w in [(0,black,13),(-1,umber if small else graphite,9),(-3,steel if small else '726853',2),(-4,glint if small else steel,1), (3,black,2)]:
        line([deck(a,9,z),deck(b,9,z)],t,w)
    for u in (a,a+4,b-4,b):
        line([deck(u,9,-4),deck(u,9,5)],ink,1.3)

# Key legends, cut on a three-column grid. No system fonts.
letters={
    'A':'6028 35','B':'02860 35','C':'2068','D':'067520','E':'2068 34',
    'F':'206 34','G':'206854','H':'06 28 35','I':'17','J':'2873',
    'K':'06 23 38','L':'068','M':'60428','N':'6082','O':'02860',
    'P':'60253','Q':'02860 48','R':'60253 48','S':'203586','T':'02 17',
    'U':'0682','V':'072','W':'06482','X':'08 26','Y':'042 47','Z':'0268',
    '1':'317','2':'025368','3':'0286 45','4':'035 28','5':'203586',
    '6':'206853','7':'027','8':'02860 35','9':'682035','0':'02860 26',
    '-':'35','=':'02 68','[':'1067',']':'1287',';':'14 76',"'":'14',
    ',':'47','/':'26','.':'78','←':'135 37','↑':'317 15','↓':'375 17',
    '→':'153 57','↵':'253 37 13','⇧':'315 17 68','\\':'08','`':'04',
    '▷':'0560','◁':'2382','+':'35 17','□':'02860','Ⅱ':'06 28'
}
def cap(x,y,w,h,label):
    local(deck,x,y,-3)
    box(-1,0,w+3,h+7,5,'17150e',('ffedc1',.84),1.75)
    box(0,2,w+1,h+3,5,'30291e',black,1.9)
    box(.4,.5,w,h,4,L(0,0,0,h,'736853','423d32','312e26'),black,1.65)
    line([(1,h-6),(1,1),(w-5,1)],'c4b494',1.53)
    line([(3,h-2),(w-4,h-2)],('b19f7b',.72),1.26)
    for i in range(4):
        u=U(1,w-8)
        line([(u,h-4),(u+U(3,8),h-U(8,12))],(ink,.52),1.28)
    if label in letters:
        for stroke in letters[label].split():
            line([(w/2+(int(n)%3-1)*4.4,h/2+(int(n)//3-1)*6.5) for n in stroke],silver,2.12)
    elif label=='◯':
        E(w/2,h/2,8,8,graphite,steel,1.5)
    elif label:
        line([(6,h/2),(16,h/2)],silver,1.88)
    if label in ('F','J'):
        line([(w/2-4,h-5),(w/2+4,h-5)],steel,1.7)
    end()

P(panel(deck,34,27,587,234,10),'8f826a',ink,2.4)
P(panel(deck,37,31,581,227,8),None,'edd7ac',1.4)
for x in (11,628):
    local(deck,x,53)
    for j in range(39):
        for i in range(4):
            E(4.6*i,5*j+i%2*2.5,1.22,1.62,graphite)
    end()
rows=[
    [1.5]+[1]*12+[1.5],
    [1]*13+[2],
    [1.5]+[1]*12+[1.5],
    [1.75]+[1]*11+[2.25],
    [2.25]+[1]*10+[1.75,1],
    [1,1,1,1.25,5.5,1.25,1,1,1,1]
]
labels=['•-+□•=/◁Ⅱ▷•-+◯','`1234567890-=←','→QWERTYUIOP[]\\','•ASDFGHJKL;\'↵','⇧ZXCVBNM,./⇧↑','•••• ••←↓→']
for j,row in enumerate(rows):
    assert sum(row)==15
    x=40
    y=35 if not j else 64+(j-1)*39
    for w,label in zip(row,labels[j],strict=True):
        cap(x,y,w*38.4-5.5,31 if j else 21,label)
        x+=w*38.4

# A soft leather commonplace book, with a sewn binding and linen elastic.
shadow(887,762,207,44)
shadow(812,744,178,35,.06)
place(797,650,.875,.091,-.456,.43)
cover='M10 0 L315 0 Q328 0 328 13 L328 189 Q328 204 313 204 L10 204 Q0 204 0 194 L0 12 Q0 0 10 0 Z'
for z in [44,39]:
    place(.52*z,z)
    P(cover,'703619',black,4.8)
    end()
pages='M6 8 L314 8 Q322 8 322 21 L341 56 L341 223 Q341 240 333 240 L17 240 Z'
P(pages,
  L(200,196,197,242,'755431','edcf8b','b4925b','f3d899'),ink,3)
clip(pages)
P('M307 2 L353 4 L349 250 L335 244 Z',L(322,186,351,177,'593c1f','a57c4c','805a36'))
for i in range(11):
    y=203+i*3.3
    x=319+i*1.72
    line([(17+i*1.6,y),(x-7,y),(x,y,x+4,y-3,x+4,y-12),(x+4,8)],(ink,U(.28,.77)),U(.63,1.46))
end()
P('M11 0 Q-3 0 -3 11 L-3 196 Q-3 247 43 247 L22 195 L24 0 Z','532916',black,3)
P('M97 221 L116 220 Q118 242 110 267 L103 256 L93 264 Q100 242 97 221','633320',black,2)
line([(101,223),(99,255)],'cc9154',1.75)
P(cover,L(52,15,197,240,'744329','a76235','864322','66331d','402417'),black,4.3)
clip(cover)
wash(R(97,60,209,('e8a669',.28),('b7703c',.09),(ink,.17)))
hatch(-4,0,348,207,3.8,-52,1.04,(ink,.46),3,.12)
hatch(-4,0,339,207,4,38,.97,(ink,.29),3,.18)
freckle(0,0,333,200,2350,(black,.62),1.49)
freckle(0,0,333,200,1080,('f1ba75',.64),1.1)
P(cover,None,'dc9252',5)
box(8,8,313,188,11,None,('522213',.81),2.4)
c.set_dash([4,5])
box(10,10,309,184,9,None,('e8b372',.77),1.6)
c.set_dash([])
for x,t,w in [(4,ink,2),(8,'e4a870',1.7),(21,ink,3.4),(25,'db9354',1.9),(28,sepia,1.4)]:
    line([(x,0),(x,209)],t,w)
end()
P('M272 0 L290 0 L290 202 L312 246 L294 246 L272 202 Z','292118',black,3.2)
for i in range(6):
    x=274+i*2.6
    line([(x,0),(x,201),(x+22,245)],pick([black,umber,'867054']),1)
for i in range(76):
    line([(273,2+i*2.6),(289,5+i*2.6)],(black,.73),1.2)
end()

# Brass barrel, knurled grip, pocket clip and a sliver of dark nib.
place(787,727,.858,-.147,.17,.9)
shadow(109,11,146,14)
line([(16,6),(214,7)],('1e1007',.72),12)
P([(-8,0),(18,-7),(19,7)],'dca450',black,2.5)
line([(-11,.4),(-5,0)],black,3)
brass=L(0,-9,0,9,'a36329','e2ac56','fff1a5','c58d3f','7a471c','422916','ba853c')
box(16,-8,191,16,4,brass,black,2.4)
box(147,-10,71,20,4,brass,black,2.5)
for i in range(13):
    x=21+2.6*i
    line([(x,-6),(x,6)],(ink,.73),1.17)
for x in [19,57,60,142,148,152,209,213]:
    line([(x,-7),(x,7)],ink,1.57)
    line([(x+1.7,-7),(x+1.7,3)],bone,1.1)
line([(64,-3),(139,-3)],glint,1.44)
for h,w in [(black,6),('e6bb65',2.8),(bone,1)]:
    line('M158 -7 Q158 -11 163 -11 L202 -13 Q208 -13 209 -7',h,w)
end()

img.flush()
a=Image.frombuffer("RGBA",(W*S,H*S),img.get_data(),"raw","BGRa",0,1)
with open('etch.raw','wb') as f:
    f.write(a.convert('RGBa').tobytes())

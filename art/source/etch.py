import cairo as C, random, math, os, re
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
    shadow(530,602,550,145,.03)
    shadow(463,673,457,117,.078)
    shadow(821,613,258,81,.02)
    for x,y,w,h in [(436,604,418,102),(360,696,355,70),(824,611,257,56),(741,732,195,36),(563,768,166,27)]:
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
shadow(449,584,357,75,.053)
shadow(555,577,206,60,-.20)
# Low plinth & feet
P('M154 520 L657 469 L657 525 L541 639 Q534 646 517 644 L167 581 Q154 579 154 570 Z',L(162,521,635,612,'6c5338','b08a5d','674e34','281f17','60432c'),black,4)
P('M520 643 L531 609 L658 497 L658 528 L542 640 Q536 645 520 643','261e16',black,2)
for j in range(4):
    line([(163,567+j*3),(519,632+j*3)],(black,.68),1.2)
line('M166 577 L517 640 Q530 644 540 636 L654 531','ad8959',1.7)
P([(453,631),(514,639),(512,648),(503,653),(455,644)],'100f0a',black,2)
# top: roof and handle
roof='M159 89 Q160 83 171 78 L309 18 Q316 14 334 15 L683 44 Q710 46 716 60 L575 146 Z'
P(roof,L(440,17,430,132,'bfa47b','e7d1a1','f9e9b8','ffefc8'),ink,4)
clip(roof)
hatch(149,10,590,130,4.3,-25,.75,(sepia,.39))
freckle(151,15,560,115,610,(sepia,.53),.8)
for i in range(6):
    line([(296+i*3,22+i*.9),(678,52+i*.9)],(bone,.79),1.05)
for i in range(11):
    x=244+i*7
    line([(x,56+i*.49),(x+47,36+i*.54)],'775735',2.4)
    line([(x,57.5+i*.49),(x+47,37.5+i*.54)],bone,1.4)
P('M324 70 Q320 69 328 64 L381 41 Q387 39 401 40 L537 52 Q548 53 540 59 L493 82 Q488 85 475 84 Z',L(400,47,399,83,'221b13','54402b','826a47'),ink,2.3)
P('M331 68 L381 45 Q386 43 392 44 L531 56 L484 76 Z','251f16')
P('M333 71 L360 58 Q367 54 375 55 L506 67 L485 81 Z',L(410,58,409,77,'30251b','a97c4b','64452c'),ink,1.5)
line('M326 72 L472 86 Q486 88 493 84 L543 60',bone,2.3)
line('M310 17 L683 47','fff6d1',2.4)
for i in range(10):
    x=543+i*7.7
    line([(x,80+i*.7),(x+45,59+i*.7)],ink,2.5)
    line([(x,82+i*.7),(x+45,61+i*.7)],bone,1.6)
end()
side='M526 142 L695 50 C710 44 719 56 719 77 L714 460 Q714 484 700 497 L549 623 L519 596 Z'
P(side,L(545,303,724,329,'735737','a18256','816441','9d7951','b19469'),black,4)
clip(side)
wash(L(647,68,629,570,('e4c390',.52),('88683d',.02),('321f14',.36),('372415',.78)))
hatch(518,48,210,574,3.1,-62,1,(ink,.8),-7)
hatch(521,56,209,575,4,31,.8,(ink,.52),4)
hatch(513,290,209,352,4.2,91,1,(ink,.44),-2)
freckle(520,30,230,560,2100,(black,.8))
for j in range(13):
    line([(714-j*1.25,60),(712-j*1.25,214),(708-j*1.25,443),(704-j*1.25,492)],(pick([ink,'f3ce8f']),.5),U(.56,1.35))
line('M717 68 L712 465 Q711 483 700 494 L552 615','bf945b',2.7)
line('M715 65 L711 465 Q710 476 702 487 L554 607',ink,1.6)
# rear ventilation
for i in range(17):
    u=611+i*5.55
    y=99-i*2.65
    l=65-i*.31
    line([(u+1.9,y+1),(u+.28,y+l)],'dcb581',1.7)
    line([(u,y),(u-1.74,y+l)],black,3.95)
    line([(u-.8,y+5),(u-2.35,y+l-4)],'44351f',1.05)
    line([(u-2,y+l),(u,y+l+.46)],'f9dc9a',1.2)
line('M604 177 L704 123', (ink,.74),1.24)
for i in range(19):
    u=594+i*5.72;y=503-i*4.52
    line([(u+1.6,y),(u+.4,y+53)],'b28b5d',1.85)
    line([(u,y),(u-1.2,y+52)],black,3.8)
    line([(u-1.5,y+53),(u+.15,y+51.56)],'ddb77a',1.4)
line('M580 568 L701 469',ink,1.4)
end()
# front shell return
P('M174 78 L203 64 L595 101 Q610 103 610 122 L594 568 C593 587 567 607 546 622 L548 175 L161 83 Z',L(521,123,603,132,'715439','ab8e65','9a7c4f','b19566'),ink,3)
P('M168 79 L204 63 L593 100 Q607 101 609 109 L555 142 Z',L(391,75,380,121,'ebd4a1','fff4c9'),ink,1.6)
line('M176 78 L201 66 L592 103 Q602 104 604 109',bone,2.1)
rs='M548 132 L599 105 Q609 108 608 128 L592 566 Q590 588 541 620 Z'
clip(rs)
wash(L(570,119,563,602,'caa675','96774c','785839','47341f'))
hatch(535,94,83,535,3.05,-51,1,(ink,.7),3)
hatch(537,116,74,506,4.1,31,.71,(ink,.62))
for k in range(10):
    line([(605-k*1.9,113+k),(588-k*1.95,582+k*2)],(pick(['ffe5ae',ink,ink]),.61),U(.7,1.2))
end()
line('M599 109 Q609 111 607 129 L591 562 Q591 582 569 600',black,2.1)
line('M597 108 Q606 110 604 130 L588 564 Q587 582 569 597','d6ad77',1.8)
# work with perspective in vertical strips of front
def front(x0,y0,tilt=.103):
    place(154+x0-y0*.034,85+x0*.101+y0*(.97+x0*.000135),1,tilt,-.034,.97+x0*.000135)
# far edge actually ~622; compensate for slight keystone in bezels
front(0,0,.135)
def face(a):
    return f'M{17+a} {a} L{393-a} {-13+a} Q{410-a} {-13+a} {410-a} {4+a} L{410-a} {484-a} Q{410-a} {502-a} {394-a} {502-a} L{17+a} {488-a} Q{a} {488-a} {a} {471-a} L{a} {18+a} Q{a} {a} {17+a} {a} Z'
P(face(0),L(20,120,390,380,'ffebbe','dec090','ac8e62','947247'),black,4.3)
clip(face(0))
for j in range(1,12):
    P(face(j),None,L(200,0,166,489,'fff9d8','e6c58f','957347','654526'),1.5)
P(face(12),L(50,45,326,466,'fcebbe','f6e7c0','ecd6a8','d4b887','c3a574'))
for i in range(13):
    line([(i+1,19),(i+.3,460)],L(0,0,0,474,'fffad2','f6dcad','bc9561'),1.3)
    line([(410-i,-1+i*.58),(409.8-i,486)],(pick(['e6c797','7c603e',ink]),.63),U(.67,1.3))
line('M6 455 L6 20 Q6 6 22 6 L388 -7 Q401 -7 403 4','fffae2',4.25)
line('M3 418 L3 22 Q3 4 19 4 L390 -9',bone,2)
line('M11 21 Q11 12 19 12 L389 -1',('b37f47',.49),1.2)
for i in range(5):
    line([(8+i,482-i*1.8),(396,495-i*1.8)],(ink,.72),U(.6,1.35))
line('M406 8 L406 485 Q406 498 395 498 L21 485',ink,1.25)
line('M408 26 L408 486 Q408 500 395 500 L21 487','e9c88b',1.4)
hatch(0,-16,414,518,4.4,-47,.6,L(14,122,322,495,(ink,.08),(ink,.13),(ink,.29),(ink,.57)),3,.21)
freckle(0,-14,414,518,2100,(sepia,.42),.86)
freckle(0,314,414,170,560,(bone,.74),.9)
for x,y,w,h in [(0,4,14,477),(391,-12,18,500),(0,470,404,24)]:
    freckle(x,y,w,h,350,(ink,.48),1.05)
clip('M410 212 Q391 342 362 388 C342 398 321 443 244 481 L122 501 L415 523 Z')
hatch(0,216,415,287,3.2,-47,1,(ink,.35),4,.17)
hatch(0,352,415,160,4,30,.73,(ink,.33),-4,.2)
end()
end()
end()
front(25,31,.12)
def crt(d,a=0):
    l=d;t=d;b=300-d;r=360-d
    k=25-.18*d
    v=7+a
    return [(l+k,t),(l+3,t+1,l+2,t+9,l,t+k),(l-v,82,l-v,218,l,b-k),(l+2,b-8,l+6,b-1,l+k,b),(100,b+v,260,b+v,r-k,b),(r-8,b-1,r-2,b-8,r,b-k),(r+v,218,r+v,82,r,t+k),(r-2,t+8,r-8,t,r-k,t),(260,t-v,100,t-v,l+k,t)]
P(crt(-4),L(0,0,59,297,'ad8a55','d8be8b','fff4cb'),(sepia,.66),1.25)
P(crt(-1),L(113,16,223,300,'795a3a','a17f53','e9cc97','fff1c4'),ink,2.7)
for i in range(20):
    P(crt(i),None,L(75,27,228,267,'392719','715939','ccb17f','ffefc6'),1.56)
clip(crt(1))
hatch(-8,-4,382,322,2.9,-60,.96,L(100,15,279,287,(black,.97),(ink,.44),(sepia,.26)),1)
hatch(0,-13,369,325,3.16,37,.87,L(180,0,180,289,(ink,.92),(ink,.25),(ink,.12)))
for i in [1,4,10,14,16]:
    P(crt(i),None,(ink,.71),.91)
freckle(0,0,367,300,1340,(ink,.74))
end()
P(crt(13,1),'352817',black,2.9)
P(crt(16,1),L(132,0,180,310,'17160e','3d2d1f','b0915f'),ink,1.7)
P(crt(19,2),'11140e',black,2.7)
P(crt(22,3),R(136,174,223,'333c26','252f1b','1e2417','101109'),black,2)
clip(crt(22,3))
wash(L(130,16,130,280,('0b0f05',.84),('101408',.14),('172210',.09),('030603',.6)))
E(74,76,118,121,R(83,78,110,('a8c450',.2),('a8c450',.07),('889d47',0)))
for i in range(90):
    y=22+i*2.94
    b=(y-150)/13.7
    line([(18,y),(106,y+b,260,y+b,344,y)],(pick(['151707','0e130a','b9bd80']),U(.096,.4)),U(.46,.95))
for i in range(6):
    P(crt(24+i*2,4),None,('080d03',.5),1.6)
freckle(18,8,331,286,2700,('d7cd84',.2),.87)
P('M8 11 L283 7 Q161 28 107 91 L33 212 L10 230 Z',L(30,23,117,96,('dfd7a3',.29),('dfd7a3',.053),('dfd7a3',0)))
P('M46 23 Q125 11 221 17 L127 29 Q67 36 44 65 Q31 83 31 115 Q20 91 24 51 Q29 28 46 23',L(32,23,127,89,('dad599',.42),('baba92',.11),('aea775',0)))
for i in range(19):
    line([(i+20,184-i*6),(22+i,86-i*2,21+i,42+i*.41,52+i*2,27+i*.54)],('c0ba8d',U(.12,.41)),U(.38,1.7))
P('M39 30 Q61 20 130 20 Q67 24 41 36 Q30 44 27 71 Q26 41 39 30',('fff5d2',.71))
line('M66 22 C105 18 150 16 192 17',('e5e1a9',.51),1.8)
line('M332 67 Q342 183 332 246 Q329 269 316 273 Q267 283 174 283',('a6a974',.52),1.76)
line('M339 167 Q339 238 330 258',('e0dd95',.56),1.54)
line('M324 256 Q321 272 295 275',('ebdf94',.41),2)
for i in range(11):
    line([(330-i*1.8,222+i*3),(329-i*2,274-i*.73,296-i*7,274-i*.47,227-i*4,280-i*.3)],('c5c383',U(.1,.33)),.95)
end()
place(56,57)
for t,w in [(('cdff56',.06),24),(('cdff56',.13),15),(('d8ff6c',.8),9),('dfff8a',6)]:
    line([(1,1),(20,16),(1,31)],t,w)
    line([(32,33),(58,33)],t,w)
for y in range(-3,39,3):line([(-6,y),(66,y)],('35441a',.27),.81)
end()
end()
# slot and access pin
front(200,378,.151)
box(-4,-3,188,33,11,L(70,-2,70,30,'a38455','e1c38d','fce9bf'),('6c502d',.63),1.2)
box(-1,-1,182,27,9,L(124,-1,124,26,'3d2c1d','957046','e6c389','fde8ae'),ink,2.2)
rect(0,0,180,25,9);clip()
hatch(0,0,181,27,3,-54,.9,(ink,.6))
end()
box(5,4,170,14,5,'100f0b',black,2.2)
line([(10,15),(169,15)],('735635',.75),1.5)
line([(17,19),(172,19)],bone,2.15)
line([(8,1),(169,1)],(black,.84),1.6)
for i in range(14):
    x=U(12,170)
    line([(x,13),(x+U(-1,5),13)],('efdb90',.43),.8)
E(175,43,4.2,4.2,bone,('5e4029',.8),1.3)
E(174,42,3.45,3.65,black)
end()
front(33,386,.15)
for i in range(9):
    u=i*6.9
    box(u,0,5.3,34,2.55,'fff0b5')
    box(u,-1.2,4,33.5,2,L(0,-1,0,35,'150f0a','322517','624d2d'),ink,1)
    line([(u+2,26),(u+2,30)],'a48052',1)
box(77,21,15,8,4,'ccaa70',sepia,1.4)
box(78,22,12.5,5.5,2.6,'4e571f',black,1)
line([(80,24),(86,24)],'ddf38a',2.15)
end()
def cord(p,w):
    for v,f,h in [(4,1.3,('0c0a06',.7)),(0,1,black),(-.3,.73,'6a5335'),(-1,.51,'d2b17c'),(-2,.21,'ffe5ae')]:
        place(0,v*w/10);line(p,h,w*f);end()
cord('M150 543 C116 553 56 540 56 569 C56 594 149 592 170 597',10)
for i in range(13):
    x=78+i*5.25
    y=585+sin((i/16)*2)*7
    cord([(x-4,y),(x+9,y-17,x+14,y+10,x+5,y+8),(x-4,y+6,x-1,y-5,x+5,y-6)],6.8)
shadow(944,625,142,34,.021)
cord('M906 542 C1046 545 1072 602 1014 650 C949 703 813 629 748 690',9)
# keyboard case
shadow(357,714,342,60,.188)
shadow(545,745,153,39,-.14)
P('M44 658 L148 563 L646 650 Q656 652 656 657 L656 684 Q656 689 649 695 L563 782 Q559 786 548 785 L50 683 Q42 681 42 674 Z',L(340,630,322,740,'5a4026','dcb984','ab885c','765435'),black,4)
P('M554 759 L655 656 L655 682 Q655 690 646 696 L562 782 L552 784 Z',L(555,739,647,709,'31251a','806644','463322'),black,2.3)
clip('M556 758 L654 659 L654 683 L558 784 Z')
hatch(538,648,130,150,3,94,1,(black,.8))
hatch(538,648,130,150,3,14,1,(black,.75))
end()
for j in [0,2,6,9,12]:
    line([(46,667+j),(549,768+j),(557,768+j),(653,669+j)],pick([ink,ink,'eac88e']),U(.81,1.6))
line([(47,679),(551,781),(556,781),(652,683)],black,1.7)
P('M46 653 L141 565 Q147 560 157 562 L651 650 Q659 652 651 661 L560 760 Q556 766 544 763 L49 664 Q38 662 46 653 Z',L(254,572,382,768,'f9e6b3','dec697','d5b481','bf9a6c'),ink,3)
line('M48 655 L143 566 Q149 563 157 565 L648 652','ffedbe',2.3)
line('M45 660 L544 760 Q551 762 557 759 L652 657','ffe7b4',3.4)
line('M48 657 L544 757 Q550 759 554 756 L650 654',('6f4723',.72),1.1)
P([(68,653),(146,572),(628,659),(549,751)],'241a11',sepia,2)
for i in range(22):
    x=72+i*22
    line([(x,655+i*4.33),(x+22,659+i*4.33)],(ink,U(.23,.6)),U(.7,1.6))
def key(x,y,w,g):
    place(x,y,1,.18+y*.00007)
    h=11
    P([(0,13),(w-1,13),(w+13,0),(w+11,-h),(12,-h),(1,0)],'805a38',black,1.9)
    P([(w-3,-3),(w+11,-h),(w+13,0),(w-1,13)],'392717',black,1.25)
    for j in range(4):
        line([(w+2+j*2.6,7-j*2.6),(w+1+j*2.6,-1-j*2.5)],('d6ab76',.73),.81)
    P([(0,13),(w-1,13),(w-3,-2),(2,-2)],L(2,7,w-3,7,'95714a','b89564','725439') if not g else L(2,7,w-3,7,'be9e67','dcc594','946d42'),black,1.25)
    for j in range(2,int(w),3):
        line([(j,11),(j+U(-.2,3.6),U(2,8))],(ink,U(.37,.72)),U(.52,1.36))
    line([(1,11),(w-1,11)],('311b0e',.83),1.15)
    line([(2,10),(3,0)],'fbe6b2',1.4)
    P(f'M3 1 Q1 1 3 -2 L12 -12 Q13 -13 {w-3} -13 L{w+8} -13 Q{w+13} -13 {w+10} -9 L{w-1} 1 Q{w-2} 2 {w-4} 2 Z',
    L(4,-12,4,1,'c7b083','ffefc1','f4e1b8') if g else L(4,-12,4,1,'a07448','d3b67f','ead09b'),ink,1.5)
    line([(4,0),(w-3,0),(w+8,-11)],'fff2c7',1.05)
    if w<48:
        for j in range(pick([1,2,2,3])):
            x1=10+j*2.2
            line([(x1,-5+U(-.4,1)),(x1+U(.5,4),-9)],(ink,.73),U(.73,1.36))
    else:
        line([(11,-5),(min(w-10,23),-5)],(ink,.61),1)
    end()
rows=[[1]*13+[2],[1.5]+[1]*12+[1.5],[1.8]+[1]*11+[2.2],[2.3]+[1]*10+[2.7],[1.4,1.2,1.4,6.9,1.5,1.2,1.4]]
for j,row in enumerate(rows):
    u=0
    for i,t in enumerate(row):
        dx=(31.25+j*.239)
        key(152-j*19.9+u*dx,574+j*16.3+u*(5.61+j*.162),t*dx-2.6,t==1 or t>4)
        u+=t
# one-button mouse
shadow(726,742,110,36,.01)
shadow(720,749,87,27,.04)
place(645,670,1,.131,-.05,1)
for i in range(6):
    line([(96-i*1.64,-2+i*1.85),(103-i*1.64,2+i*1.85)],pick([ink,ink,'daba84']),2.4)
m='M8 43 L58 2 Q68 -6 92 -3 L121 1 Q140 3 137 26 Q137 35 126 47 L93 78 Q84 86 61 84 L18 80 Q-3 76 2 54 Q3 47 8 43 Z'
P(m,L(1,60,135,15,'876841','d6bc8d','ab895c','4c3925','806442'),black,3.6)
clip(m)
hatch(-4,0,148,89,3,-66,1,(ink,.72))
hatch(0,3,140,81,4,21,.8,(ink,.72))
line('M0 62 Q4 75 26 75 L66 78 Q82 78 89 71 L127 35 Q139 24 137 14',black,3.3)
line('M0 61 Q4 74 26 74 L66 77 Q82 77 89 70 L127 34 Q139 23 137 13',('f0c486',.8),1.3)
end()
mt='M10 38 L54 0 Q63 -8 85 -6 L118 -2 Q140 0 130 18 L94 57 Q85 71 57 69 L18 65 Q-5 62 10 38 Z'
P(mt,R(34,23,89,'fff2c8','ebd4a3','b18b59'),ink,2.7)
clip(mt)
hatch(0,0,139,76,3,-48,.81,L(51,47,91,69,(sepia,.16),(ink,.72)))
freckle(4,3,129,69,170,(ink,.34),.8)
end()
line('M6 54 Q6 47 14 39 L53 4 Q63 -5 80 -4',bone,2.5)
P('M41 23 L64 3 Q66 1 72 1 L115 6 Q122 7 117 12 L97 31 Z','342b18',ink,2)
P('M42 20 L61 2 Q65 -1 71 0 L114 4 Q122 5 115 11 L96 27 Z',L(74,0,71,26,'b59465','e3c992','ad8858'),ink,1.4)
line('M44 20 L63 3 Q65 1 71 2 L115 6','f8deab',1.84)
line([(44,24),(95,30)],black,1.1)
end()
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
clip(side)
for x,y,r in [(686,250,104),(718,372,116),(697,205,103),(658,359,52)]:
    E(x,y,r,r,R(x,y,r,('120d05',.85),('130f07',.46),('150e07',0)))
end()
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
def save():
    img.flush()
    a=Image.frombuffer("RGBA",(W*S,H*S),img.get_data(),"raw","BGRa",0,1)
    a.save('/tmp/opencode/etch.png',compress_level=1)
    open('/tmp/opencode/etch.raw','wb').write(a.convert("RGBa").tobytes())
    b=Image.new("RGB",a.size,'#212121')
    b.paste(a,mask=a.getchannel('A'))
    b.resize((1100,810),Image.Resampling.LANCZOS).save('/tmp/opencode/proof.png')
    b.resize((570,420),Image.Resampling.LANCZOS).save('/tmp/opencode/small.png')
save()

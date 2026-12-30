"""Yandan görünen şövalye kılıcı kayaya indirir. python yandan.py KLASÖR"""
import math, os, random, sys, cairosvg
A,B,C,D_,G,KR,KK='#D5DDE8','#A9B5C6','#8492A8','#5F6C82','#E2B04A','#D8433B','#A92E2C'
N=44; VUR=20
# kare: üst kol, ön kol, kılıç açısı (0 sağ, 90 aşağı, 270 yukarı), gövde eğimi, kalça x,y
KARE=[(0,(62,338,296,2,0,112)),(6,(62,338,296,2,0,113)),(15,(292,226,196,-11,-14,116)),(17,(290,222,190,-12,-16,116)),(20,(405,386,394,20,34,136)),(22,(404,383,388,19,33,135)),(24,(405,386,393,20,34,136)),(30,(405,386,394,20,34,136)),(43,(422,338+0,296,2,0,112))]
def poz(i):
    for (a,p),(b,q) in zip(KARE,KARE[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); t=t**1.8 if a==17 else t*t*(3-2*t)
            return [x+(y-x)*t for x,y in zip(p,q)]
v=lambda a,r:(math.cos(math.radians(a))*r, math.sin(math.radians(a))*r)
top=lambda p,q:(p[0]+q[0],p[1]+q[1])
def don(p,o,a):
    x,y=p[0]-o[0],p[1]-o[1]; c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return (o[0]+x*c-y*s,o[1]+x*s+y*c)
def ik(p,q,a,b,yon):
    dx,dy=q[0]-p[0],q[1]-p[1]; m=min(math.hypot(dx,dy),a+b-.5); m=max(m,abs(a-b)+.5); t=math.degrees(math.atan2(dy,dx)); k=math.degrees(math.acos((a*a+m*m-b*b)/(2*a*m)))
    return top(p,v(t+yon*k,a))
aci=lambda p,q:math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))
def uz(p,q,w1,w2,r1,r2):  # iki nokta arasında zırh parçası
    L=math.hypot(q[0]-p[0],q[1]-p[1])
    return (f'<g transform="translate({p[0]:.1f} {p[1]:.1f}) rotate({aci(p,q):.1f})"><path d="M0 {-w1}L{L:.1f} {-w2}V{w2}L0 {w1}Z" fill="{r1}"/><path d="M0 {w1*.15:.1f}L{L:.1f} {w2*.15:.1f}V{w2}L0 {w1}Z" fill="{r2}"/></g>')
def eklem(p,r,c): return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}"/><circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r*.36:.1f}" fill="{G}"/>'
def bacak(kalca,ayak,koyu):
    r=(B,C,C) if koyu else (A,B,C); r=(C,D_,D_) if koyu else r
    d=ik(kalca,ayak,142,142,-1)
    return (uz(kalca,d,38,29,r[0],r[1])+uz(d,ayak,27,20,r[0],r[1])+eklem(d,29,r[2])
      +f'<g transform="translate({ayak[0]:.1f} {ayak[1]:.1f})"><path d="M-26 -34H22L30 -14Q72 -8 82 14H-28Z" fill="{r[2]}"/><path d="M-26 2H76" stroke="{D_ if not koyu else "#4A566B"}" stroke-width="5"/></g>')
KILIC=f'<path d="M34 -14H290L332 0L290 14H34Z" fill="#F1F5FA"/><path d="M34 0H332L290 14H34Z" fill="#BFCAD8"/><path d="M46 0H282" stroke="{C}" stroke-width="4"/><path d="M20 -56Q34 0 20 56H38Q52 0 38 -56Z" fill="{G}"/><rect x="-52" y="-8" width="78" height="16" fill="#5A3526"/><circle cx="-58" r="13" fill="{G}"/>'
ELD=f'<rect x="-19" y="-23" width="38" height="46" rx="12" fill="{C}"/><path d="M-8 -20V20M4 -20V20" stroke="{D_}" stroke-width="4"/>'
MIGFER=(f'<path d="M-14 -88C-40 -150 -120 -150 -166 -96C-140 -104 -128 -98 -126 -88C-152 -80 -168 -52 -164 -22C-150 -44 -134 -48 -122 -42C-132 -22 -128 0 -114 18C-108 -20 -84 -52 -40 -66Z" fill="{KR}"/><path d="M-30 -84C-70 -116 -110 -110 -126 -88M-44 -68C-84 -78 -112 -62 -122 -42" fill="none" stroke="{KK}" stroke-width="6" stroke-linecap="round"/>'
 f'<path d="M-52 58L-66 96Q0 116 62 92L48 56Z" fill="{D_}"/>'
 f'<path d="M-72 -8C-72 -64 -36 -94 8 -94C48 -94 70 -62 72 -24L74 58Q0 84 -62 62Z" fill="{A}"/><path d="M-72 -8C-72 -56 -46 -84 -14 -92C-34 -40 -30 30 -8 72Q-40 70 -62 62Z" fill="{B}"/>'
 f'<path d="M4 -34L78 -30L108 14L70 62Q36 70 8 60Z" fill="{C}"/><path d="M4 -34L78 -30L108 14L4 8Z" fill="{B}"/>'
 f'<path d="M22 -22L82 -19L92 -4L22 -7Z" fill="#111527"/><path d="M52 -17L78 -16L83 -9L52 -10Z" fill="#5CE1E6"/>'
 +''.join(f'<rect x="{x}" y="20" width="8" height="{h}" rx="4" fill="#111527"/>' for x,h in((34,30),(50,30),(66,24)))
 +f'<circle cx="6" cy="-4" r="11" fill="{G}"/><path d="M8 -94C-34 -94 -66 -66 -72 -20" fill="none" stroke="{G}" stroke-width="8"/>')
def govde():
    return (f'<path d="M-52 -4Q-74 60 -58 96Q0 116 60 92Q70 50 48 -4Z" fill="{B}"/><path d="M-62 30Q0 48 60 28M-64 62Q0 82 64 60" fill="none" stroke="{D_}" stroke-width="5"/><path d="M6 0H46Q66 70 50 128L22 116Z" fill="{KR}"/>'
     f'<path d="M-46 -238Q-70 -150 -56 -84Q-54 -40 -48 4H46Q52 -40 70 -92Q86 -168 44 -236Z" fill="{A}"/><path d="M-46 -238Q-70 -150 -56 -84Q-54 -40 -48 4H-14Q-22 -120 -4 -238Z" fill="{B}"/><path d="M-54 -70Q10 -40 68 -84Q54 -40 46 4H-48Q-52 -30 -54 -70Z" fill="{C}" opacity=".55"/>'
     f'<path d="M-52 -14H50V10H-52Z" fill="{KK}"/><rect x="26" y="-20" width="28" height="34" rx="5" fill="{G}"/>')
def pelerin(i,om,kal,hiz):
    s=lambda f,g:g*math.sin(2*math.pi*i/N+f)
    x,y=om; u=-150-hiz*.5+s(0,10); a=356-abs(hiz)*.35
    p=lambda k:(x-30+(u-x+30)*k, y-20+(a-y+20)*k)
    e1=(u-70+s(.8,8),a-14); e2=(u+10,a+s(1.6,7)); e3=(u+96,a+6)
    c=(x-120-hiz*.4+s(.4,9),y+150)
    return (f'<path d="M{x-6:.0f} {y-34:.0f}C{x-70:.0f} {y+20:.0f} {c[0]:.0f} {c[1]:.0f} {e1[0]:.0f} {e1[1]:.0f}Q{e1[0]+44:.0f} {e1[1]-16:.0f} {e2[0]:.0f} {e2[1]:.0f}Q{e2[0]+44:.0f} {e2[1]-20:.0f} {e3[0]:.0f} {e3[1]:.0f}C{kal[0]-20:.0f} {kal[1]+80:.0f} {kal[0]:.0f} {kal[1]-60:.0f} {x+22:.0f} {y-20:.0f}Z" fill="{KK}"/>'
            f'<path d="M{x-14:.0f} {y-30:.0f}C{x-64:.0f} {y+40:.0f} {c[0]+34:.0f} {c[1]+10:.0f} {e1[0]+44:.0f} {e1[1]-10:.0f}Q{e2[0]-10:.0f} {e2[1]-8:.0f} {e2[0]:.0f} {e2[1]:.0f}C{c[0]+110:.0f} {c[1]+60:.0f} {x-30:.0f} {y+80:.0f} {x+4:.0f} {y-24:.0f}Z" fill="{KR}"/>')
def hesap(i):
    u,f,s,eg,kx,ky=poz(i); kal=(kx,ky); om=don((kx+4,ky-206),kal,eg); e=top(om,v(u,98)); h=top(e,v(f,92)); return kal,om,e,h,s,eg
_,_,_,H,S,_=hesap(VUR); CARP=top(H,v(S,262))
KX,KY=CARP
kaya=(f'<path d="M{KX-92:.0f} 386L{KX-104:.0f} 300L{KX-70:.0f} {KY+46:.0f}L{KX-22:.0f} {KY-2:.0f}L{KX+44:.0f} {KY-20:.0f}L{KX+112:.0f} {KY+24:.0f}L{KX+140:.0f} 290L{KX+158:.0f} 386Z" fill="#59617F"/>'
 f'<path d="M{KX-22:.0f} {KY-2:.0f}L{KX+44:.0f} {KY-20:.0f}L{KX+112:.0f} {KY+24:.0f}L{KX+30:.0f} {KY+52:.0f}Z" fill="#8790B0"/><path d="M{KX-104:.0f} 300L{KX-70:.0f} {KY+46:.0f}L{KX-22:.0f} {KY-2:.0f}L{KX+30:.0f} {KY+52:.0f}L{KX+6:.0f} 386H{KX-92:.0f}Z" fill="#6D7698"/>')
catlak=f'M{KX:.0f} {KY+4:.0f}l14 34l-16 26l22 36l-10 40M{KX+12:.0f} {KY+62:.0f}l34 22l8 36M{KX-2:.0f} {KY+66:.0f}l-30 24l-8 40'
random.seed(7); KIV=[(random.uniform(195,345),random.uniform(26,78),random.uniform(5,11),random.choice(['#FFD36B','#FFF3C4','#FF9A4A','#8FF2F0'])) for _ in range(34)]
def kare(i):
    kal,om,e,h,s,eg=hesap(i); t=i-VUR
    hiz=0
    if 12<=i<=28: hiz=40*math.sin((i-12)/16*math.pi)
    iz=''
    if 17<i<=23:
        b=min(i,VUR); a=max(17,b-2.2) if i<=VUR else 17.6+(i-VUR)*.7
        if a<b:
            ds,ic=[],[]
            for k in range(25):
                _,_,_,hh,ss,_=hesap(a+(b-a)*k/24); ds.append(top(hh,v(ss,330))); ic.append(top(hh,v(ss,330-190*k/24)))
            iz='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in ds+ic[::-1])+f'Z" fill="#8FF2F0" opacity="{.5 if i<=VUR else .5-t*.13:.2f}"/>'
    g=top(h,v(s,-30)); oms=(om[0]+20,om[1]+4); de=ik(oms,g,98,92,1)
    kilic=f'<g transform="translate({h[0]:.1f} {h[1]:.1f}) rotate({s:.1f})">'
    uzak=uz(oms,de,21,19,C,D_)+uz(de,g,20,16,C,D_)+eklem(de,22,D_)
    yakin=(uz(om,e,24,21,B,C)+uz(e,h,23,18,A,B)+eklem(e,25,C)+f'<g transform="translate({om[0]:.1f} {om[1]:.1f}) rotate({(poz(i)[0]-90 if poz(i)[0]<200 else poz(i)[0]-450)*.35:.1f})"><path d="M-54 40C-70 -20 -44 -62 0 -62C44 -62 66 -20 54 40Q0 58 -54 40Z" fill="{A}"/><path d="M-58 14Q0 32 58 14M-54 -14Q0 4 54 -14" fill="none" stroke="{C}" stroke-width="6"/><path d="M-54 40Q0 58 54 40" fill="none" stroke="{G}" stroke-width="7"/></g>')
    bas=don((kal[0]+16,kal[1]-306),kal,eg)
    sov=(pelerin(i,om,kal,hiz)+bacak((kal[0]-14,kal[1]+2),(-122,366),True)+uzak+bacak((kal[0]+12,kal[1]+2),(108,370),False)
      +f'<g transform="translate({kal[0]:.1f} {kal[1]:.1f}) rotate({eg:.1f})">{govde()}</g><g transform="translate({bas[0]:.1f} {bas[1]:.1f}) rotate({eg*.55:.1f}) scale(.86)">{MIGFER}</g>')
    on=iz+kilic+KILIC+'</g>'+f'<g transform="translate({g[0]:.1f} {g[1]:.1f}) rotate({s:.1f}) scale(.9)">{ELD}</g>'+yakin+kilic+ELD+'</g>'
    et=''; sx=sy=0
    if 0<=t<=13:
        et+=f'<path d="{catlak}" fill="none" stroke="#FFB347" stroke-width="7" stroke-linejoin="round" opacity="{1-t/14:.2f}"/>'
        for a,hz,r,c in KIV:
            z=t+.6; x,y=KX+v(a,hz)[0]*z*.72,KY+v(a,hz)[1]*z*.72+2.1*z*z; o=max(0,1-(t/13)**2)
            x0,y0=KX+v(a,hz)[0]*(z-1.1)*.72,KY+v(a,hz)[1]*(z-1.1)*.72+2.1*(z-1.1)**2
            if y<384 and o: et+=f'<path d="M{x0:.1f} {y0:.1f}L{x:.1f} {y:.1f}" stroke="{c}" stroke-width="{r:.1f}" stroke-linecap="round" opacity="{o:.2f}"/>'
        if t<=2:
            R=(120,86,46)[int(t)]; pts=[top(CARP,v(k*22.5,R if k%2==0 else R*.32)) for k in range(16)]
            et+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z" fill="#FFF6D6"/>'
        sx,sy=((0,0),(7,-6),(-6,5),(4,-3),(-2,2))[int(t)] if t<=4 else (0,0)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-430 -690 1130 1110"><g transform="translate({sx} {sy})"><ellipse cx="120" cy="388" rx="500" ry="22" fill="#080A18" opacity=".6"/>{kaya}'
            f'<path d="{catlak}" fill="none" stroke="#3E4562" stroke-width="5" stroke-linejoin="round"/>{sov}{on}{et}</g></svg>')
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    for i in range(N): cairosvg.svg2png(bytestring=kare(i).encode(),write_to=f'{sys.argv[1]}/s{i}.png',output_width=760,output_height=747)

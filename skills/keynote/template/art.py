"""Small looping drawings for bento tiles (SMIL inside inline <svg>, slow, decorative). Each returns svg markup sized w x h."""
import math
W="#FFFFFF"
def svg(x,y,w,h,body): return f'<svg data-alt="decorative" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:{x}px;top:{y}px">{body}</svg>'
def rot(cx,cy,d,rev=False): a,b=(360,0) if rev else (0,360); return f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" to="{b} {cx} {cy}" dur="{d}s" repeatCount="indefinite"/>'
def mov(vals,d,b=0): return f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{d}s" begin="{b:.2f}s" repeatCount="indefinite" calcMode="linear"/>'
def ani(a,vals,d,b=0): return f'<animate attributeName="{a}" values="{vals}" dur="{d}s" begin="{b:.2f}s" repeatCount="indefinite"/>'
def wave(w,h,cols,rows,r=7,op=.55,amp=16):
    dx=w/cols; dy=(h-2*amp)/rows; s=[]
    for c in range(cols):
        pts="".join(f'<circle cx="{dx*(c+.5):.1f}" cy="{amp+dy*(k+.5):.1f}" r="{r}"/>' for k in range(rows))
        v=";".join(f"0 {amp*math.sin(2*math.pi*t/12):.1f}" for t in range(13))
        s.append(f'<g>{pts}{mov(v,4,-4*c/cols*2)}</g>')
    return f'<g fill="{W}" opacity="{op}">{"".join(s)}</g>'
def bars(w,h,n,op=.6):
    bw=w/n; s=[]
    for k in range(n):
        top=h*(.75-.6*k/(n-1)); s.append(f'<rect x="{k*bw+4:.1f}" y="{top:.1f}" width="{bw-10:.1f}" height="{h}" rx="8">{mov(f"0 0;0 {-18-k*2};0 0",3,-k*.35)}</rect>')
    return f'<g fill="{W}" opacity="{op}">{"".join(s)}</g>'
def ripple(cx,cy,R,n=3,d=4.5,sw=4): return "".join(f'<circle cx="{cx}" cy="{cy}" r="{R*(k+1)/n:.0f}" fill="none" stroke="{W}" stroke-width="{sw}" opacity=".35">{ani("r",f"{R*.15:.0f};{R}",d,-d*k/n)}{ani("opacity","0;.7;0",d,-d*k/n)}</circle>' for k in range(n))
def radar(s,d=6): c=s/2; r=c-3; return f'<g fill="none" stroke="{W}" stroke-width="3" opacity=".45"><circle cx="{c}" cy="{c}" r="{r}"/><circle cx="{c}" cy="{c}" r="{r*.6:.1f}"/></g><path d="M{c} {c} L{c} {c-r} A{r} {r} 0 0 1 {c+r*.87:.1f} {c-r*.5:.1f} Z" fill="{W}" opacity=".6">{rot(c,c,d)}</path>'
def clock(s): c=s/2; return f'<circle cx="{c}" cy="{c}" r="{c-5}" fill="none" stroke="{W}" stroke-width="6" opacity=".7"/><line x1="{c}" y1="{c}" x2="{c}" y2="{c*.35:.0f}" stroke="{W}" stroke-width="7" stroke-linecap="round">{rot(c,c,5)}</line><line x1="{c}" y1="{c}" x2="{c*1.4:.0f}" y2="{c}" stroke="{W}" stroke-width="7" stroke-linecap="round" opacity=".7">{rot(c,c,40)}</line>'
def orbit(w,h,d=12):
    cx,cy=w/2,h/2; R=min(w,h)/2-16
    dots="".join(f'<circle cx="{cx+R*math.cos(a):.1f}" cy="{cy+R*math.sin(a):.1f}" r="{14-k*1.5}"/>' for k,a in enumerate(2*math.pi*j/5 for j in range(5)))
    return f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{W}" stroke-width="2" opacity=".35"/><circle cx="{cx}" cy="{cy}" r="{R*.38:.0f}" fill="{W}" opacity=".85"/><g fill="{W}" opacity=".8">{dots}{rot(cx,cy,d)}</g>'
def gear(cx,cy,r,d,rev=False,op=.5):
    n=12; q=2*math.pi*r/n
    return f'<g opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{W}" stroke-width="22" stroke-dasharray="{q*.5:.2f} {q*.5:.2f}"/><circle cx="{cx}" cy="{cy}" r="{r-16}" fill="none" stroke="{W}" stroke-width="14"/><circle cx="{cx}" cy="{cy}" r="9" fill="{W}"/><line x1="{cx-r+20}" y1="{cy}" x2="{cx+r-20}" y2="{cy}" stroke="{W}" stroke-width="6"/>{rot(cx,cy,d,rev)}</g>'
def draw(path,L,d=6,sw=10,op=.85): return f'<path d="{path}" fill="none" stroke="{W}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{L}" opacity="{op}">{ani("stroke-dashoffset",f"{L};0;0;{-L}",d)}</path>'
def blocks(w,h,c,r,d=4):
    bw,bh=w/c,h/r
    return "".join(f'<rect x="{(k%c)*bw+3:.1f}" y="{(k//c)*bh+3:.1f}" width="{bw-6:.1f}" height="{bh-6:.1f}" rx="6" fill="{W}" opacity=".8">{ani("opacity",".25;.95;.25",d,-d*k/(c*r))}</rect>' for k in range(c*r))
def rowsv(w,h,n,d=6):
    s=""; rh=h/n
    for k in range(n):
        L=w*(.95-.17*((k*2)%3)); s+=f'<circle cx="14" cy="{rh*(k+.5):.0f}" r="10" fill="{W}" opacity=".85"/><rect x="40" y="{rh*(k+.5)-9:.0f}" width="{L-40:.0f}" height="18" rx="9" fill="{W}" opacity=".5">{ani("width",f"0;{L-40:.0f};{L-40:.0f};0",d,-d*k/n/2)}</rect>'
    return s
def cards(w,h): return "".join(f'<g>{mov(f"0 0;{-26 if k%2 else 26} 0;0 0",5,-k)}<rect x="{40+k*4}" y="{k*h/3+4:.0f}" width="{w-90}" height="{h/3-12:.0f}" rx="14" fill="{W}" opacity="{.75-.18*k:.2f}"/><circle cx="{72+k*4}" cy="{k*h/3+h/6-2:.0f}" r="{h/12:.0f}" fill="#4B2FB0"/></g>' for k in range(3))
def browser(w,h): return f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="12" fill="none" stroke="{W}" stroke-width="5" opacity=".7"/><line x1="4" y1="24" x2="{w-4}" y2="24" stroke="{W}" stroke-width="4" opacity=".7"/><rect x="16" y="38" width="{w-32}" height="10" rx="5" fill="{W}" opacity=".8">{ani("width",f"8;{w-32};{w-32};8",5)}</rect><rect x="16" y="58" width="{(w-32)*.7:.0f}" height="10" rx="5" fill="{W}" opacity=".5">{ani("width",f"8;{(w-32)*.7:.0f};{(w-32)*.7:.0f};8",5,-.8)}</rect>'
def chat(w,h): return f'<g>{mov("0 0;0 -7;0 0",3)}<rect x="0" y="8" width="{w*.72:.0f}" height="{h*.36:.0f}" rx="14" fill="{W}" opacity=".85"/></g><g>{mov("0 0;0 -7;0 0",3,-1.5)}<rect x="{w*.28:.0f}" y="{h*.54:.0f}" width="{w*.72:.0f}" height="{h*.36:.0f}" rx="14" fill="{W}" opacity=".5"/></g>'
def member(w,h): return f'<rect x="3" y="8" width="{w-6}" height="{h-16}" rx="14" fill="none" stroke="{W}" stroke-width="5" opacity=".8"/><circle cx="26" cy="{h/2}" r="11" fill="{W}" opacity=".85"/><rect x="46" y="{h/2-6}" width="{w-64}" height="12" rx="6" fill="{W}" opacity=".6">{ani("width",f"6;{w-64};{w-64};6",4.5)}</rect>'
def cap(w,h): return f'<g fill="{W}">{mov("0 0;0 -8;0 0",3.6)}<path d="M{w/2} 10 L{w-4} {h*.4:.0f} L{w/2} {h*.68:.0f} L4 {h*.4:.0f} Z" opacity=".9"/><path d="M{w*.24:.0f} {h*.58:.0f} V{h*.8:.0f} Q{w/2} {h:.0f} {w*.76:.0f} {h*.8:.0f} V{h*.58:.0f} L{w/2} {h*.78:.0f} Z" opacity=".55"/></g>'
def arcs(s):
    c=s/2; o=""
    for r,d,rev in((c-14,14,False),(c-46,9,True)):
        L=2*math.pi*r; o+=f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{W}" stroke-width="20" stroke-linecap="round" stroke-dasharray="{L*.72:.0f} {L*.28:.0f}" opacity=".85">{rot(c,c,d,rev)}</circle>'
    return o
def shield(s): k=s/24; return ripple(s/2,s/2,s/2-4,2,4)+f'<g transform="translate({s*.2:.0f} {s*.2:.0f}) scale({k*.6:.2f})"><path d="M12 2.500l8 3v6c0 5-3.400 8.600-8 10-4.600-1.400-8-5-8-10v-6z" fill="{W}" opacity=".9"/></g>'
def ghosts(w,h,c,r):
    dx,dy=w/c,h/r
    return "".join(f'<circle cx="{dx*(k%c+.5):.1f}" cy="{dy*(k//c+.5):.1f}" r="9" fill="none" stroke="{W}" stroke-width="3" opacity=".25">{ani("opacity",".08;.75;.08",5,-((k*7)%11)*.45)}</circle>' for k in range(c*r))

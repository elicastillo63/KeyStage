import cairocffi as cairo, math, sys, io
from PIL import Image
OUT = sys.argv[1]
BG_TOP=(0.11,0.15,0.20); BG_BOT=(0.05,0.07,0.10)
BLUE=(0.18,0.36,0.62); CYAN=(0.36,0.78,0.86)

def rrect(c,x,y,w,h,r):
    c.new_sub_path()
    c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()

def bg(c,w,h,radius=None):
    g=cairo.LinearGradient(0,0,0,h); g.add_color_stop_rgb(0,*BG_TOP); g.add_color_stop_rgb(1,*BG_BOT)
    if radius: rrect(c,0,0,w,h,radius)
    else: c.rectangle(0,0,w,h)
    c.set_source(g); c.fill()

def mark(c,cx,cy,s,glow=True):
    """KeyStage mark centred at cx,cy; s = width. Spotlight + stage + keys."""
    w=s; h=s*0.92; x0=cx-w/2; y0=cy-h/2
    if glow:
        rg=cairo.RadialGradient(cx,cy+h*0.1,0,cx,cy+h*0.1,w*0.75)
        rg.add_color_stop_rgba(0,*CYAN,0.22); rg.add_color_stop_rgba(1,*CYAN,0)
        c.set_source(rg); c.arc(cx,cy+h*0.1,w*0.75,0,2*math.pi); c.fill()
    # spotlight beam from the top
    top=y0; stage_y=y0+h*0.62
    beam=cairo.LinearGradient(0,top,0,stage_y)
    beam.add_color_stop_rgba(0,*CYAN,0.75); beam.add_color_stop_rgba(1,*CYAN,0.05)
    c.move_to(cx-w*0.07,top+h*0.04); c.line_to(cx+w*0.07,top+h*0.04)
    c.line_to(cx+w*0.46,stage_y); c.line_to(cx-w*0.46,stage_y); c.close_path()
    c.set_source(beam); c.fill()
    # lamp
    lg=cairo.LinearGradient(cx-w*0.1,0,cx+w*0.1,0); lg.add_color_stop_rgb(0,*BLUE); lg.add_color_stop_rgb(1,*CYAN)
    rrect(c,cx-w*0.11,top-h*0.02,w*0.22,h*0.09,h*0.035); c.set_source(lg); c.fill()
    # keys: 4 white keys sitting on the stage
    kx0=x0+w*0.06; kw=(w*0.88)/4; ky=stage_y-h*0.02; kh=h*0.40; gap=w*0.018
    for i in range(4):
        x=kx0+i*kw
        kg=cairo.LinearGradient(0,ky,0,ky+kh); kg.add_color_stop_rgb(0,0.96,0.97,0.99); kg.add_color_stop_rgb(1,0.74,0.79,0.86)
        rrect(c,x+gap/2,ky,kw-gap,kh,w*0.035); c.set_source(kg); c.fill()
    # 3 black keys
    for i in (1,2,3):
        bw=kw*0.52; x=kx0+i*kw-bw/2
        bgk=cairo.LinearGradient(0,ky,0,ky+kh*0.6); bgk.add_color_stop_rgb(0,*BLUE); bgk.add_color_stop_rgb(1,0.07,0.12,0.22)
        rrect(c,x,ky-h*0.005,bw,kh*0.58,w*0.022); c.set_source(bgk); c.fill()
    # stage edge glow line under the keys
    sl=cairo.LinearGradient(x0,0,x0+w,0)
    sl.add_color_stop_rgba(0,*CYAN,0); sl.add_color_stop_rgba(0.5,*CYAN,1); sl.add_color_stop_rgba(1,*CYAN,0)
    c.rectangle(x0-w*0.04,ky+kh+h*0.03,w*1.08,max(1.5,h*0.018)); c.set_source(sl); c.fill()

def text(c,cx,y,size,parts):
    """parts: list of (string, weight, rgb). Centred at cx, baseline y."""
    tot=0; ext=[]
    for s,wt,col in parts:
        c.select_font_face("Montserrat",cairo.FONT_SLANT_NORMAL,wt); c.set_font_size(size)
        e=c.text_extents(s); ext.append(e); tot+=e[4]
    x=cx-tot/2
    for (s,wt,col),e in zip(parts,ext):
        c.select_font_face("Montserrat",cairo.FONT_SLANT_NORMAL,wt); c.set_font_size(size)
        c.move_to(x,y)
        if isinstance(col,tuple) and len(col)==2:
            g=cairo.LinearGradient(x,0,x+e[4],0); g.add_color_stop_rgb(0,*col[0]); g.add_color_stop_rgb(1,*col[1]); c.set_source(g)
        else: c.set_source_rgb(*col)
        c.show_text(s); x+=e[4]

def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def topil(s):
    b=io.BytesIO(); s.write_to_png(b); b.seek(0); return Image.open(b).convert("RGBA")

LIGHT=(0.85,0.89,0.94)
WORD=[("Key",cairo.FONT_WEIGHT_NORMAL,LIGHT),("Stage",cairo.FONT_WEIGHT_BOLD,((0.45,0.70,0.98),CYAN))]

# splash 739x472, transparent rounded corners
s,c=surf(739,472); bg(c,739,472,22)
c.set_source_rgba(1,1,1,0.07); rrect(c,1,1,737,470,21); c.set_line_width(1.5); c.stroke()
mark(c,369.5,150,190); text(c,369.5,348,76,WORD)
c.select_font_face("Montserrat",0,0); c.set_font_size(19); t="LIVE  KEYBOARD  RIG"; e=c.text_extents(t)
c.set_source_rgba(*LIGHT,0.55); c.move_to(369.5-e[4]/2,398); c.show_text(t)
topil(s).save(f"{OUT}/splash.png")

# logo picture (source for make-icon.ps1) 765x542
s,c=surf(765,542); bg(c,765,542); mark(c,382.5,271,470); topil(s).convert("RGB").save(f"{OUT}/gigchain-icon.png")

# app icon 256 + ico
def tile(n):
    s,c=surf(n,n); m=n*0.04; bg_r=n*0.2
    c.translate(m,m); bg(c,n-2*m,n-2*m,bg_r); c.translate(-m,-m)
    if n>=48:
        c.set_source_rgba(1,1,1,0.08); rrect(c,m+0.5,m+0.5,n-2*m-1,n-2*m-1,bg_r); c.set_line_width(max(1,n/128)); c.stroke()
    mark(c,n/2,n/2+n*0.02,n*0.74,glow=n>=48); return topil(s)
big=tile(256); big.save(f"{OUT}/app-icon.png")
sizes=[16,24,32,48,64,128,256]
imgs=[tile(n) for n in sizes]
imgs[-1].save(f"{OUT}/app.ico",format="ICO",sizes=[(n,n) for n in sizes],append_images=imgs[:-1])

# installer art
def side(w,h,path):
    s,c=surf(w,h); bg(c,w,h); k=w/164
    mark(c,w/2,h*0.36,w*0.62); text(c,w/2,h*0.62,28*k,WORD)
    topil(s).convert("RGB").save(path)
side(164,314,f"{OUT}/wizard-side.bmp"); side(328,628,f"{OUT}/wizard-side@2x.bmp")
def small(n,path):
    s,c=surf(n,n); bg(c,n,n); mark(c,n/2,n/2+n*0.02,n*0.8,glow=False); topil(s).convert("RGB").save(path)
small(55,f"{OUT}/wizard-small.bmp"); small(110,f"{OUT}/wizard-small@2x.bmp")
print("done")

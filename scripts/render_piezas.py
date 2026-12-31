"""Imagenes originales de piezas de lamina para MG (Blender/Cycles).
blender -b -P scripts/render_piezas.py -- <escena> <salida.png> <ancho> <alto> <samples>
Con salida .glb exporta el modelo 3D para la web (mismos argumentos)."""
import bpy, sys, math, random
from mathutils import Vector
name,out,W,H,S=sys.argv[sys.argv.index('--')+1:]
W,H,S=int(W),int(H),int(S); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
R=math.radians

# ---------- materiales ----------
def mat(n,color,metal=1.0,rough=.35,aniso=0,brush=0,scale=(1,60,60),bump=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Metallic'].default_value=metal
    b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if brush:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale
        nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; nz.inputs['Detail'].default_value=6
        mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=max(.05,rough-brush); mr.inputs['To Max'].default_value=rough+brush
        l=nt.links; l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],nz.inputs[0]); l.new(nz.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],b.inputs['Roughness'])
        if bump:
            bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.002
            l.new(nz.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    return m
INOX=mat('inox',(.62,.64,.66),rough=.27,brush=.10,scale=(.6,45,45),bump=.10)
CR=mat('cr',(.42,.44,.47),rough=.36,brush=.10,scale=(3,3,3),bump=.05)
HR=mat('hr',(.115,.125,.14),metal=.85,rough=.42,brush=.14,scale=(2,2,2),bump=.08)
ALU=mat('alu',(.75,.77,.79),rough=.30,brush=.08,scale=(.8,40,40),bump=.06)
BLUE=mat('azul',(.003,.045,.115),metal=0,rough=.32,coat=.5)
SKY=mat('celeste',(.012,.2,.42),metal=0,rough=.35,coat=.4)
DARK=mat('oscuro',(.02,.024,.03),metal=.4,rough=.45)
STEEL=mat('herram',(.33,.34,.36),rough=.22,brush=.06,scale=(1,30,30))
BOLT=mat('tornillo',(.55,.55,.52),rough=.25)
RED=mat('rojo',(.55,.012,.01),metal=0,rough=.15,coat=1)
YEL=mat('amarillo',(.75,.36,.01),metal=0,rough=.35,coat=.3)
POL=mat('pulido',(.78,.79,.80),rough=.09,brush=.03,scale=(.5,20,20))
AMB=mat('ambar',(.9,.22,.005),metal=0,rough=.12,coat=1)
LUZ=mat('luz',(.75,.8,.85),metal=.6,rough=.06,coat=1)
RUB=mat('caucho',(.012,.012,.013),metal=0,rough=.75)

# ---------- geometria ----------
def obj(n,v,f,m,bev=0,thick=0,off=0,smooth=False):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],f); me.update(); o=bpy.data.objects.new(n,me); col.objects.link(o)
    o.data.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if thick:
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=thick; s.offset=off; s.use_even_offset=True
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=R(25); b.harden_normals=False
    return o
def box(c,s,m,bev=.004,rot=(0,0,0)):
    x,y,z=[a/2 for a in s]; v=[(i,j,k) for i in(-x,x) for j in(-y,y) for k in(-z,z)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=obj('box',v,f,m,bev); o.location=c; o.rotation_euler=[R(a) for a in rot]; return o
def fillet(pts,r,n=7):
    out=[Vector(pts[0])]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        a,b,c=map(Vector,(a,b,c)); u=(a-b).normalized(); w=(c-b).normalized(); ang=u.angle(w)
        d=min(r/math.tan(ang/2),(a-b).length*.45,(c-b).length*.45); p,q=b+u*d,b+w*d
        for i in range(n+1):
            t=i/n; out.append((1-t)**2*p+2*t*(1-t)*b+t*t*q)
    out.append(Vector(pts[-1])); return out
def prof(pts,L,m,t=.012,r=.03,loc=(0,0,0),rot=(0,0,0),plano=False):
    """perfil doblado (y,z) extruido en X: asi nace una pieza en la plegadora"""
    P=fillet([(p[0],p[1]) for p in pts],r,18 if plano else 7); v=[];f=[]
    for x in(-L/2,L/2): v+=[(x,p.x,p.y) for p in P]
    n=len(P); f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]
    o=obj('perfil',v,f,m,0,t,0,not plano); o.location=loc; o.rotation_euler=[R(a) for a in rot]
    if plano: return o
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=R(50); b=o.modifiers.new('b','BEVEL'); b.width=t*.12; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=R(60)
    return o
def cyl(c,r,d,m,rot=(0,0,0),n=64,bev=.003,r2=None):
    r2=r if r2 is None else r2; v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),-d/2) for i in range(n)]+[(r2*math.cos(2*math.pi*i/n),r2*math.sin(2*math.pi*i/n),d/2) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    o=obj('cyl',v,f,m,bev); o.location=c; o.rotation_euler=[R(a) for a in rot]
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=R(35); return o
def rings(sections,m,t=.01,smooth=True,close=False):
    """superficie entre secciones cerradas"""
    n=len(sections[0]); v=[p for s in sections for p in s]
    f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(sections)-1) for i in range(n)]
    o=obj('sup',v,f,m,0,t,0,smooth); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=R(30); b=o.modifiers.new('b','BEVEL'); b.width=t*.15; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=R(60)
    return o
def bolt(c,rot=(0,0,0),r=.022):
    cyl(c,r*1.5,.006,STEEL,rot); cyl(c,r,.045,BOLT,rot,n=6)
def cut(o,cs):
    for c in cs:
        b=o.modifiers.new('c','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; b.solver='EXACT'; c.hide_render=True
def circ(c,r,ax,n=72):
    u,w=ax; return [Vector(c)+r*(math.cos(2*math.pi*i/n)*Vector(u)+math.sin(2*math.pi*i/n)*Vector(w)) for i in range(n)]
def group(objs,loc=(0,0,0),rot=(0,0,0)):
    e=bpy.data.objects.new('g',None); col.objects.link(e)
    for o in objs:o.parent=e
    e.location=loc; e.rotation_euler=[R(a) for a in rot]; return e
def new(fn):
    a=set(col.objects); fn(); return [o for o in col.objects if o not in a and o.parent is None]

# ---------- set de estudio ----------
def light(loc,tgt,size,power,color=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA'); d.energy=power; d.size=size; d.color=color
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('a',d); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(loc,tgt,lens=60,f=0):
    d=bpy.data.cameras.new('c'); d.lens=lens; o=bpy.data.objects.new('c',d); col.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    if f: d.dof.use_dof=True; d.dof.focus_distance=(Vector(tgt)-Vector(loc)).length; d.dof.aperture_fstop=f
def studio(k=1,floor=(.012,.03,.052)):
    fm=mat('piso',floor,metal=0,rough=.38,brush=.08,scale=(1,1,1))
    pts=[(-9*k,0),(4.5*k,0),(4.5*k,9*k)]; P=fillet(pts,2.5*k,20); L=90*k
    v=[(x,p.x,p.y) for x in(-L/2,L/2) for p in P]; n=len(P); obj('fondo',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],fm,smooth=True)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.085,.13,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
    light((-3.2*k,-2.6*k,3.6*k),(0,0,.5*k),2.6*k,330*k*k,(1,.965,.92),1.2*k)
    light((3.6*k,-.6*k,2.4*k),(0,0,.5*k),.7*k,190*k*k,(.72,.87,1),3*k)
    light((0,1.2*k,4*k),(0,0,.3*k),3.5*k,210*k*k,(.9,.96,1),.8*k)
    light((-1.5*k,-4.5*k,1.2*k),(0,0,.5*k),3*k,45*k*k)
    light((0,3.2*k,1.1*k),(0,4.5*k,1.6*k),4*k,45*k*k,(.25,.6,1),.6*k)

# ---------- escenas ----------
def defensas():
    """defensa frontal para camion en inoxidable pulido: puntas plegadas, exploradoras y luces ambar"""
    studio(1.05)
    H=.52; z0=.2; Yf=-.2
    # seccion: pestana superior, frente con quiebre inferior, pestana de retorno
    S=fillet([(.02,z0+H),(Yf,z0+H),(Yf,z0+.17),(Yf+.09,z0),(.0,z0)],.028,14)
    # planta: frente recto con puntas dobladas hacia atras
    def pl(y):
        d=y-Yf; return [(-1.5+d*.35,.36+d*.55),(-1.17+d*.35,y),(1.17-d*.35,y),(1.5-d*.35,.36+d*.55)]
    secs=[]
    for p in S:
        a,b,c,d=pl(p.x); q=fillet([a,b,c,d],.1,14); secs.append([(k.x,k.y,p.y) for k in q])
    n=len(secs[0]); v=[k for t in secs for k in t]
    f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(secs)-1) for j in range(n-1)]
    o=obj('def',v,f,POL,0,.012,0)
    C=[cyl((x,Yf,z0+.345),.088,.3,DARK,(90,0,0),n=64,bev=0) for x in(-.86,.86)]
    C+=[box((0,Yf,z0+.335),(.5,.3,.2),DARK,0)]
    cut(o,C)
    for x in(-.86,.86):
        cyl((x,Yf+.02,z0+.345),.082,.05,LUZ,(90,0,0)); cyl((x,Yf-.008,z0+.345),.1,.014,POL,(90,0,0)); cyl((x,Yf-.012,z0+.345),.078,.02,LUZ,(90,0,0))
    # alojamiento de placa
    box((0,Yf+.03,z0+.335),(.52,.012,.22),DARK,.003)
    for sx in(-1,1): box((sx*.255,Yf-.002,z0+.335),(.014,.03,.22),POL,.003)
    for sz in(-1,1): box((0,Yf-.002,z0+.335+sz*.105),(.52,.03,.014),POL,.003)
    # luces ambar sobre el quiebre inferior
    for x in(-.96,-.72,-.48,-.24,0,.24,.48,.72,.96):
        w=(math.degrees(math.atan2(.09,.17)),0,0)
        box((x,Yf+.036,z0+.09),(.13,.026,.05),AMB,.01,w); box((x,Yf+.043,z0+.088),(.15,.02,.068),POL,.004,w)
    for x in(-.62,.62):
        for z in(z0+.22,z0+.45): bolt((x,Yf-.008,z),(90,0,0),.014)
    for x in(-.75,.75): box((x,.12,z0-.07),(.12,.3,.1),RUB,.008); box((x,.1,z0+.2),(.09,.3,.4),HR,.006)
    light((-1.2,-3.4,.5),(0,0,.5),2.6,40,(1,.97,.93),.35); light((1.8,-2.6,1.6),(0,0,.4),1.6,45,(.8,.9,1),.3)
    cam((-1.75,-3.95,1.3),(-.06,.0,.40),46)
def bigotes():
    studio(.95)
    for i in range(6):
        prof([(-.24,.0),(-.05,.0),(-.05,.17),(.17,.17)],2.1,INOX,.009,.014,(-.05+i*.01,.5-i*.013,.012+i*.026),(0,0,-4))
    for i in range(5):
        prof([(-.2,-.0),(0,.2),(.2,0)],1.45,CR,.009,.03,(.28+i*.012,-.32,.012+i*.026),(0,0,-10))
    prof([(-.18,0),(-.18,.05),(0,.05),(0,.22),(.15,.22),(.15,.18)],1.25,INOX,.009,.014,(-.5,-.88,.012),(0,0,-10))
    cam((-2.3,-3.3,1.75),(-.03,-.1,.1),53)
def alfajor(L,A,m,loc,z=0):
    v=[];f=[]
    s=.075
    for i in range(int(L/s)):
        for j in range(int(A/s)):
            cx=-L/2+(i+.5)*s; cy=-A/2+(j+.5)*s; a=R(45 if (i+j)%2 else -45); l,w,h=.031,.0085,.0055
            c,q=math.cos(a),math.sin(a); k=len(v)
            for (x,y,zz) in((-l,0,0),(0,-w,0),(l,0,0),(0,w,0),(-l*.55,0,h),(l*.55,0,h)): v.append((cx+c*x-q*y,cy+q*x+c*y,zz))
            f+=[(k,k+1,k+4),(k+1,k+5,k+4),(k+1,k+2,k+5),(k+2,k+3,k+5),(k+3,k+4,k+5),(k+3,k,k+4)]
    o=obj('alfajor',v,f,m); o.location=(loc[0],loc[1],loc[2]+z); return o
def pisos():
    studio(1.05)
    def panel():
        prof([(-.6,-.14),(-.6,0),(.6,0),(.6,-.14)],2.3,CR,.014,.022); alfajor(2.24,1.1,CR,(0,0,.0068))
        for x in(-.85,-.28,.28,.85):
            o=prof([(-.12,0),(-.065,0),(-.065,-.1),(.065,-.1),(.065,0),(.12,0)],1.14,HR,.01,.012,(x,0,-.013),(0,0,90))
    g=group(new(panel),(0,.1,.78),(52,0,0))
    def p2(): prof([(-.6,-.1),(-.6,0),(.6,0),(.6,-.1)],2.3,CR,.014,.022); alfajor(2.24,1.1,CR,(0,0,.0068))
    group(new(p2),(.25,-.75,.115),(0,0,-6))
    for i in range(2): prof([(-.12,0),(-.065,0),(-.065,.1),(.065,.1),(.065,0),(.12,0)],1.6,HR,.01,.012,(-.05,-1.55,.008),(0,0,-6)) if i==0 else None
    cam((-2.75,-4.3,2.4),(.05,-.42,.46),50)
def tolvas():
    studio(1.35)
    def rect(a,b,z,r=.03):
        out=[]
        for cx,cy,s in((a-r,b-r,0),(-a+r,b-r,90),(-a+r,-b+r,180),(a-r,-b+r,270)):
            for i in range(7): t=R(s+i*15); out.append((cx+r*math.cos(t),cy+r*math.sin(t),z))
        return out
    z0=.75
    rings([rect(.80,.66,z0+1.45),rect(.80,.66,z0+1.0),rect(.17,.17,z0+.2,.025),rect(.17,.17,z0+.02,.025)],INOX,.014)
    for z,a,b in((z0+1.45,.85,.71),(z0+1.0,.815,.675)):
        for s in(-1,1): box((0,s*b,z),(2*a+.05,.05,.05),INOX); box((s*a,0,z),(.05,2*b,.05),INOX)
    box((0,0,z0),(.5,.5,.016),INOX); box((0,0,z0-.03),(.5,.5,.016),STEEL)
    for x in(-.2,.2):
        for y in(-.2,.2): bolt((x,y,z0+.01),r=.016)
    # refuerzos en caras inclinadas
    for s in(-1,1):
        o=box((s*.50,0,z0+.61),(.012,.05,1.0),INOX,.003,(0,s*38.2,0)); o=box((0,s*.43,z0+.61),(.05,.012,.93),INOX,.003,(-s*31.5,0,0))
    # estructura
    for x in(-.88,.88):
        for y in(-.74,.74): box((x,y,(z0+1.02)/2),(.075,.075,z0+1.02),BLUE); box((x,y,.008),(.18,.18,.016),BLUE)
    for y in(-.74,.74): box((0,y,.38),(1.7,.055,.055),BLUE); box((0,y,z0+.97),(1.7,.07,.07),BLUE)
    for x in(-.88,.88): box((x,0,.38),(.055,1.42,.055),BLUE); box((x,0,z0+.97),(.07,1.42,.07),BLUE)
    cam((-3.5,-5.0,2.5),(0,0,1.06),53)
def marco(c,a,b,rot=(0,0,0),w=.05,t=.016):
    """brida rectangular a x b (medida interior) con tornillos, plano local XY"""
    def f():
        for k in(-1,1): box((0,k*(b/2+w/2),0),(a+2*w,w,t),INOX,.002); box((k*(a/2+w/2),0,0),(w,b,t),INOX,.002)
        for k in(-1,1):
            for q in(-1,0,1): bolt((q*(a/2+w/2),k*(b/2+w/2),0),(0,0,0),.011)
            for q in(-.5,.5): bolt((k*(a/2+w/2),q*b/2,0),(0,0,0),.011)
    return group(new(f),c,rot)
def ducto_codo():
    """tramo y codo de 90 grados en ducto cuadrado con bridas"""
    a=.27; zc=.36; x0=-.1; Rr=.52; ns=4
    def sq(c,n): return [Vector(c)+Vector((0,1,0))*y*a+Vector(n)*z*a for y,z in((-1,-1),(1,-1),(1,1),(-1,1))]
    rings([sq((-1.35,0,zc),(0,0,1)),sq((x0,0,zc),(0,0,1))],INOX,.01,False)
    P=[]
    for i in range(ns+1):
        t=R(90*i/ns); P.append(sq((x0+Rr*math.sin(t),0,zc+Rr*(1-math.cos(t))),(-math.sin(t),0,math.cos(t))))
    rings(P,INOX,.01,False)
    xt=x0+Rr; zt=zc+Rr
    rings([sq((xt,0,zt),(-1,0,0)),sq((xt,0,zt+.42),(-1,0,0))],INOX,.01,False)
    marco((-1.35,0,zc),2*a,2*a,(0,90,0)); marco((x0-.009,0,zc),2*a,2*a,(0,90,0)); marco((x0-.55,0,zc),2*a,2*a,(0,90,0)); marco((xt,0,zt+.42),2*a,2*a)
def ductos():
    studio(1.2)
    group(new(ducto_codo),(-.05,.35,0))
    # transicion de cuadrado a rectangular menor
    def tr():
        q=lambda a,b,z:[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)]
        rings([q(.31,.31,.03),q(.17,.13,.42),q(.17,.13,.56)],INOX,.01,False); marco((0,0,.02),.62,.62); marco((0,0,.56),.34,.26,w=.04)
    group(new(tr),(-.42,-.98,0),(0,0,-14))
    def recto():
        q=lambda x:[(x,-.2,-.15),(x,.2,-.15),(x,.2,.15),(x,-.2,.15)]
        rings([q(-.5),q(.5)],INOX,.01,False); marco((-.5,0,0),.3,.4,(0,90,0),.04); marco((.5,0,0),.3,.4,(0,90,0),.04)
    group(new(recto),(.86,-.72,.21),(0,0,24))
    cam((-2.9,-4.6,2.25),(-.12,-.16,.62),55)
def cono_pieza():
    """cono concentrico con cuello, boca y bridas"""
    ax=((1,0,0),(0,1,0)); C=lambda z,r:circ((0,0,z),r,ax,96)
    rings([C(.02,.17),C(.2,.17),C(1.0,.62),C(1.16,.62)],INOX,.01)
    for z,r in((.02,.17),(1.16,.62)):
        rings([C(z,r+.004),C(z,r+.07)],INOX,.016)
        n=8 if r<.3 else 20
        for i in range(n): bolt(((r+.04)*math.cos(2*math.pi*i/n),(r+.04)*math.sin(2*math.pi*i/n),z),(0,0,0),.011)
    # costura longitudinal
    a=R(-62); u=Vector((math.cos(a),math.sin(a),0)); w=Vector((-u.y,u.x,0))*.016
    n=Vector((u.x*.8,u.y*.8,-.45)).normalized()*.007
    p,q=u*.17+Vector((0,0,.2))+n,u*.62+Vector((0,0,1.0))+n
    obj('costura',[p-w,p+w,q+w,q-w],[(0,1,2,3)],STEEL,0,.004,0)
def conos():
    studio(1.15)
    group(new(cono_pieza),(-.35,.35,.0))
    ax=((1,0,0),(0,1,0))
    def boca_abajo():
        C=lambda x,z,r:circ((x,0,z),r,ax,96)
        rings([C(0,.01,.42),C(0,.07,.42),C(.0,.62,.12),C(.0,.74,.12)],INOX,.01)
    group(new(boca_abajo),(.86,-.15,0))
    # cono truncado excentrico
    def exc():
        C=lambda x,z,r:circ((x,0,z),r,ax,96)
        rings([C(0,.01,.3),C(.0,.06,.3),C(.15,.4,.13),C(.15,.48,.13)],INOX,.01)
    group(new(exc),(.12,-.98,0),(0,0,150))
    cam((-2.5,-4.5,2.1),(.16,-.12,.55),55)
def soporte_pieza(m=None):
    """silla plegada con dos orejas perforadas (pieza real del taller)"""
    m=m or YEL
    prof([(-.47,.075),(-.40,.0),(.40,.0),(.47,.075)],.98,m,.018,.03,(0,0,.012))
    H=[(-.36,0),(.36,0),(.19,.40),(.19,.55),(.09,.66),(-.09,.66),(-.19,.55),(-.19,.40)]
    for x in(-.27,.27):
        n=len(H); v=[(x+d,y,z+.02) for d in(-.013,.013) for y,z in H]
        f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        o=obj('oreja',v,f,m,.003); cut(o,[cyl((x,0,.50),.105,.2,DARK,(0,90,0),bev=0)])
def soporte():
    studio(.9)
    group(new(soporte_pieza),(-.18,-.25,0),(0,0,38))
    group(new(lambda:soporte_pieza(CR)),(.95,.75,0),(0,0,20))
    cam((-1.7,-3.3,1.9),(.14,.0,.25),52)
def ext(poly,z0,z1,m=None):
    """prisma vertical a partir de un contorno XY"""
    n=len(poly); v=[(x,y,z) for z in(z0,z1) for x,y in poly]
    return obj('ext',v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m or DARK)
def ovalo(cx,cy,l,r,k=16):
    h=l/2-r; return [(cx+h+r*math.sin(math.pi*i/k),cy-r*math.cos(math.pi*i/k)) for i in range(k+1)]+[(cx-h-r*math.sin(math.pi*i/k),cy+r*math.cos(math.pi*i/k)) for i in range(k+1)]
def omega_pieza():
    """omega galvanizada de 27 x 118 x 27 mm (medidas anotadas en la pieza real)"""
    prof([(-.395,.135),(-.295,.135),(-.295,0),(.295,0),(.295,.135),(.395,.135)],2.1,ALU,.01,.014,(0,0,.01))
def omega():
    studio(1.05)
    group(new(omega_pieza),(-.25,-.45,0),(0,0,24))
    for i in range(4): group(new(omega_pieza),(.45,.62,i*.022),(0,0,24))
    cam((-2.5,-3.9,2.0),(.02,-.02,.1),60)
def perfil_inox_pieza():
    """perfil en inoxidable con aberturas ovaladas y pestanas"""
    o=prof([(-.17,.12),(-.17,0),(.17,0),(.17,.085),(.225,.085)],1.7,INOX,.008,.012,(0,0,.008),(0,0,0),True)
    cs=[ext(ovalo(x,-.01,.44,.095),-.1,.06) for x in(-.54,0,.54)]
    cs+=[cyl((x,-.17,.075),.012,.1,DARK,(90,0,0),bev=0) for x in(-.7,-.27,.27,.7)]
    cut(o,cs)
def perfil_inox():
    studio(1.0)
    for y,x in((-.52,-.1),(.05,.02),(.62,.14)): group(new(perfil_inox_pieza),(x,y,0),(0,0,16))
    cam((-1.7,-3.4,2.5),(.02,.02,.04),66)
def bandeja_pieza():
    """bandeja en inoxidable con borde de retorno y perforaciones"""
    L,A,H=1.5,.72,.13
    cut(box((0,0,.005),(L,A,.01),INOX,0),[cyl((x,-.17,0),.105,.2,DARK,bev=0) for x in(-.54,-.18,.18,.54)])
    for k in(-1,1):
        box((0,k*(A/2-.005),H/2),(L,.01,H),INOX,.002); box((k*(L/2-.005),0,H/2),(.01,A,H),INOX,.002)
        box((0,k*(A/2-.03),H),(L,.06,.01),INOX,.002); box((k*(L/2-.03),0,H),(.06,A-.12,.01),INOX,.002)
def bandeja():
    studio(.95)
    group(new(bandeja_pieza),(-.05,-.4,0),(0,0,20))
    group(new(bandeja_pieza),(.18,.55,0),(0,0,20))
    cam((-1.6,-3.2,2.5),(.05,.04,.04),62)
def defensa_lamina_pieza():
    """defensa en lamina antes de acabado: frente plano, puntas plegadas y troqueles"""
    z0,z1=.03,.53
    def pl(d): return [(-1.5+d*.35,.42+d*.9),(-.98+d*.3,d),(.98-d*.3,d),(1.5-d*.35,.42+d*.9)]
    secs=[]
    for d,z in[(p.x,p.y) for p in fillet([(.13,z1),(0,z1),(0,z0),(.13,z0)],.02,6)]:
        q=pl(d); secs.append([(k.x,k.y,z) for k in fillet(q,.05,8)])
    n=len(secs[0]); v=[k for t in secs for k in t]
    o=obj('def',v,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(secs)-1) for j in range(n-1)],CR,0,.012,0)
    C=[box((0,0,.28),(.62,.3,.1),DARK,0)]
    for s in(-1,1):
        C+=[box((s*.78,0,.36),(.11,.3,.09),DARK,0),box((s*1.26,.22,.28),(.2,.5,.15),DARK,0,(0,0,s*39))]
        C+=[cyl((s*x,0,z),.013,.3,DARK,(90,0,0),bev=0,n=20) for x in(.45,.62) for z in(.12,.44)]
    cut(o,C)
def defensa_lamina():
    studio(1.05)
    group(new(defensa_lamina_pieza),(0,-.1,0),(0,0,-6))
    cam((-1.5,-4.5,1.7),(0,.0,.24),54)
def perfil_plegado_pieza():
    """perfil especial en hot rolled con quiebre de encaje"""
    prof([(-.24,.40),(-.24,0),(.22,0),(.22,.21),(.13,.28),(.13,.38)],1.0,HR,.02,.03,(0,0,.012))
def perfil_plegado():
    studio(.9)
    group(new(perfil_plegado_pieza),(-.32,-.3,0),(0,0,62))
    group(new(perfil_plegado_pieza),(.62,.3,0),(0,0,48))
    group(new(perfil_plegado_pieza),(-.5,1.05,0),(0,0,74))
    cam((-1.9,-3.2,1.75),(.0,.12,.17),66)
def guardas():
    studio(1.1)
    # base con motor-poleas y guarda perforada con marco
    box((0,.1,.05),(2.1,1.0,.1),DARK,.01)
    def frame():
        W2,H2=1.7,.98
        p=box((0,0,H2/2),(W2,.012,H2),YEL,.002)
        # perforaciones: una sola malla cortadora
        v=[];f=[];n=14
        for i in range(24):
            for j in range(12):
                x=-.69+i*.06+(.03 if j%2 else 0)*1; z=.15+j*.0605; k=len(v)
                if x>.71: continue
                for y in(-.05,.05): v+=[(x+.0205*math.cos(2*math.pi*a/n),y,z+.0205*math.sin(2*math.pi*a/n)) for a in range(n)]
                f+=[(k+n+a,k+n+(a+1)%n,k+(a+1)%n,k+a) for a in range(n)]+[tuple(range(k,k+n)),tuple(range(k+2*n-1,k+n-1,-1))]
        cut(p,[obj('perf',v,f,DARK)])
        for s in(-1,1): box((s*W2/2,.0,H2/2),(.05,.05,H2+.05),BLUE,.005)
        for z in(0,H2): box((0,.0,z),(W2,.05,.05),BLUE,.005)
        for s in(-1,1):
            for z in(.12,H2-.12): bolt((s*W2/2,-.03,z),(90,0,0),.013)
    group(new(frame),(0,-.36,.13))
    # costados y tapa plegados
    pl=[(-.34,.13),(.46,.13),(.46,1.27),(-.1,1.27),(-.34,1.1)]
    for s in(-1,1):
        v=[(s*.865+d,y,z) for d in(-.007,.007) for y,z in pl]; n=len(pl)
        obj('lado',v,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],YEL,.003)
    prof([(-.42,-.05),(-.42,0),(-.16,.17),(.42,.17),(.42,.1)],1.76,YEL,.012,.02,(0,.06,1.115))
    # manija y mirilla
    for x in(-.12,.12): cyl((x,-.43,1.0),.011,.1,STEEL,(90,0,0))
    cyl((0,-.475,1.0),.013,.27,STEEL,(0,90,0))
    # interior
    cyl((-.42,.05,.55),.27,.12,SKY,(90,0,0)); cyl((.45,.05,.5),.17,.12,SKY,(90,0,0)); cyl((-.42,.02,.55),.06,.3,STEEL,(90,0,0)); cyl((.45,.02,.5),.05,.3,STEEL,(90,0,0))
    light((0,.05,1.0),(0,.1,0),.9,26,(1,.95,.9),.4)
    cam((-2.15,-3.5,1.75),(.02,0,.62),55)
def carrocerias():
    studio(1.0)
    prof([(-.14,0),(-.075,0),(-.075,.13),(.075,.13),(.075,0),(.14,0)],1.9,CR,.012,.016,(.1,.62,.01),(0,0,-10))
    prof([(-.14,0),(-.075,0),(-.075,.13),(.075,.13),(.075,0),(.14,0)],1.9,CR,.012,.016,(.14,.62,.155),(0,0,-10))
    # guardabarros poligonal
    P=[(.55*math.cos(R(a)),.55*math.sin(R(a))) for a in range(180,-1,-30)]; P=[(-.55,-.12)]+P+[(.55,-.12)]
    prof(P,.42,CR,.014,.02,(.68,-.25,.14),(0,0,52))
    # escuadra con cartelas y perforaciones
    b=prof([(0,.5),(0,0),(.42,0)],.46,INOX,.018,.03,(-.62,-.2,.015),(0,0,-30),True)
    M=b
    g=[cyl((x,.28,0),.03,.2,DARK,bev=0) for x in(-.13,.13)]+[cyl((x,0,z),.03,.2,DARK,(90,0,0),bev=0) for x in(-.13,.13) for z in(.2,.38)]
    for c in g:c.parent=b
    cut(b,g)
    prof([(-.09,.0),(-.09,.16),(.09,.16),(.09,.0)],1.3,BLUE,.012,.02,(-.55,-.98,.01),(0,0,-10))
    prof([(-.12,.0),(0,.12),(.12,0)],1.0,INOX,.01,.02,(-.5,-.98,.18),(0,0,-10))
    cam((-2.0,-3.6,2.0),(.03,-.16,.2),53)
def bajo_plano():
    studio(.9)
    # plano tecnico sobre la mesa
    pm=mat('papel',(.86,.88,.9),metal=0,rough=.7); ink=mat('tinta',(.01,.06,.16),metal=0,rough=.8)
    def plano():
        box((0,0,.002),(1.9,1.3,.003),pm,0)
        def ln(x1,y1,x2,y2,w=.006): 
            d=math.hypot(x2-x1,y2-y1); box(((x1+x2)/2,(y1+y2)/2,.0042),(d,w,.0008),ink,0,(0,0,math.degrees(math.atan2(y2-y1,x2-x1))))
        def rc(a,b,c,d,w=.006): ln(a,b,c,b,w);ln(c,b,c,d,w);ln(c,d,a,d,w);ln(a,d,a,b,w)
        rc(-.9,-.6,.9,.6,.008); rc(.35,-.6,.9,-.38); ln(.35,-.49,.9,-.49,.004); ln(.62,-.6,.62,-.38,.004)
        rc(-.75,.0,-.05,.45); ln(-.6,.0,-.6,.45,.003); ln(-.2,.0,-.2,.45,.003)
        for x in(-.5,-.3):
            for y in(.12,.33): cyl((x,y,.0042),.022,.0008,ink,n=32,bev=0); cyl((x,y,.0046),.016,.0008,pm,n=32,bev=0)
        ln(-.75,.52,-.05,.52,.003); ln(-.75,.49,-.75,.55,.003); ln(-.05,.49,-.05,.55,.003); ln(-.82,.0,-.82,.45,.003)
        ln(-.75,-.45,-.75,-.2);ln(-.75,-.2,-.6,-.2);ln(-.6,-.2,-.6,-.4);ln(-.6,-.4,-.2,-.4);ln(-.2,-.4,-.2,-.2);ln(-.2,-.2,-.05,-.2);ln(-.05,-.2,-.05,-.45)
        ln(.3,.1,.75,.1);ln(.3,.1,.42,.28);ln(.75,.1,.86,.28);ln(.42,.28,.86,.28);ln(.3,.1,.3,-.12);ln(.75,.1,.75,-.12);ln(.3,-.12,.75,-.12);ln(.75,-.12,.86,.05);ln(.86,.05,.86,.28)
    group(new(plano),(.1,.0,0),(0,0,-9))
    b=prof([(-.42,0),(-.42,.2),(-.27,.2),(-.27,.02),(.27,.02),(.27,.2),(.42,.2),(.42,0)],.62,INOX,.014,.02,(.16,.16,.012),(0,0,-28),True)
    g=[cyl((x,y,.02),.034,.2,DARK,bev=0) for x in(-.18,.18) for y in(-.13,.13)]+[cyl((0,s*.345,.2),.022,.2,DARK,bev=0) for s in(-1,1)]
    for c in g:c.parent=b
    cut(b,g)
    prof([(0,.3),(0,0),(.26,0)],.3,CR,.014,.02,(-.78,-.12,.015),(0,0,40))
    # calibrador
    def cal():
        box((0,0,.03),(1.0,.05,.014),STEEL,.002); box((-.47,-.09,.03),(.05,.2,.014),STEEL,.003); box((-.3,-.09,.03),(.045,.2,.014),STEEL,.003); box((-.24,0,.036),(.2,.085,.02),STEEL,.004); box((-.47,.06,.03),(.03,.09,.012),STEEL,.003); cyl((-.2,-.05,.036),.02,.024,BOLT)
        for i in range(48): box((-.1+i*.012,-.012,.0375),(.0014,.012 if i%5 else .022,.0008),DARK,0)
    group(new(cal),(-.15,-.72,0),(0,0,8))
    cam((-1.25,-2.75,1.95),(.02,-.16,.06),54)
def prensa():
    """plegadora doblando una lamina: punzon, matriz en V y tope"""
    studio(1.15,(.01,.024,.042))
    L=3.4
    # punzones segmentados
    for i in range(7):
        x=-L/2+.24+i*.487
        v=[(-.05,1.65),(-.05,1.32),(-.07,1.2),(-.012,.913),(0,.905),(.012,.913),(.035,1.2),(.05,1.32),(.05,1.65)]
        n=len(v); V=[(s,y,z) for s in(-.241,.241) for y,z in v]; F=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
        o=obj('punzon',V,F,STEEL,.003); o.location=(x,0,0); 
    box((0,.02,1.86),(L+.3,.26,.46),BLUE,.012); box((0,-.13,1.70),(L+.2,.05,.13),STEEL,.004)
    for i in range(7): bolt((-L/2+.24+i*.487,-.165,1.70),(90,0,0),.02)
    box((0,-.118,1.93),(L+.3,.012,.05),SKY,.002)
    # matriz V
    v=[(-.17,.45),(-.17,.83),(-.10,.83),(0,.70),(.10,.83),(.17,.83),(.17,.45)]; n=len(v); V=[(s,y,z) for s in(-L/2,L/2) for y,z in v]
    obj('matriz',V,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],STEEL,.004)
    box((0,0,.36),(L+.2,.5,.2),DARK,.01); box((0,.05,.12),(L+.3,.36,.4),BLUE,.012)
    # lamina doblandose
    a=R(33); d=.95
    prof([(-d*math.cos(a),.80+d*math.sin(a)),(0,.80+.0),(.62*math.cos(a),.80+.62*math.sin(a))],2.7,INOX,.016,.07,(-.1,0,.04))
    # consolas delanteras
    for x in(-1.25,1.05): box((x,-.55,.58),(.1,.7,.07),STEEL,.006); box((x,-.3,.47),(.1,.2,.2),BLUE,.006)
    light((-1.5,-2.2,1.2),(0,0,1.0),1.5,55,(1,.95,.88)); light((.6,1.3,1.3),(0,0,.95),2.4,55,(.4,.72,1),.4)
    cam((-3.75,-2.3,1.62),(-.55,-.02,1.03),50,9)
def cizalla():
    """cizalla: cuchilla inclinada, pisadores y lamina"""
    studio(1.15,(.01,.024,.042))
    box((0,-.55,.72),(3.4,1.1,.09),STEEL,.006); box((0,-.4,.36),(3.3,.7,.62),BLUE,.012)
    for x in(-1.2,-.4,.4,1.2): box((x,-.62,.7675),(.05,.9,.006),DARK,.001)
    box((0,-.62,.782),(2.5,1.05,.016),INOX,.002,(0,0,0))
    # viga con cuchilla inclinada
    v=[(-1.75,.86),(1.75,1.06),(1.75,1.95),(-1.75,1.95)]
    def slab(v,y0,y1,m,b=.006):
        n=len(v); V=[(x,y,z) for y in(y0,y1) for x,z in v]; return obj('s',V,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],m,b)
    slab([(-1.7,.80),(1.7,1.0),(1.7,1.14),(-1.7,.94)],.03,.075,STEEL,.002); slab(v,.075,.25,BLUE)
    box((0,-.13,1.5),(3.5,.2,.42),BLUE,.012); box((0,-.236,1.5),(3.5,.012,.05),SKY,.002)
    for i in range(9):
        x=-1.4+i*.35; cyl((x,-.15,1.2),.05,.25,STEEL); cyl((x,-.15,.95),.036,.3,BOLT); cyl((x,-.15,.81),.065,.04,RUB)
    for x in(-1.72,1.72): box((x,-.1,1.1),(.12,1.0,1.75),BLUE,.015)
    light((-1.5,-2.2,1.2),(0,0,1.0),1.5,60,(1,.95,.88)); light((0,1.2,1.0),(0,0,.85),2.4,50,(.4,.72,1),.4)
    cam((-2.3,-3.1,2.0),(-.1,-.12,1.02),46,8)
GALV=mat('galv',(.60,.63,.66),rough=.33,brush=.09,scale=(5,5,5),bump=.04)
CONC=mat('concreto',(.13,.135,.14),metal=0,rough=.8,brush=.1,scale=(4,4,4),bump=.3)
BALD=mat('baldosa',(.30,.35,.38),metal=0,rough=.28)
def tolva_almacenamiento():
    """tolva cilindrica de fondo conico para almacenamiento de grano o concentrado"""
    studio(1.75)
    Z=1.35; Rr=.78; ax=((1,0,0),(0,1,0))
    for i in range(3):
        a=Z+i*.6; rings([circ((0,0,a),Rr,ax,96),circ((0,0,a+.6),Rr,ax,96)],GALV,.012)
    for i in range(4): rings([circ((0,0,Z+i*.6-.022),Rr+.022,ax,96),circ((0,0,Z+i*.6+.022),Rr+.022,ax,96)],GALV,.02)
    for i in range(4):
        for k in range(32): 
            t=2*math.pi*k/32; bolt(((Rr+.036)*math.cos(t),(Rr+.036)*math.sin(t),Z+i*.6),(0,90,math.degrees(t)),.011)
    rings([circ((0,0,Z),Rr,ax,96),circ((0,0,.52),.15,ax,96),circ((0,0,.40),.15,ax,96)],GALV,.012)
    cyl((0,0,.40),.23,.022,STEEL); cyl((0,0,.372),.23,.022,STEEL)
    for k in range(8): bolt((.19*math.cos(k*math.pi/4),.19*math.sin(k*math.pi/4),.413),r=.013)
    box((.05,0,.386),(.62,.3,.012),INOX,.002); cyl((.37,0,.386),.014,.3,STEEL,(90,0,0))
    # costillas del cono
    for k in range(8):
        t=2*math.pi*(k+.5)/8; p=Vector((Rr*math.cos(t),Rr*math.sin(t),Z)); q=Vector((.16*math.cos(t),.16*math.sin(t),.53)); m=(p+q)/2; d=p-q
        o=box((0,0,0),(.045,.012,d.length*.96),GALV,.003); o.location=m+Vector((math.cos(t),math.sin(t),-.8))*.012; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    # techo y boca de carga
    zt=Z+1.8; rings([circ((0,0,zt-.02),Rr+.06,ax,96),circ((0,0,zt+.02),Rr+.06,ax,96),circ((0,0,zt+.33),.2,ax,96),circ((0,0,zt+.43),.2,ax,96)],GALV,.012); cyl((0,0,zt+.45),.24,.04,BLUE)
    # patas y arriostres
    for k in range(4):
        t=math.pi/4+k*math.pi/2; x,y=(Rr+.07)*math.cos(t),(Rr+.07)*math.sin(t)
        box((x,y,(Z+.35)/2),(.085,.085,Z+.35),BLUE,.006,(0,0,45)); box((x,y,.01),(.22,.22,.02),BLUE,.004,(0,0,45)); 
        t2=t+math.pi/2; x2,y2=(Rr+.07)*math.cos(t2),(Rr+.07)*math.sin(t2); c=Vector(((x+x2)/2,(y+y2)/2,.24)); L=math.hypot(x2-x,y2-y); g=math.degrees(math.atan2(y2-y,x2-x))
        box(c,(L,.05,.05),BLUE,.004,(0,0,g)); box((c.x,c.y,Z-.06),(L,.06,.07),BLUE,.004,(0,0,g))
    # escalera
    t=math.radians(-28); ux,uy=math.cos(t),math.sin(t); vx,vy=-uy,ux
    for s in(-1,1): 
        box((ux*(Rr+.2)+vx*s*.17,uy*(Rr+.2)+vy*s*.17,1.72),(.022,.04,3.3),YEL,.003,(0,0,math.degrees(t)))
        for z in(1.6,2.3,3.0): box((ux*(Rr+.1)+vx*s*.17,uy*(Rr+.1)+vy*s*.17,z),(.2,.03,.03),YEL,.003,(0,0,math.degrees(t)))
    for i in range(12): cyl((ux*(Rr+.2),uy*(Rr+.2),.2+i*.275),.013,.34,YEL,(90,0,math.degrees(t)))
    cam((-4.4,-7.4,2.5),(.05,0,1.70),53)
def techo_silo():
    """techo conico de silo por gajos con pestanas dobladas, escotilla y anillo"""
    studio(1.55)
    N=24; R0=1.5; r1=.24; z0=.42; z1=1.12; ax=((1,0,0),(0,1,0))
    for k in range(N):
        a,b=2*math.pi*k/N,2*math.pi*(k+1)/N
        P=lambda r,z,t:(r*math.cos(t),r*math.sin(t),z)
        if k==16:continue
        obj('gajo',[P(R0,z0,a),P(R0,z0,b),P(r1,z1,b),P(r1,z1,a)],[(0,1,2,3)],GALV,0,.012)
    # gajo levantado: muestra la pieza individual con sus pestanas
    def gajo():
        a=math.pi/N; L=math.hypot(R0-r1,z1-z0); w0=R0*math.sin(a); w1=r1*math.sin(a)
        v=[(-w0,0,-.055),(-w0,0,0),(w0,0,0),(w0,0,-.055),(-w1,L,-.055),(-w1,L,0),(w1,L,0),(w1,L,-.055)]
        obj('g',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6)],INOX,0,.009)
    a16=2*math.pi*16.5/N; sl=math.degrees(math.atan2(z1-z0,R0-r1))
    P0=Vector((R0*math.cos(a16),R0*math.sin(a16),z0)); 
    g=group(new(gajo)); g.location=P0+Vector((math.cos(a16)*.62,math.sin(a16)*.62,.24)); g.rotation_euler=(R(sl),0,a16+math.pi/2)
    # nervios sobre cada union
    for k in range(N):
        t=2*math.pi*k/N; p=Vector((R0*math.cos(t),R0*math.sin(t),z0)); q=Vector((r1*math.cos(t),r1*math.sin(t),z1)); d=q-p
        o=box((0,0,0),(d.length,.028,.055),GALV,.004); o.location=(p+q)/2+Vector((0,0,.028)); o.rotation_euler=(0,-math.atan2(d.z,math.hypot(d.x,d.y)),t+math.pi)
        for f in(.12,.5,.88): bolt(p+d*f+Vector((0,0,.058)),(0,0,0),.009)
    # anillo perimetral, cumbrera y tapa
    rings([circ((0,0,z0-.2),R0+.02,ax,96),circ((0,0,z0+.0),R0+.02,ax,96)],GALV,.014); rings([circ((0,0,z0-.2),R0+.05,ax,96),circ((0,0,z0-.165),R0+.05,ax,96)],GALV,.05)
    rings([circ((0,0,z1-.03),r1+.02,ax,72),circ((0,0,z1+.14),r1+.02,ax,72)],GALV,.014); rings([circ((0,0,z1+.17),r1+.09,ax,72),circ((0,0,z1+.32),.04,ax,72)],BLUE,.012)
    for k in range(6): t=k*math.pi/3; cyl((r1*math.cos(t),r1*math.sin(t),z1+.15),.012,.12,STEEL)
    # interior oscuro bajo el gajo retirado y apoyos
    for k in range(6):
        t=2*math.pi*(k+.25)/6; box(((R0-.02)*math.cos(t),(R0-.02)*math.sin(t),.11),(.14,.14,.22),BLUE,.006,(0,0,math.degrees(t)))
    cam((-2.6,-6.2,3.3),(-.05,-.3,.5),52)
def caja_desague():
    """caja de desague sanitaria en inoxidable: rejilla, canastilla y salida, sobre piso de planta"""
    studio(1.0)
    # piso cortado en seccion para ver la caja empotrada
    for i in range(6):
        for j in range(3):
            x,y=-1.25+i*.5,-.1+j*.5+.32
            if abs(x)<.52 and y<.5: continue
            box((x,y,.60),(.492,.492,.03),BALD,.003)
    box((0,.74,.29),(3.0,1.0,.585),CONC,.004)
    for s in(-1,1): box((s*1.02,.1,.29),(.96,.5,.585),CONC,.004)
    W,D,Hh=.42,.36,.42; cx,cy,zt=0,.06,.62
    def rc(a,b,z): return [(cx-a,cy-b,z),(cx+a,cy-b,z),(cx+a,cy+b,z),(cx-a,cy+b,z)]
    def tub(sec,m,t=.01):
        n=4; v=[p for q in sec for p in q]; f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(sec)-1) for i in range(n)]
        o=obj('t',v,f,m,0,t,0); b=o.modifiers.new('b','BEVEL'); b.width=.004; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=R(30); return o
    tub([rc(W+.07,D+.07,zt),rc(W,D,zt),rc(W,D,zt-Hh),rc(.12,.12,zt-Hh-.09)],INOX,.012)
    cyl((cx,cy,.05),.1,.12,INOX,n=72); 
    # rejilla de platinas apoyada a medio retirar
    def rej():
        for i in range(19): box((-.378+i*.042,0,0),(.008,.70,.045),INOX,.001)
        for y in(-.35,-.12,.12,.35): box((0,y,0),(.80,.01,.045),INOX,.001)
        for x in(-.4,.4): box((x,0,0),(.012,.71,.05),INOX,.001)
    group(new(rej),(.60,.62,.93),(58,0,-14))
    # canastilla perforada
    def can():
        a,b,h=.27,.2,.26
        v=[];f=[];n=12
        def paso(cx_,cz,eje):
            k=len(v)
            for d in(-.5,.5):
                for q in range(n):
                    c,s_=.0125*math.cos(2*math.pi*q/n),.0125*math.sin(2*math.pi*q/n); v.append((cx_+c,d,cz+s_) if eje=='y' else (d,cx_+c,cz+s_))
            A,B=(list(range(k,k+n)),list(range(k+n,k+2*n)))
            if eje=='y': f.extend([(B[q],B[(q+1)%n],A[(q+1)%n],A[q]) for q in range(n)]+[tuple(A),tuple(B[::-1])])
            else: f.extend([(A[q],A[(q+1)%n],B[(q+1)%n],B[q]) for q in range(n)]+[tuple(A[::-1]),tuple(B)])
        fr=[];
        for i in range(12):
            for j in range(5): paso(-.22+i*.04,.05+j*.04,'y')
        cu=obj('perf',list(v),list(f),DARK); v.clear(); f.clear()
        for i in range(8):
            for j in range(5): paso(-.14+i*.04,.05+j*.04,'x')
        cu2=obj('perf',list(v),list(f),DARK)
        for s in(-1,1): cut(box((0,s*b,h/2),(2*a,.008,h),INOX,0),[cu])
        for s in(-1,1): cut(box((s*a,0,h/2),(.008,2*b,h),INOX,0),[cu2])
        box((0,0,.004),(2*a,2*b,.008),INOX,0)
        for s in(-1,1): box((0,s*b,h),(2*a+.03,.022,.014),INOX,.002); box((s*a,0,h),(.022,2*b+.03,.014),INOX,.002)
        pts=[(-.16,0,h),(-.16,0,h+.12),(.16,0,h+.12),(.16,0,h)]
        for x in(-.16,.16): cyl((x,0,h+.06),.009,.13,STEEL)
        cyl((0,0,h+.125),.009,.33,STEEL,(0,90,0)); box((0,0,h),(.36,.02,.01),INOX,.001)
    group(new(can),(-.80,-.66,.0),(0,0,-24))
    # codo de salida
    cyl((.0,cy,.03),.125,.02,INOX,n=72)
    light((-.4,-1.6,1.9),(0,0,.4),1.0,28,(1,.98,.95))
    cam((-1.7,-3.6,2.35),(-.06,-.04,.42),45)
MODELOS={'ducto':ducto_codo,'cono':cono_pieza,'soporte':soporte_pieza,'omega':omega_pieza,'perfil_inox':perfil_inox_pieza,'bandeja':bandeja_pieza,'defensa_lamina':defensa_lamina_pieza,'perfil_plegado':perfil_plegado_pieza}
if out.endswith('.glb'):
    # modelo web: solo la pieza, sin estudio, luces ni texturas procedurales
    studio=light=cam=lambda *a,**k:None
    (MODELOS.get(name) or globals()[name])()
    for m in bpy.data.materials:
        nt=m.node_tree; b=nt.nodes['Principled BSDF']
        for l in list(nt.links):
            if l.to_node==b: nt.links.remove(l)
        if b.inputs['Metallic'].default_value>.5: b.inputs['Roughness'].default_value=max(.3,b.inputs['Roughness'].default_value)
    for o in col.objects:
        for q in[q for q in o.modifiers if q.type=='BEVEL']: o.modifiers.remove(q)
    bpy.context.view_layer.update()
    for o in col.objects: o.select_set(not o.hide_render)
    bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',use_selection=True,export_apply=True,export_yup=True,export_texcoords=False,export_animations=False)
    sys.exit(0)
globals()[name]()
for o in col.objects:
    if o.type=='MESH' and any(m.type=='EDGE_SPLIT' for m in o.modifiers): pass
r=sc.render; r.engine='CYCLES'; r.resolution_x=W; r.resolution_y=H; r.filepath=out; r.image_settings.file_format='PNG'
c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.sample_clamp_indirect=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
bpy.ops.render.render(write_still=True)

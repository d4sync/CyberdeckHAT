# -*- coding: utf-8 -*-
"""VO IN 3D CHO CYBERDECK, BAN 7 (CyberHAT + Raspberry Pi 5 + 2 pin 605080) - CadQuery, don vi mm.
He truc: nhin tu phia man hinh, x sang phai, y len tren, z huong ve nguoi dung.
Chay:  python vo_cyberdeck.py   (can kich_thuoc.json cung thu muc; doc_step.py va
cyberhat_lap_rap.step chi can cho file lap_rap_day_du.step)
[DOAN] = so uoc luong, can do / in thu."""
import json, math, os
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(HERE, "kich_thuoc.json"), encoding="utf-8"))
K, PI = J["keep_free"], J["raspberry_pi_5_with_cooler"]

# ===================== THAM SO =====================
T_LCD, T_KB = 2.5, 2.5            # day man hinh / ban phim (nen bang nhau de mat truoc phang)
Z_HAT = 1.6                       # mat truoc board = duong ghep hai nua vo
Z_FRONT = Z_HAT + max(T_LCD, T_KB)
Z_IN, Z_OUT = J["case_target"]["z_back"]   # -18.7, -20.7:       # mat trong / mat ngoai nap lung
XI0, XI1, YI0, YI1 = J["case_target"]["inner"]
XO0, XO1, YO0, YO1 = J["case_target"]["outer"]
R_IN, R_OUT = 4.5, 6.5            # goc trong, goc ngoai
EDGE_C, EDGE_R = 1.6, 5.2         # canh lung: mot cung tron bat dau tu 45 do o mat ban in, in up lung xuong khong can support
GAP_OPEN = 0.25                   # ho quanh man hinh, ban phim
R_WIN = 0.5                       # goc bo cua cua so man hinh, ban phim (nho hon 3.4 lan khe nen goc vuong van lot)
FR_C, FR_R = 1.0, 3.3             # mep ngoai khung truoc: cung tron bat dau tu 45 do o mat ban in, tiep tuyen voi thanh dung
WIN_C, WIN_R = 0.3, 1.0           # mep cua so: cung kieu, nho hon
# --- ban phim hai lop: lop duoi co ria rong (bat oc) giau duoi khung, lop tren lo ra ---
RIM_ROOM = 1.5                    # hoc cho lop duoi, tinh tu mat board. Ria day toi da 1.4. Go che con lai = 2.5 - 1.5 = 1.0
RIM_GAP = 0.4                     # ho quanh ria
KB_CORNER = [[28.0211, -124.05], [27.0278, -127.1041], [24.4636, -129.0378], [21.5782, -129.7924], [18.6067, -130.0463]]   # goc duoi cua so phim: hai cung tron R5.35, R17.51 tiep tuyen nhau, khop silk, da noi ra GAP_OPEN; diem 1-2-3 va 3-4-5; x tinh tu truc giua
R_KB_SHOULDER = 0.6               # goc loi cua khung o hai vai hang phim cuoi
FIT = 0.2                         # khe lap moi phia
CO_THANH_NGANG = True             # thanh manh giua man hinh va ban phim
BAR_X, BAR_Z0 = (11.0, 60.0), 3.1 # doan thanh ngang chi day tu BAR_Z0 toi mat truoc

# --- vit, oc cay ---
D_THRU, D_HEAD = 2.8, 5.4         # lo suot M2.5; mieng con (dau vit M2.5 chim toi da 5.0)
D_INSERT, L_INSERT = 3.2, 6.5     # [DOAN] lo cho oc cay nhiet M2.5 ngoai 3.5 dai 4
FRONT_SCREWS = [(24, -4), (82, -4), (4.2, -112), (82, -133)]
PI_HOLES = [(24, -4), (82, -4), (24, -53), (82, -53)]
PINS, D_PIN, L_PIN = [(3.5, -87), (82.5, -87)], 2.4, 1.4
D_BOSS, Z_PI = 5.5, PI["PI_pcb"][4]
COLUMN, D_COLUMN = (82, -133), 7.0

# --- cong: mep lo = duong bao that cua cong noi deu ra, dong tam ---
PO = J["port_openings"]
GAP_PORT = 0.25                   # khe ho quanh moi cong (da tinh san trong kich_thuoc.json, doi o day chi doi HDMI / USB-C)
CH = 0.5                          # vat mep ngoai cua hoc phich
CH_LEFT = 0.25                    # vat mep lo Ethernet, USB: nho de lo khong nhin rong ra
R_PORT = 0.65                     # goc bo lo Ethernet, USB
POCKET = {"pi_usbc": 1.9, "usbc_charge": 1.9, "hdmi0": 1.74, "hdmi1": 1.74}   # hoc cho vo nhua cua phich, noi ra tu duong bao cong
R_CONN = {"pi_usbc": 1.3, "usbc_charge": 1.0}   # goc bo cua chinh dau USB-C (do tren connector_outline)
D_LED = 1.5
SD_GRIP, SD_R = 1.5, 6.0          # hom mong tay: do sau, ban kinh
SD_FLAT = (-31.0, -26.0)          # doan thang cua hom; hai dau la chom cau
# dai luoi lien cua khung truoc o mep trai (tren Ethernet + USB 3 + USB 2)
BAND_Y, BAND_Z, BAND_FIT, BAND_R = (-64.7, -1.0), -2.45, 0.2, 1.2
# jack tai nghe
JACK_X, JACK_Z = PO["jack"]["axis_x_z"]
D_JACK_OUT, D_JACK_IN = 9.4, 5.6
JACK_FLOOR, JACK_RIM = -139.1, 1.0   # y day hoc phich; day vanh
JACK_TIP = -1.0                   # luoi khung truoc dung o day de mui khong nhon nhu dao

# mep tren: lo chia doi o z TB_Z. Khung truoc co dai luoi om nua tren, vo sau om nua duoi (nhu mep trai), khong co mieng roi
TOP_PORTS = ("pi_usbc", "hdmi0", "hdmi1")
TB_X, TB_Z, TB_FIT = (39.4, 82.2), -13.8, 0.2
TB_PAD_X, TB_PAD_TOP = (40.2, 81.4), -10.5          # phan day vao trong de om cong; vat 45 do phia tren
TB_IN_FRONT, TB_IN_BACK = -0.2, -0.2                 # mat trong; khung lap theo duong lech ra 2.4 mm nen khong cham mep board (y 0)
TB_FLOOR = {"pi_usbc": 0.70, "hdmi0": 1.10, "hdmi1": 1.10}   # day hoc phich = mieng cong
TB_FINS = [(52.3, 53.7), (65.8, 67.2)]               # vau cua vo sau dung sau luoi, giu luoi khong bi day vao khi cam phich
TB_SLIDE = 5.8                                       # lap khung: ha o vi tri lech +y 2.4 mm toi do cao nay, day vao, ha tiep
# mep duoi: vanh om USB-C sac moc lien tu thanh vo sau, ho phia tren
J1_X, J1_IN, J1_FLOOR, J1_Z = (35.7, 50.3), -136.6, -137.45, (-5.5, -0.1)   # z -5.5 = noc khoang pin, khong xuong thap hon
J1_WEDGE = 0.85                                      # chan vat 45 duoi vanh
J1_POCKET_Z = -5.0                                   # day hoc phich trong vanh (vo phich toi da xuong toi -5.0)

# --- thong gio: to ong o hai cho quat thoi gio nong (mep phai canh cooler, luoi quat o lung), khe bo tron cho cac cho con lai ---
SLOT, PITCH = 2.2, 10/3             # khe rong 2.2, buoc 3.33: ba khe cho moi nut bam (nut cach nhau 10)
INTAKE_X0, INTAKE_N, INTAKE_SKIP = 59.63, 16, 6         # mep tren: mot luoi khe tu phai sang trai, trung tam HDMI 0 va HDMI 1; bo khe thu 6 o duong ghep
INTAKE_Z = (-8.7, -1.5)
EXH_ROWS, EXH_TOP = (10, 11, 10), -0.9                  # mep phai, canh cooler: luc giac dai ba hang, doi xung qua khe the nho va nam tron phia tren hom
HOT_N, HOT_Z = 9, (-15.0, -5.2)                         # mep phai, duoi ba nut: 9 khe doi xung qua nut giua, canh theo nut
HEX_AF, HEX_RIB = 3.5, 0.9          # o luc giac, gan giua = 2 duong nhua 0.45
FAN_ROWS = (3, 4, 5, 4, 3)          # luc giac lon 19 o cho quat
SPK_C, SPK_N, SPK_L, SPK_PITCH = (73.7, -101.5), 7, 16.0, 3.4
FAN, FAN_C, FAN_PITCH = 25.0, (73.7, -73.5), 20.0   # [DOAN] lo vit quat 25 mm cach nhau 20
# --- ong gio: in roi, kep giua Pi va board; don khi nong sau la nhom ra mep phai, khong cho quat cooler hut lai ---
DUCT_T, DUCT_LID = 0.9, (-1.55, -0.75)
DUCT_X, DUCT_XE = (57.1, 86.1), 77.5                    # man chan canh quat; vach canh cong USB-C cua Pi
DUCT_XH = 79.2                                          # header cua Pi toi x 79.0
DUCT_Y0, DUCT_Y1, DUCT_YE = -49.1, -7.4, -55.95         # canh header J4; phia cong HDMI; vach kin canh header
DUCT_RIBS = (62.95, 69.75, 76.5)                        # gan ep gio di xuyen qua la nhom (dinh la z -5.31)
SUG = J["suggested_structure_already_checked_free"]
SPK, RIB_R = SUG["speaker_20x30"], SUG["rib_right"]

# --- nut bam ---
BTN = {"VOL_CONG": -60.5, "VOL_TRU": -70.5, "NGUON": -80.5}
BTN_Z, X_SW, BTN_GAP = (-2.7, -0.7), 85.58, 0.15
BTN_OUT, BTN_W, FLG_W, X_FLG = 0.8, 5.0, 8.0, 87.6   # X_FLG: mat trong cua thanh giu vai nut
RIDGE = 0.4                       # go noi them tren nut NGUON

# --- vach pin: hop up, ho phia y am va phia lung ---
VP, VP_T = SUG["partition"], 1.0
VP_X0, VP_X1, VP_Y0, VP_Y1 = VP[:4]
VP_Z, VP_TR = (VP[4], VP[5]), 0.8           # vach phai day 0.8
VP_POSTS = [((5.0, -69.0), 4.6), ((5.0, -98.0), 4.6), ((63.1, -119.5), 4.0)]   # 3 vit M2x6 tu cat ren
VP_DOOR_Y, VP_DOOR_Z = -122.5, -6.5         # cua luon day pin + NTC o vach phai
D_M2_PILOT, D_M2 = 1.7, 2.2

# --- ngam cai ---
SNAP_BOT_X, SNAP_SIDE_Y, SNAP_W = (18.0, 61.0), -106.0, 8.0
SNAP_Z0 = -4.15                   # ngan hon ban 1 de cach mat vach pin (z -4.5) 0.35


# ===================== HAM PHU =====================
def bx(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))

def cyl(x, y, d, z0, z1):
    return cq.Workplane("XY").circle(d/2).extrude(z1-z0).translate((x, y, z0))

def cone(x, y, d0, z0, d1, z1):
    return cq.Workplane(obj=cq.Solid.makeCone(d0/2, d1/2, z1-z0, cq.Vector(x, y, z0)))

def rrect(x0, x1, y0, y1, r, z0, z1):
    return bx(x0, x1, y0, y1, z0, z1).edges("|Z").fillet(r)

def prism_xz(pts, y0, y1):
    return cq.Workplane("XZ", origin=(0, y1, 0)).polyline(pts).close().extrude(y1-y0)

def prism_yz(pts, x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1-x0)

def grow(box, g):
    return [box[0]-g, box[1]+g, box[2]-g, box[3]+g, box[4]-g, box[5]+g]

def csk_front(p):
    x, y = p; h = (D_HEAD-D_THRU)/2
    return cyl(x, y, D_THRU, Z_HAT-1, Z_FRONT+1).union(cone(x, y, D_THRU, Z_FRONT-h, D_HEAD, Z_FRONT))

def csk_back(p, z_top):
    x, y = p; h = (D_HEAD-D_THRU)/2
    return cyl(x, y, D_THRU, Z_OUT-1, z_top).union(cone(x, y, D_HEAD, Z_OUT, D_THRU, Z_OUT+h))

def rr_wire(plane, at, box, rad, c):
    """Chu nhat bo goc bang cung tron that, noi them c. plane: "XZ" (y = at) hoac "YZ" (x = at)"""
    u0, u1, w0, w1 = box
    o = (0, at, 0) if plane == "XZ" else (at, 0, 0)
    w = cq.Workplane(plane, origin=o).center((u0+u1)/2, (w0+w1)/2).rect(u1-u0+2*c, w1-w0+2*c).wires().val()
    return w.fillet2D(rad+c, w.Vertices())

def hdmi_wire(name, at, c):
    """Chu D: duong bao cong (gom ca mep loe) noi them c, cung tron that. Ve tu than cong, nho hon duong bao LIP"""
    LIP = 0.36
    x0, x1, z0, z1 = PO[name]["connector_bbox"]; x0 += LIP; x1 -= LIP; z0 += LIP; z1 -= LIP
    zs, d = z0+0.95, 0.915                            # hai goc duoi vat, do tren connector_outline
    pts = [(x0, z1), (x1, z1), (x1, zs), (x1-d, z0), (x0+d, z0), (x0, zs)]
    w = cq.Workplane("XZ", origin=(0, at, 0)).polyline(pts).close().wires().val()
    v = w.Vertices()
    w = w.fillet2D(0.45, [q for q in v if q.Z > -13]); w = w.fillet2D(0.25, [q for q in w.Vertices() if q.Z < -14.3 and
        min(abs(q.X-a)+abs(q.Z-b) for a, b in pts[2:]) < 1e-3])
    return w.offset2D(LIP+c, "arc")[0]

def conn_wire(name, at, c):
    """Duong bao cong (USB-C hoac HDMI) noi them c, trong mat phang y = at"""
    if name.startswith("hdmi"): return hdmi_wire(name, at, c)
    return rr_wire("XZ", at, PO[name]["connector_bbox"], R_CONN[name], c)

def slot_x(y, z0, z1, x0, x1):
    """Khe dung bo tron hai dau, xuyen theo x (mep phai)"""
    return cq.Workplane("YZ", origin=(x0, y, (z0+z1)/2)).slot2D(z1-z0, SLOT, 90).extrude(x1-x0)

def slot_y(x, z0, z1, y0, y1):
    return cq.Workplane("XZ", origin=(x, y1, (z0+z1)/2)).slot2D(z1-z0, SLOT, 90).extrude(y1-y0)

def slot_z(x0, x1, y, z0, z1):
    """Khe nam ngang xuyen nap lung"""
    return cq.Workplane("XY", origin=((x0+x1)/2, y, z0)).slot2D(x1-x0, SLOT, 0).extrude(z1-z0)

def intake(front):
    """Khe mep tren: cung mot luoi cho dai luoi khung truoc (front) va vo sau"""
    out = None
    for i in (range(INTAKE_SKIP) if front else range(INTAKE_SKIP+1, INTAKE_N)):
        q = slot_y(INTAKE_X0-i*PITCH, *INTAKE_Z, YI1-0.5, YO1+1); out = q if out is None else out.union(q)
    return out

def hex_pts(c, af):
    r = af/2/math.cos(math.pi/6)
    return [(c[0]+r*math.sin(k*math.pi/3), c[1]+r*math.cos(k*math.pi/3)) for k in range(6)]

def hex_x(cells, x0, x1, af):
    """To ong xuyen theo x; dinh nhon huong z nen in dung khong can support"""
    w = cq.Workplane("YZ", origin=(x0, 0, 0))
    for c in cells: w = w.polyline(hex_pts(c, af)).close()
    return w.extrude(x1-x0)

def hex_z(cells, z0, z1, af):
    w = cq.Workplane("XY", origin=(0, 0, z0))
    for c in cells: w = w.polyline(hex_pts(c, af)).close()
    return w.extrude(z1-z0)

def patch(c, rows, af, rib):
    """Mang to ong: so o moi hang cho truoc, can giua tai c"""
    p, h = af+rib, (af+rib)*math.cos(math.pi/6)
    return [(c[0]+(i-(k-1)/2)*p, c[1]+(j-(len(rows)-1)/2)*h) for j, k in enumerate(rows) for i in range(k)]

def kb_window(z0, z1):
    """Cua so theo lop tren cua ban phim (silk), noi ra GAP_OPEN. Hai goc duoi la hai cung tron theo silk, doi xung"""
    P = [tuple(q) for q in J["keyboard"]["visible_outline"]]; g = GAP_OPEN
    x0, x1, yt = min(q[0] for q in P), max(q[0] for q in P), max(q[1] for q in P); xm = (x0+x1)/2
    yb = min(q[1] for q in P); ys = [q[1] for q in P if q[0] < x0+0.1 and q[1] < yt-1][0]
    B = KB_CORNER; e = len(B)-1; V = lambda *q: cq.Vector(*q, z0)
    left, right = [V(xm-q[0], q[1]) for q in B], [V(xm+q[0], q[1]) for q in B]
    pl = lambda *q: [cq.Edge.makeLine(a, b) for a, b in zip(q[:-1], q[1:])]
    E = (pl(right[e], left[e])+[cq.Edge.makeThreePointArc(left[4], left[3], left[2]), cq.Edge.makeThreePointArc(left[2], left[1], left[0])]
         +pl(left[0], V(x0-g, ys-g), V(x0-g, yt+g), V(x1+g, yt+g), V(x1+g, ys-g), right[0])
         +[cq.Edge.makeThreePointArc(right[0], right[1], right[2]), cq.Edge.makeThreePointArc(right[2], right[3], right[4])])
    w = cq.Workplane(obj=cq.Solid.extrudeLinear(cq.Wire.assembleEdges(E), [], cq.Vector(0, 0, z1-z0)))
    near = lambda x, y: cq.selectors.BoxSelector((x-.05, y-.05, z0-1), (x+.05, y+.05, z1+1), boundingbox=False)
    for x in (x0-g, x1+g):
        for y in (ys-g, yt+g): w = w.edges("|Z").edges(near(x, y)).fillet(R_WIN)
    for x in (xm-B[0][0], xm+B[0][0]): w = w.edges("|Z").edges(near(x, ys-g)).fillet(R_KB_SHOULDER)
    return w

def soft_front(f, c, r, box=None):
    """Bo mep o mat truoc: vat c x 45 do roi cung tron r tiep tuyen voi thanh dung (r = 3.3 c thi ca mep la mot cung)"""
    B = cq.selectors.BoxSelector; zf = Z_FRONT
    b = box or (XO0-1, XO1+1, YO0-1, YO1+1)
    f = f.edges(B((b[0], b[2], zf-.01), (b[1], b[3], zf+.01))).chamfer(c)
    return f.edges(B((b[0], b[2], zf-c-.01), (b[1], b[3], zf-c+.01))).fillet(r)

def soft_edge(s, face, z, sg):
    """Vat EDGE_C quanh mat 'face' (o cao do z, vat lieu ve phia sg) roi bo tron mep noi voi thanh dung"""
    s = s.faces(face).edges().chamfer(EDGE_C); e = z+sg*EDGE_C
    return s.edges(cq.selectors.BoxSelector((XO0-1, YO0-1, e-0.02), (XO1+1, YO1+1, e+0.02))).fillet(EDGE_R)

def shadow(s, box, c=0.3):
    """Vat nho mep ngoai cua dai luoi: duong ghep thanh ranh bong, che sai lech giua hai manh in"""
    return s.edges(cq.selectors.BoxSelector(box[0], box[1])).chamfer(c)

def port_tool(wire, outer, inner, CH=CH):
    """Lo xuyen theo duong bao wire(at, c) tu mat ngoai 'outer' toi 'inner' + vat mep ngoai CH"""
    sg = 1 if inner > outer else -1
    ax = (lambda t: cq.Vector(t, 0, 0)) if wire.__name__ == "yz" else (lambda t: cq.Vector(0, t, 0))
    a = outer-sg*1.0
    body = cq.Solid.extrudeLinear(wire(a, 0), [], ax(inner-a))
    lip = cq.Solid.extrudeLinear(wire(a, CH), [], ax(outer-a))
    flare = cq.Solid.makeLoft([wire(outer, CH), wire(outer+sg*CH, 0)], True)
    return cq.Workplane(obj=body.fuse(lip, flare).clean())

def tool_left(name):
    def yz(at, c): return rr_wire("YZ", at, PO[name]["opening_bbox"], R_PORT, c)
    return port_tool(yz, XO0, XI0+2.4, CH_LEFT)

def tool_pocket(name, outer, inner):
    """Hoc cho vo nhua cua phich, tu mat ngoai 'outer' toi 'inner'"""
    def xz(at, c): return conn_wire(name, at, POCKET[name]+c)
    return port_tool(xz, outer, inner)

def tool_hug(name, y0, y1, ch=0.0):
    """Lo om cong, khe GAP_PORT"""
    return cq.Workplane(obj=cq.Solid.extrudeLinear(conn_wire(name, y0, GAP_PORT+ch), [], cq.Vector(0, y1-y0, 0)))

def tool_top():
    """Dao khoet chung cho khung truoc va vo sau: hoc phich + lo om ba cong mep tren"""
    t = None
    for n in TOP_PORTS:
        q = tool_pocket(n, YO1, TB_FLOOR[n]).union(tool_hug(n, -1.5, TB_FLOOR[n]+1)); t = q if t is None else t.union(q)
    return t

def ycyl(d, y0, y1):
    return cq.Workplane(obj=cq.Solid.makeCylinder(d/2, y1-y0, cq.Vector(JACK_X, y0, JACK_Z), cq.Vector(0, 1, 0)))

def tool_jack():
    """Hoc tron cho vo phich tai nghe, tu ngoai toi JACK_FLOOR, co vat mep"""
    fl = cq.Solid.makeCone(D_JACK_OUT/2+CH, D_JACK_OUT/2, CH, cq.Vector(JACK_X, YO0, JACK_Z), cq.Vector(0, 1, 0))
    return ycyl(D_JACK_OUT, YO0-1, JACK_FLOOR).union(cq.Workplane(obj=fl)).union(ycyl(D_JACK_OUT+2*CH, YO0-1, YO0))

def j8_recess(z1):
    c = K["KEEP_wire_J8"]
    return bx(c[0], XI0+0.01, c[2]-FIT, c[3]+FIT, c[4]-FIT, z1)

LEFT_PORTS = ("ethernet", "usb3", "usb2")


# ===================== B. VO SAU =====================
def vo_sau():
    s = (soft_edge(rrect(XO0, XO1, YO0, YO1, R_OUT, Z_OUT, Z_HAT), "<Z", Z_OUT, 1)
         .cut(rrect(XI0, XI1, YI0, YI1, R_IN, Z_IN, Z_HAT+1)))
    p = PI["PI_pcb"]                                     # goc R4.5 lan vao hai goc tren cua Pi khi tha vao
    s = s.cut(bx(p[0]-0.25, p[1]+0.25, p[3]-5, p[3]+0.25, Z_IN, Z_HAT+1))

    # --- mep trai: ha dinh thanh cho dai luoi cua khung truoc, roi khoet 3 lo theo hinh cong
    s = s.cut(bx(XO0-1, 0.3, BAND_Y[0]-BAND_FIT, BAND_Y[1]+BAND_FIT, BAND_Z-BAND_FIT, Z_HAT+1).edges("|X and <Z").fillet(BAND_R+BAND_FIT))
    for n in LEFT_PORTS: s = s.cut(tool_left(n))
    s = s.cut(cq.Workplane("YZ", origin=(XO0-1, -69.5, -0.3)).circle(D_LED/2).extrude(XI0-XO0+1.5))
    # --- hom day J8, J9, J5 (con day 1.0); J3 khong cham thanh nen khong can hom
    s = s.cut(j8_recess(Z_HAT+1))
    c = K["KEEP_cable_J9"]; s = s.cut(bx(c[0], XI0+0.01, c[2]-FIT, c[3]+FIT, c[4]-FIT, Z_HAT+1))
    c = K["KEEP_cable_J5"]; s = s.cut(bx(c[0]-FIT, c[1]+FIT, YI1-0.01, c[3], c[4]-FIT, Z_HAT+1))

    # --- mep tren: ha thanh toi TB_Z cho dai luoi cua khung truoc, dap day phia trong, khoet nua duoi ba cong
    s = s.cut(bx(TB_X[0]-TB_FIT, TB_X[1]+TB_FIT, YI1-0.5, YO1+1, TB_Z, Z_HAT+1))
    s = s.union(bx(*TB_PAD_X, TB_IN_BACK, YI1+0.1, Z_IN-0.1, TB_Z))
    for a, b in TB_FINS: s = s.union(bx(a, b, TB_IN_BACK, YI1-TB_FIT, TB_Z-1, TB_PAD_TOP-0.5))
    s = s.cut(tool_top())
    s = s.cut(intake(False))

    # --- mep duoi: jack (vanh nua duoi, khe 6.0 ho len duong ghep), USB-C sac, LED sac
    yf = JACK_FLOOR+JACK_RIM
    s = s.union(bx(0.9, VP_X0-FIT, YI0-0.5, yf, JACK_Z-5.8, Z_HAT)).union(bx(VP_X0-FIT-0.1, 12.1, YI0-0.5, yf, VP_Z[1]+FIT, Z_HAT))
    s = s.union(bx(VP_X0-FIT-0.1, 9.2, YI0-0.5, -138.2, JACK_Z-5.8, VP_Z[1]+FIT+0.1)).union(bx(9.1, 12.1, YI0-0.5, -138.6, JACK_Z-5.8, VP_Z[1]+FIT+0.1))     # goc co vach pin: day 0.9
    s = s.cut(tool_jack()).cut(ycyl(D_JACK_IN, JACK_FLOOR-0.5, yf+0.5))
    s = s.cut(bx(JACK_X-D_JACK_IN/2, JACK_X+D_JACK_IN/2, JACK_FLOOR-0.5, yf+0.5, JACK_Z, Z_HAT+1))
    # vanh om USB-C sac: khoi lien thanh, ho phia tren cho board tha xuong. Chan vat 45 (cach mach bao ve pin 0.3) de in khong can support
    n = "usbc_charge"; o = PO[n]["connector_bbox"]
    w = J1_WEDGE; s = s.union(prism_yz([(YI0-0.1, J1_Z[1]), (J1_IN, J1_Z[1]), (J1_IN, J1_Z[0]+0.85), (J1_FLOOR, J1_Z[0]), (YI0+w, J1_Z[0]), (YI0, J1_Z[0]-w), (YI0-0.1, J1_Z[0]-w)], *J1_X))
    s = s.cut(tool_pocket(n, YO0, YI0))
    s = s.cut(tool_pocket(n, YO0, J1_FLOOR).intersect(bx(30, 56, YI0-0.5, J1_IN, J1_POCKET_Z, 5)))
    s = s.cut(tool_hug(n, J1_FLOOR-0.5, J1_IN+0.5))
    s = s.cut(bx(o[0]-GAP_PORT, o[1]+GAP_PORT, J1_FLOOR-0.5, J1_IN+0.5, (o[2]+o[3])/2, 1))
    s = s.cut(cq.Workplane("XZ", origin=(72, YI0+0.5, -0.3)).circle(D_LED/2).extrude(4))

    # --- mep phai: khe the microSD bo tron hai dau, hom mong tay hinh giot (tru + 2 chom cau)
    c = K["KEEP_microsd_card"]; h = c[5]-c[4]+2*FIT; zc = (c[4]+c[5])/2
    s = s.cut(cq.Workplane("YZ", origin=(XI1-0.5, (c[2]+c[3])/2, zc)).slot2D(c[3]-c[2]+0.9, h).extrude(4))
    ax = XO1-SD_GRIP+SD_R; y0, y1 = SD_FLAT
    grip = cq.Workplane(obj=cq.Solid.makeCylinder(SD_R, y1-y0, cq.Vector(ax, y0, zc), cq.Vector(0, 1, 0)))
    for y in SD_FLAT: grip = grip.union(cq.Workplane("XY").sphere(SD_R).translate((ax, y, zc)))
    s = s.cut(grip)
    zm = EXH_TOP-HEX_AF/math.sqrt(3)-(len(EXH_ROWS)-1)/2*(HEX_AF+HEX_RIB)*math.cos(math.pi/6)
    s = s.cut(hex_x(patch(((y0+y1)/2, zm), EXH_ROWS, HEX_AF, HEX_RIB), XI1-0.5, XO1+1, HEX_AF))
    for k in range(HOT_N): s = s.cut(slot_x(BTN["VOL_TRU"]+(k-(HOT_N-1)/2)*PITCH, *HOT_Z, XI1-0.5, XO1+1))
    # --- 3 nut: khe chu T ho len duong ghep
    for y in BTN.values():
        s = s.cut(bx(XI1-0.01, X_FLG, y-FLG_W/2-FIT, y+FLG_W/2+FIT, BTN_Z[0]-FIT, Z_HAT+1))
        s = s.cut(bx(X_FLG-0.01, XO1+1, y-BTN_W/2-FIT, y+BTN_W/2+FIT, BTN_Z[0]-FIT, Z_HAT+1))

    # --- nap lung: luoi quat phu + 4 lo vit, luoi loa + go dinh vi loa
    fx, fy = FAN_C
    s = s.cut(hex_z(patch(FAN_C, FAN_ROWS, HEX_AF, HEX_RIB), Z_OUT-1, Z_IN+1, HEX_AF))
    for k in range(SPK_N): s = s.cut(slot_z(SPK_C[0]-SPK_L/2, SPK_C[0]+SPK_L/2, SPK_C[1]+(k-(SPK_N-1)/2)*SPK_PITCH, Z_OUT-1, Z_IN+1))
    for i in (-1, 1):
        for j in (-1, 1): s = s.cut(csk_back((fx+i*FAN_PITCH/2, fy+j*FAN_PITCH/2), Z_IN+1))
    a0, a1, b0 = RIB_R[1]-0.4, SPK[1]+0.3, SPK[2]-0.3     # ben trai loa da co gan chan vach pin
    for q in ((a1, a1+1.4, b0-1.4, b0+6), (a1, a1+1.4, b0+18, b0+24), (a0, a0+5, b0-1.4, b0), (a1-5, a1+1.4, b0-1.4, b0)):
        s = s.union(bx(*q, Z_IN-0.5, Z_IN+4))
    s = s.union(bx(*RIB_R[:4], Z_IN-0.5, RIB_R[5]))       # gan chan chan vach phai

    # --- 4 u do Pi, cot (82,-133), 3 cot vach pin
    for p in PI_HOLES: s = s.union(cyl(*p, D_BOSS, Z_IN-0.5, Z_PI))
    for p in PI_HOLES: s = s.cut(csk_back(p, Z_PI+1))
    x, y = COLUMN
    s = (s.union(cyl(x, y, D_COLUMN, Z_IN-0.5, 0)).union(bx(x, XI1+0.5, y-0.8, y+0.8, Z_IN-0.5, -3))
         .union(bx(x-0.8, x+0.8, YI0-0.5, y, Z_IN-0.5, -3)))
    s = s.cut(cyl(x, y, D_INSERT, -L_INSERT-1.5, 1)).cut(cone(x, y, D_INSERT, -0.5, D_INSERT+0.8, 0))
    for p, dia in VP_POSTS:
        s = s.union(cyl(*p, dia, Z_IN-0.5, VP_Z[0])).cut(cyl(*p, D_M2_PILOT, VP_Z[0]-8, VP_Z[0]+1))

    # --- ngam: ranh o mep duoi va hai mep dai
    w = SNAP_W/2+0.3
    for x in SNAP_BOT_X:
        s = s.cut(prism_yz([(YI0+0.01, -4.5), (YI0-0.6, -4.0), (YI0-0.6, -3.1), (YI0+0.01, -2.5)], x-w, x+w))
    for sg, xi in ((-1, XI0), (1, XI1)):
        s = s.cut(bx(*sorted((xi-sg*0.01, xi+sg*1.05)), SNAP_SIDE_Y-w, SNAP_SIDE_Y+w, SNAP_Z0-0.3, Z_HAT+1))
        s = s.cut(prism_xz([(xi+sg, -4.4), (xi+sg*1.5, -4.0), (xi+sg*1.5, -3.1), (xi+sg, -2.6)], SNAP_SIDE_Y-w, SNAP_SIDE_Y+w))
    # --- khe nay mo vo
    s = s.cut(bx(26, 34, YO0-1, YO0+0.8, Z_HAT-1, Z_HAT+1))
    return s


# ===================== A. KHUNG TRUOC =====================
def khung_truoc():
    f = soft_front(rrect(XO0, XO1, YO0, YO1, R_OUT, Z_HAT, Z_FRONT), FR_C, FR_R)
    m = J["lcd"]["module"]; g = GAP_OPEN
    ol = [tuple(p) for p in J["keyboard"]["visible_outline"]]; yt = max(p[1] for p in ol)
    x0, x1 = min(p[0] for p in ol), max(p[0] for p in ol)
    # hai cua so, mep bo tron
    f = f.cut(rrect(m[0]-g, m[1]+g, m[2]-g, m[3]+g, R_WIN, Z_HAT-1, Z_FRONT+1))
    f = soft_front(f, WIN_C, WIN_R, (m[0]-1, m[1]+1, m[2]-g-.1, m[3]+1))
    f = f.cut(kb_window(Z_HAT-1, Z_FRONT+1))
    f = soft_front(f, WIN_C, WIN_R, (x0-1, x1+1, min(p[1] for p in ol)-1, yt+g+.1))
    # hoc giau ria duoi cua ban phim (vien rong + tai bat oc), mo ve phia board: in up mat khong can support
    rim = [tuple(p) for p in J["keyboard"]["outline"]]
    pk = (cq.Workplane("XY").polyline(rim).close().offset2D(RIM_GAP, "arc").extrude(RIM_ROOM+1).translate((0, 0, Z_HAT-1)))
    rx = [p[0] for p in rim if p[1] < -124.5]; ys = [q[1] for q in ol if q[0] < x0+.1 and q[1] < yt-1][0]
    f = f.cut(pk.intersect(bx(min(rx)-RIM_GAP, max(rx)+RIM_GAP, YI0, ys+0.2, Z_HAT-2, Z_FRONT)))
    ybar = (m[2]-g+0.01, yt+g-0.5)
    if CO_THANH_NGANG: f = f.cut(bx(*BAR_X, ybar[1], ybar[0], Z_HAT-1, BAR_Z0))
    else:              f = f.cut(bx(x0-g, x1+g, ybar[1], ybar[0], Z_HAT-1, Z_FRONT+1))
    # --- mep trai: MOT dai luoi lien, phang voi mat ngoai, cung dao khoet voi vo sau nen mep lo trung nhau
    top = Z_HAT+0.1                                       # duoi cho bat dau bo canh, de mat ngoai lien
    band = rrect(XO0, XO1, YO0, YO1, R_OUT, BAND_Z, top).intersect(bx(XO0-1, XI0, *BAND_Y, BAND_Z, top+1).edges("|X and <Z").fillet(BAND_R))
    band = band.cut(j8_recess(Z_HAT))
    for n in LEFT_PORTS: band = band.cut(tool_left(n))
    f = f.union(band)
    # --- mep trai xong; mep tren: dai luoi xuong toi giua ba cong, cung dao khoet voi vo sau
    z0 = TB_Z+TB_FIT
    tb = rrect(XO0, XO1, YO0, YO1, R_OUT, z0, top).intersect(bx(*TB_X, YI1, YO1+1, z0-1, top+1))
    tb = shadow(tb, ((TB_X[0]-0.1, YO1-0.01, z0-0.1), (TB_X[1]+0.1, YO1+0.01, Z_HAT)))
    h = YI1-TB_IN_FRONT
    tb = tb.union(prism_yz([(YI1+0.1, z0), (TB_IN_FRONT, z0), (TB_IN_FRONT, TB_PAD_TOP), (YI1+0.1, TB_PAD_TOP+h+0.1)], *TB_PAD_X))
    for a, b in TB_FINS: tb = tb.cut(bx(a-TB_FIT, b+TB_FIT, TB_IN_FRONT-1, YI1, z0-1, TB_PAD_TOP+h+1))
    tb = tb.cut(tool_top())
    c = K["KEEP_cable_J5"]                                # ranh cho day J5: dai xuong de khung lech ra 2.4 mm, truot vao o do cao TB_SLIDE
    e = c[4]-TB_SLIDE-0.1                                 # day ranh vat 45: in khong bi hut
    tb = tb.cut(prism_yz([(YI1-0.5, 0.2), (c[3], 0.2), (c[3], e), (c[3]-0.6, e-0.6), (YI1, e-0.6), (YI1, e), (YI1-0.5, e)], c[0]-FIT, c[1]+FIT))
    tb = tb.cut(intake(True))
    f = f.union(tb)
    # --- mep duoi: luoi khep nua tren vanh jack, khoet nong theo hoc jack va USB-C sac
    w = D_JACK_IN/2-0.12                                  # khe hai ben luoi jack: khit hon FIT de khong lo khe
    f = f.union(bx(JACK_X-w, JACK_X+w, JACK_FLOOR, JACK_FLOOR+JACK_RIM, JACK_TIP, top).cut(ycyl(D_JACK_IN, JACK_FLOOR-1, YI0+2)))
    f = f.cut(tool_jack()).cut(tool_pocket("usbc_charge", YO0, -137.2))
    # --- luoi khep khe nut bam
    for y in BTN.values():
        z = BTN_Z[1]+FIT
        f = f.union(bx(XI1-0.1, X_FLG-FIT+0.05, y-FLG_W/2, y+FLG_W/2, z, top))
        f = f.union(bx(XI1-0.1, XO1, y-BTN_W/2, y+BTN_W/2, z, top))
    # --- luoi dinh vi mep duoi (nam trong thanh duoi), chua cho jack, USB-C, LED
    ly0, ly1 = YI0+0.25, -137.4
    for x0, x1 in ((24, 35), (50.8, 55), (67, 70), (74, 78)):
        f = f.union(bx(x0, x1, ly0, ly1, -1.5, top))
    # --- ngam mep duoi va hai mep dai
    w = SNAP_W/2
    for x in SNAP_BOT_X:
        f = f.union(bx(x-w, x+w, ly0, ly1, SNAP_Z0, top))
        f = f.union(prism_yz([(ly0+0.2, SNAP_Z0), (ly0, SNAP_Z0), (YI0-0.4, -3.8), (YI0-0.4, -3.4), (ly0, -2.7), (ly0+0.2, -2.7)], x-w, x+w))
    for sg, xi in ((-1, XI0), (1, XI1)):
        a, b, t = xi-sg*0.05, xi+sg*0.9, xi+sg*1.4
        f = f.union(bx(*sorted((a, b)), SNAP_SIDE_Y-w, SNAP_SIDE_Y+w, SNAP_Z0, top))
        f = f.union(prism_xz([(b-sg*0.2, SNAP_Z0), (b, SNAP_Z0), (t, -3.85), (t, -3.4), (b, -2.8), (b-sg*0.2, -2.8)], SNAP_SIDE_Y-w, SNAP_SIDE_Y+w))
    # --- chot dinh vi, lo vit chim
    for p in PINS: f = f.union(cyl(*p, D_PIN, Z_HAT-L_PIN, top))
    for p in FRONT_SCREWS: f = f.cut(csk_front(p))
    return f


# ===================== C. VACH PIN =====================
def vach_pin():
    zb, zt = Z_IN+0.1, VP_Z[1]
    p = bx(VP_X0, VP_X1, VP_Y0, VP_Y1, *VP_Z)
    p = p.union(bx(VP_X0, VP_X0+VP_T, VP_Y0, VP_Y1, zb, zt)).union(bx(VP_X1-VP_TR, VP_X1, VP_Y0, VP_Y1, zb, zt))
    p = p.union(bx(VP_X0, VP_X1, VP_Y1-VP_T, VP_Y1, zb, zt)).edges("|Z and >Y").fillet(0.8)
    for c, dia in VP_POSTS:                               # tai bat vit nam tren dau cot
        d = 5.6 if dia > 4.2 else 5.0
        xw = VP_X0+0.5 if c[0] < VP_X0 else VP_X1-0.5
        p = p.union(bx(*sorted((c[0], xw)), c[1]-d/2, c[1]+d/2, *VP_Z)).union(cyl(*c, d, *VP_Z)).cut(cyl(*c, D_M2, -7, -3))
    # khoet cho than jack J11: bo han mat tren toi x 9.9, vach trai chi cao toi z -5.4
    j = J["partition_free_box_for_jack_J11"]
    p = p.cut(bx(j[0], j[1], VP_Y0-1, j[3], j[4], 1)).cut(bx(VP_X0+VP_T, j[1], VP_Y0-1, j[3], VP_Z[0]-0.05, 1))
    p = p.cut(bx(VP_X0-1, 12.3, VP_Y0-1, VP_Y0+0.6, zb-1, 0))        # ho 0.2 voi vanh jack
    # khuyet mep cho vanh om USB-C sac cua vo sau
    p = p.cut(bx(J1_X[0]-0.3, J1_X[1]+0.3, VP_Y0-1, J1_IN+0.3, zb-1, 1))
    # cua luon day pin + NTC o vach phai: ho xuong day va ra mep duoi
    p = p.cut(bx(VP_X1-VP_TR-0.1, VP_X1+0.1, VP_Y0-1, VP_DOOR_Y, zb-1, VP_DOOR_Z).edges("|X and >Y and >Z").fillet(2.0))
    # bo cac canh day (khong co canh sac quay vao pin / day)
    B = cq.selectors.BoxSelector
    p = p.edges(B((VP_X0-.05, VP_Y0-.05, zb-.05), (VP_X1+.05, VP_Y1+.05, zb+.05))).fillet(0.3)
    return p


# ===================== D. NUT BAM =====================
def nut_bam(ten):
    y, x0, xo = BTN[ten], X_SW+BTN_GAP, XO1+BTN_OUT
    w, f, x1, x2 = BTN_W/2, FLG_W/2, XI1+0.05, X_FLG-0.15
    b = (cq.Workplane("XY").polyline([(x0, y-1.5), (x1, y-1.5), (x1, y-f), (x2, y-f), (x2, y-w), (xo, y-w),
                                      (xo, y+w), (x2, y+w), (x2, y+f), (x1, y+f), (x1, y+1.5), (x0, y+1.5)]).close()
         .extrude(BTN_Z[1]-BTN_Z[0]).translate((0, 0, BTN_Z[0])).edges("|Z and >X").fillet(0.5))
    if ten == "NGUON":
        for d in (-1.2, 1.2):
            b = b.union(bx(xo-0.3, xo+RIDGE, y+d-0.5, y+d+0.5, *BTN_Z))
    return b


# ===================== E. TRU DO =====================
def tru_do(p):
    h = Z_PI+1.6                                          # mat truoc Pi = -15.45
    return (cyl(*p, 5.8, h, 0).union(cyl(*p, 2.5, -0.1, 1.4)).faces(">Z").chamfer(0.3)
            .cut(cyl(*p, D_INSERT, h-1, h+L_INSERT)).cut(cone(*p, D_INSERT+0.8, h, D_INSERT, h+0.5)))


# ===================== F. ONG GIO =====================
def ong_gio():
    t, (z0, z1), (x0, x1), xe = DUCT_T, DUCT_LID, DUCT_X, DUCT_XE; y0, y1, ye = DUCT_Y0, DUCT_Y1, DUCT_YE
    g = bx(x0, x1, y0, y1, z0, z1).union(bx(xe, x1, y1-0.1, -0.8, z0, z1)).union(bx(DUCT_XH, x1, ye, y0+0.1, z0, z1))      # nap
    g = g.union(bx(x0, x0+t, y0, -17.05, -5.45, z1)).union(bx(x0, x0+t, -17.1, y1, -12.45, z1))                       # man chan: dung tren mep khung quat, roi xuong gan de nhom
    g = g.union(bx(x0, xe+t, y1-t, y1, -12.6, z1)).union(bx(x0+t, 77.4, y1-t, y1, -14.9, -12.5)).union(bx(xe, xe+t, y1-t, -0.8, -11.9, z1))      # vach phia cong HDMI, USB-C
    g = g.union(bx(DUCT_XH, x1, ye, ye+t, -15.1, z1))                                                                    # vach kin tu header toi thanh may
    for x in DUCT_RIBS: g = g.union(bx(x-t/2, x+t/2, y0, y1, -5.1, z1))
    x, y = PI_HOLES[3]; ring = lambda top, xa: cyl(x, y, 5.8+2*0.15+2*t, -15.1, top).intersect(bx(xa, x1, ye-2, y+5, -16, 0))
    g = g.union(ring(z0+0.1, DUCT_XH)).union(ring(z1, 81.0)).union(bx(DUCT_XH, 82, -56.2, -55.5, z0, z1))      # om quanh tru do 82,-53, dinh chac vao nap
    g = g.intersect(bx(x0, x1, ye-2, -0.8, -16, 0).edges("|Z and >X and >Y").fillet(R_IN-0.4))                              # goc theo goc trong cua vo
    g = g.cut(cyl(x, y, 5.8+2*0.15, -16, 0)).cut(cyl(82, -4, 4.5+0.5, -16, 0))
    return g

# ===================== OC VIT (chi de xem / kiem tra) =====================
def oc_vit():
    out = {}
    def screw(x, y, z, L, sg):                            # sg=-1: tu mat truoc; +1: tu lung
        s = cyl(x, y, 2.5, *sorted((z, z+sg*L)))
        return s.union(cone(x, y, 5.0, z, 2.5, z+1.25) if sg > 0 else cone(x, y, 2.5, z-1.25, 5.0, z))
    for p, L in zip(FRONT_SCREWS, (8, 8, 6, 10)): out["vit_truoc_%g_%g" % (p[0], -p[1])] = screw(*p, Z_FRONT, L, -1)
    for p in PI_HOLES: out["vit_lung_%g_%g" % (p[0], -p[1])] = screw(*p, Z_OUT, 10, 1)
    for p in PI_HOLES[:2]:
        out["tru_ren_%g_%g" % (p[0], -p[1])] = cyl(*p, 4.5, -15.45, 0).cut(cyl(*p, 2.5, -15.45, 0))
    for i, (p, _) in enumerate(VP_POSTS):                 # vit M2x6 dau tron (O4 cao 1.7) giu vach pin
        out["vit_M2_%d" % (i+1)] = cyl(*p, 2.0, VP_Z[1]-6, VP_Z[1]).union(cyl(*p, 4.0, VP_Z[1], VP_Z[1]+1.7))
    x, y = FRONT_SCREWS[2]
    out["dai_oc_4_112"] = cq.Workplane("XY").polygon(6, 5.77).circle(1.25).extrude(2).translate((x, y, -2))
    return out


# ===================== XUAT FILE =====================
def build():
    d = {"khung_truoc": khung_truoc(), "vo_sau": vo_sau(), "vach_pin": vach_pin()}
    for n in BTN: d["nut_"+n] = nut_bam(n)
    for i, p in enumerate(PI_HOLES[2:]): d["tru_do_%d" % (i+1)] = tru_do(p)
    d["ong_gio"] = ong_gio()
    return {k: v.combine().val() if hasattr(v.val(), "Solids") else v.val() for k, v in d.items()}

COL = {"khung_truoc": (.93, .55, .22), "vo_sau": (.96, .76, .52), "vach_pin": (.80, .40, .20), "nut": (.20, .55, .85), 
       "tru_do": (.55, .35, .75), "ong_gio": (.35, .72, .78), "vit": (.55, .57, .6), "tru_ren": (.93, .93, .9), "dai": (.55, .57, .6),
       "HAT": (.10, .40, .24), "PI": (.60, .64, .70), "BAT": (.95, .78, .22), "LCD": (.13, .15, .2), "LCD_active_area": (.27, .5, .83), "KEYBOARD": (.25, .24, .28), "KEYBOARD_rim": (.55, .56, .62)}
def color(n):
    return COL[max((k for k in COL if n.startswith(k)), key=len)]

def flip(s): return s.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), 180)
def turn(s, a): return s.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), a)
def biggest(s): return max(s.Solids(), key=lambda q: q.Volume())
def to_bed(s):
    b = s.BoundingBox(); return s.translate(cq.Vector(-(b.xmin+b.xmax)/2, -(b.ymin+b.ymax)/2, -b.zmin))

def export(d, out="."):
    os.makedirs(out, exist_ok=True)
    comp = lambda pre: cq.Compound.makeCompound([s for n, s in d.items() if n.startswith(pre)])
    parts = {"khung_truoc": to_bed(flip(d["khung_truoc"])), "vo_sau": to_bed(d["vo_sau"]),
             "vach_pin": to_bed(flip(d["vach_pin"])), "nut_bam": to_bed(comp("nut_")),
             "tru_do": to_bed(comp("tru_do")), "ong_gio": to_bed(flip(d["ong_gio"]))}
    # dai do lien ban in cho go vach trai cua vach pin (go nay cach ban 0.9): cao 0.7, cach go 0.2, in xong be bo
    v = flip(d["vach_pin"]).BoundingBox(); j = J["partition_free_box_for_jack_J11"]
    strip = flip(bx(VP_X0, VP_X0+VP_T, VP_Y0+0.8, j[3]-0.4, VP_Z[1]-0.7, VP_Z[1]).val())
    stl_only = {"vach_pin": cq.Compound.makeCompound([q.moved(cq.Location(cq.Vector(-(v.xmin+v.xmax)/2, -(v.ymin+v.ymax)/2, -v.zmin))) for q in (*flip(d["vach_pin"]).Solids(), *strip.Solids())])}
    # mau in thu cong: cat tu chi tiet that
    W = lambda s: cq.Workplane(obj=s)
    parts["thu_cong_trai_vo_sau"] = to_bed(biggest(W(d["vo_sau"]).intersect(bx(XO0-1, 8, -58.5, YO1+1, Z_OUT-1, Z_HAT+1)).val()))
    parts["thu_cong_trai_khung"] = to_bed(flip(biggest(W(d["khung_truoc"]).intersect(bx(XO0-1, 4.5, -58.5, YO1+1, -10, Z_FRONT+1)).val())))
    parts["thu_cong_tren_vo_sau"] = to_bed(biggest(W(d["vo_sau"]).intersect(bx(36, 90, -8, YO1+1, Z_OUT-1, Z_HAT+1)).val()))
    parts["thu_cong_tren_khung"] = to_bed(flip(biggest(W(d["khung_truoc"]).intersect(bx(36, 90, -8, YO1+1, Z_OUT-1, Z_FRONT+1)).val())))
    parts["thu_ban_phim"] = to_bed(flip(biggest(W(d["khung_truoc"]).intersect(bx(4.5, 81.5, -136.9, -87.9, Z_HAT, Z_FRONT+1)).val())))
    for n, s in parts.items():
        cq.exporters.export(cq.Workplane(obj=s), f"{out}/{n}.step")
        cq.exporters.export(cq.Workplane(obj=stl_only.get(n, s)), f"{out}/{n}.stl", tolerance=0.02, angularTolerance=0.15)
    a = cq.Assembly(name="lap_rap_day_du")
    allp = dict(d); allp.update({n: s.val() for n, s in oc_vit().items()})
    try:
        from doc_step import read_named
        STEP_ALL = read_named(os.path.join(HERE, "cyberhat_lap_rap.step")); allp.update({n: s for n, s in STEP_ALL.items() if not n.startswith("KEEP")})
    except Exception as e: STEP_ALL = {}; print("Khong doc duoc cyberhat_lap_rap.step:", e)
    # luoi tam giac cua moi khoi tai vi tri lap, cho kiem_tra.py va hinh_anh.py
    import numpy as np
    Z = {}
    for n, s in list(allp.items())+[(k, q) for k, q in STEP_ALL.items() if k.startswith("KEEP")]:
        for i, b in enumerate(s.Solids()):
            V, F = b.tessellate(0.01, 0.1); Z["%s|%d|V" % (n, i)] = np.array([q.toTuple() for q in V]); Z["%s|%d|F" % (n, i)] = np.array(F)
    np.savez_compressed(f"{out}/khoi.npz", parts=np.array(list(d)), **Z)
    for n, s in allp.items(): a.add(s, name=n, color=cq.Color(*color(n)))
    a.export(f"{out}/lap_rap_day_du.step")
    return parts

if __name__ == "__main__":
    d = build()
    for n, p in export(d, os.path.join(HERE, "xuat")).items():
        b = p.BoundingBox(); print(f"{n:<14} khoi={len(p.Solids())} hop le={p.isValid()}  ban in {b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f}")

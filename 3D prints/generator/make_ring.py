"""Ringakselerator: 3D-printbare deler.

Koordinater for et rett stykke: x langs banen (kjoreretning +x),
y radialt (positiv utover), z opp fra plata. Ringsegmentene lages rett
og bøyes etterpå med theta = x/R, slik at senterlinjen blir en eksakt sirkel.
"""
import math, os
import numpy as np
import manifold3d as m3
import trimesh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)

# ---------------- hovedmål (mm) ----------------
R = 250.0                    # senterlinje for slangen
N_SEG = 8
L_SEG = 2 * math.pi * R / N_SEG   # 196.35 mm per segment
H = 22.0                     # slangesenter over plata
HOSE_OD = 18.0
G_R = 9.1                    # spor-radius (slange OD 18 + klaring)
LIP_W = 8.3                  # halv åpning i toppen (16,6 mm) -> slangen klikkes ned
BASE_T = 4.0
BASE_HW = 21.0               # base halv bredde -> r 229..271
RIDGE_HW = 12.0
LIP_Z = H + math.sqrt(G_R**2 - LIP_W**2)   # 25.73
BOB_LEN = 24.0
GAP_HALF = BOB_LEN / 2 + 0.3               # 12.3
BOB_PRINT_LEN = 23.2         # passer også i versjon 1-segmentene (trangere på innsiden)
TOWER_HL = 6.0               # IR-tårn halv lengde langs banen
TOWER_HW = 21.0
TOWER_TOP = H + 7.0
LED_D = 5.2
LED_CB = 6.1
SLIT_W = 1.5                 # blender langs banen -> skarp flanke
SLIT_H = 4.0
PIN_D = 1.9                  # 1,75 mm filament som styrepinne
PIN_DEPTH = 8.0
SCREW_D = 3.6
CSK_D = 7.2
# sommerfuglkile over hver skjøt (holder segmentene sammen i planet)
KEY_A = 9.0                  # halv lengde (9 mm inn i hvert segment)
KEY_HW = 3.2                 # halv bredde i endene
KEY_NECK = 1.8               # halv bredde i midten (ved skjøten)
KEY_T = 2.4                  # tykkelse på kilen
KEY_POCKET = 2.6             # dybde i basen (basen er 4 mm)
KEY_CLR = 0.15               # klaring per side
KEY_Y = 16.5                 # midt på basen utenfor ryggen (12..21)

def bowtie_cs(clr=0.0):
    pts = [(-KEY_A, -KEY_HW), (0, -KEY_NECK), (KEY_A, -KEY_HW),
           (KEY_A, KEY_HW), (0, KEY_NECK), (-KEY_A, KEY_HW)]
    cs = m3.CrossSection([pts])
    if clr:
        cs = cs.offset(clr, m3.JoinType.Miter)
    return cs

def box(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def cyl_x(r, x0, x1, y, z, seg=64):
    c = m3.Manifold.cylinder(x1 - x0, r, r, seg)          # langs z
    c = c.rotate([0, 90, 0])                               # langs +x
    return c.translate([x0, y, z])

def cyl_y(r, y0, y1, x, z, seg=48):
    c = m3.Manifold.cylinder(y1 - y0, r, r, seg)
    c = c.rotate([-90, 0, 0])                              # langs +y
    return c.translate([x, y0, z])

def cyl_z(r, z0, z1, x, y, seg=32, r2=None):
    c = m3.Manifold.cylinder(z1 - z0, r, r if r2 is None else r2, seg)
    return c.translate([x, y, z0])

def comp(man, xc):
    """Forhåndsstrekk et lokalt kutt langs x slik at det får riktig mål etter bøyingen.
    Bøyingen skalerer x med (R - y)/R, så vi skalerer med R/(R - y) rundt xc."""
    def f(p):
        x, y, z = p[0], p[1], p[2]
        return [xc + (x - xc) * R / (R - y), y, z]
    return man.warp(f)

def hose_channel(x0, x1):
    """Fjern sporet og åpningen over det."""
    ch = cyl_x(G_R, x0 - 1, x1 + 1, 0, H, 96)
    ch += box(x0 - 1, x1 + 1, -LIP_W, LIP_W, H, H + 30)
    return ch

def gate(xc, bent=True):
    """IR-tårn med LED-hull, blender og spor for slangen."""
    t = box(xc - TOWER_HL, xc + TOWER_HL, -TOWER_HW, TOWER_HW, BASE_T - 0.01, TOWER_TOP)
    cut = cyl_x(G_R, xc - TOWER_HL - 1, xc + TOWER_HL + 1, 0, H, 96)
    cut += box(xc - TOWER_HL - 1, xc + TOWER_HL + 1, -LIP_W, LIP_W, H, LIP_Z + 0.01)
    cut += box(xc - TOWER_HL - 1, xc + TOWER_HL + 1, -9.6, 9.6, LIP_Z, TOWER_TOP + 1)
    for s in (-1, 1):
        y_out, y_in = s * (TOWER_HW + 1), s * 11.0
        a, b = sorted((y_in, y_out))
        cut += cyl_y(LED_D / 2, a, b, xc, H)
        a2, b2 = sorted((s * (TOWER_HW - 1.2), s * (TOWER_HW + 1)))
        cut += cyl_y(LED_CB / 2, a2, b2, xc, H)
        a3, b3 = sorted((s * 8.0, s * 11.5))
        cut += box(xc - SLIT_W / 2, xc + SLIT_W / 2, a3, b3, H - SLIT_H / 2, H + SLIT_H / 2)
    return t, (comp(cut, xc) if bent else cut)

def track(x0, x1, coil_xs, gate_xs, screw_xs, pins=True, bent=True):
    C = (lambda m, xc: comp(m, xc)) if bent else (lambda m, xc: m)
    base = box(x0, x1, -BASE_HW, BASE_HW, 0, BASE_T)
    ridge = box(x0, x1, -RIDGE_HW, RIDGE_HW, BASE_T - 0.01, LIP_Z)
    ridge -= hose_channel(x0, x1)
    for xc in coil_xs:                      # luke til spolekroppen
        ridge -= C(box(xc - GAP_HALF, xc + GAP_HALF, -30, 30, BASE_T, 60), xc)
    body = base + ridge
    cut = None
    def add(c):
        nonlocal cut
        cut = c if cut is None else cut + c
    for xg in gate_xs:
        t, gc = gate(xg, bent)
        body += t
        add(gc)                      # hull og blender kuttes gjennom hele kroppen
    for xs in screw_xs:
        for ys in (-16.0, 16.0):
            add(C(cyl_z(SCREW_D / 2, -1, BASE_T + 1, xs, ys), xs))
            add(C(cyl_z(SCREW_D / 2, BASE_T - 1.8, BASE_T + 0.01, xs, ys, r2=CSK_D / 2), xs))
    if pins:
        for xe, sgn in ((x0, 1), (x1, -1)):
            a, b = sorted((xe - 0.5 * sgn, xe + PIN_DEPTH * sgn))
            for (yp, zp) in ((-16.0, 2.0), (16.0, 2.0), (0.0, 8.5)):   # samme som versjon 1
                add(cyl_x(PIN_D / 2, a, b, yp, zp, 24))
    return body - cut

def bend(man):
    """Bøy rett stykke til bue: x -> vinkel, y -> radius."""
    man = man.refine_to_length(2.0)
    def f(p):
        x, y, z = p[0], p[1], p[2]
        th = x / R
        r = R - y   # y positiv innover, holder flatene riktig orientert
        return [r * math.cos(th), r * math.sin(th), z]
    return man.warp(f)

def to_trimesh(man):
    mesh = man.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    f = np.asarray(mesh.tri_verts)
    return trimesh.Trimesh(vertices=v, faces=f, process=True)

def save(man, name):
    tm = to_trimesh(man)
    tm.export(os.path.join(OUT, name))
    return tm

def place_on_bed(tm):
    """Flytt buen så den ligger sentrert ved origo for printing."""
    b = tm.bounds
    tm = tm.copy()
    tm.apply_translation([-(b[0][0] + b[1][0]) / 2, -(b[0][1] + b[1][1]) / 2, -b[0][2]])
    return tm

# ---------------- ringsegmenter ----------------
half = L_SEG / 2
screws = (-60.0, 60.0)
std = bend(track(-half, half, [0.0], [-30.0], screws))
maal = bend(track(-half, half, [0.0], [-80.0, -30.0], screws))

info = {}
for man, name in ((std, "ringsegment_standard.stl"), (maal, "ringsegment_maaling.stl")):
    tm = place_on_bed(to_trimesh(man))
    tm.export(os.path.join(OUT, name))
    info[name] = (tm.extents.round(1), tm.is_watertight, round(tm.volume / 1000, 1))

# ---------------- rett prototypedel ----------------
proto = track(-105.0, 105.0, [0.0], [-80.0, -30.0, 40.0, 90.0], (-60.0, 60.0, -100.0, 100.0), pins=False, bent=False)
tm = save(proto, "prototype_rett_210mm.stl")
info["prototype_rett_210mm.stl"] = (tm.extents.round(1), tm.is_watertight, round(tm.volume / 1000, 1))

# ---------------- spolekropp ----------------
ID, OD_CORE, FL_OD, FL_T = 18.8, 21.2, 32.0, 2.0
BL = BOB_PRINT_LEN
bob = m3.Manifold.cylinder(BL, OD_CORE / 2, OD_CORE / 2, 96)
bob += m3.Manifold.cylinder(FL_T, FL_OD / 2, FL_OD / 2, 96)
bob += m3.Manifold.cylinder(FL_T, FL_OD / 2, FL_OD / 2, 96).translate([0, 0, BL - FL_T])
bob -= m3.Manifold.cylinder(BL + 2, ID / 2, ID / 2, 96).translate([0, 0, -1])
for z0 in (-1, BL - FL_T - 0.01):           # spor for trådendene
    bob -= box(OD_CORE / 2 - 0.3, FL_OD / 2 + 1, -0.9, 0.9, z0, z0 + FL_T + 1.01)
tm = save(bob, "spolekropp.stl")
info["spolekropp.stl"] = (tm.extents.round(1), tm.is_watertight, round(tm.volume / 1000, 1))

# ---------------- printplate spolekropper ----------------
bob_tm = trimesh.load(os.path.join(OUT, "spolekropp.stl"))
bp = []
for i in range(3):
    for j in range(3):
        b2 = bob_tm.copy(); b2.apply_translation([(i - 1) * 40.0, (j - 1) * 40.0, 0]); bp.append(b2)
bp = trimesh.util.concatenate(bp)
bp.export(os.path.join(OUT, "batch_spolekropper_9stk.stl"))
info["batch_spolekropper_9stk.stl"] = (bp.extents.round(1), True, 9)

for k, v in info.items():
    print(k, "mål (mm):", v[0], "tett:", v[1], "volum cm3:", v[2])
print("L_SEG", round(L_SEG, 2), "LIP_Z", round(LIP_Z, 2))

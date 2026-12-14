# Generates docs/reference/romi-top-plate-v2-template.pdf.
# Usage: python3 scripts/top_plate_v2_template.py docs/reference/romi-scale-top-down.pdf OUT.pdf /tmp/overlay.pdf
import sys, math
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, white, black
from pypdf import PdfReader, PdfWriter, Transformation
pololu, dst, ovl = sys.argv[1:4]
K = 283.46/100.0                 # pt per mm
H = 595.0
CX, CY = 366.8, 595.0-279.96     # chassis centre, PDF coords (y up)
def P(x, y): return CX + x*K, CY + y*K      # mm from chassis centre, +y = front
red = Color(0.8, 0, 0); blue = Color(0, 0.25, 0.75)

# geometry (mm)
W = 56.0; HW = W/2               # plate = Pi width
YF, YR = 75.0, -75.0             # ends: corners (x=+-28) stay inside the chassis rim (rim at ~+-75.7 there)
LID = 55.6; LH = 21.5            # lidar body, half of 43 mm hole square
PI_R, PI_F = -29.3, -29.3 + 58.0  # Pi holes: rear pair on the chassis grid row 29.3 mm behind the axle (photo of the underside), front pair 58 mm ahead
LY = -44.5                       # lidar centre: as far back as it goes while its front holes stay clear of the Pi rear holes
LFRONT = LY + LID/2
CAM_LINE = LFRONT - 5.0          # camera base rear edge: up to 5 mm under the lidar
PIX = 24.5                       # Pi holes: 49 mm across (56 - 2 x 3.5)

c = canvas.Canvas(ovl, pagesize=(842, 595))
# fade the Pololu drawing
c.setFillColor(Color(1, 1, 1, alpha=0.6)); c.rect(0, 0, 842, 595, stroke=0, fill=1)
# header
c.setFillColor(black)
c.setFont('Helvetica-Bold', 10); c.drawString(30, H-16, 'Top plate v2 (acrylic rectangle) - cut and drill template on the Romi chassis')
c.setFont('Helvetica', 7)
c.drawString(30, H-27, 'Black: cut line. Red: holes to drill (centre-punch the dot). Blue: camera position, hole marked from the camera itself (notes).')
c.drawString(30, H-36, "A4 landscape, print at 100 % / actual size (no 'fit to page'); check the 100 mm bar. Grey: Pololu Romi chassis (c) Pololu.")
x0 = 520; c.setLineWidth(1); c.line(x0, H-26, x0+100*K, H-26); c.line(x0, H-30, x0, H-22); c.line(x0+100*K, H-30, x0+100*K, H-22)
c.drawCentredString(x0+50*K, H-21, '100 mm - measure after printing')

# plate outline
c.setStrokeColor(black); c.setLineWidth(1.2)
a, b = P(-HW, YR); c.rect(a, b, W*K, (YF-YR)*K)
c.setFont('Helvetica', 7.5); c.setFillColor(black)
xa, ya = P(-HW, YR); xb, _ = P(HW, YR)
c.setLineWidth(0.3); yd = ya - 5*K
c.line(xa, yd, xb, yd); c.line(xa, yd-3, xa, yd+3); c.line(xb, yd-3, xb, yd+3)
c.drawCentredString((xa+xb)/2, yd-8, '56.0 mm (= Raspberry Pi width)')
xr, yb = P(HW, YR); _, yt = P(HW, YF); xd = xr + 6*K
c.line(xd, yb, xd, yt); c.line(xd-3, yb, xd+3, yb); c.line(xd-3, yt, xd+3, yt)
c.saveState(); c.translate(xd+3, (yb+yt)/2); c.rotate(90); c.drawCentredString(0, -8, '150.0 mm'); c.restoreState()
c.setFont('Helvetica-Bold', 8)
x, y = P(-HW-3, YF - 4); c.drawRightString(x, y, 'FRONT')
x, y = P(-HW-3, YR + 2); c.drawRightString(x, y, 'REAR (caster)')
# axle line
c.setStrokeColor(Color(0.4, 0.4, 0.4)); c.setLineWidth(0.3); c.setDash([6, 2, 1, 2])
xa, ya = P(-70, 0); xb, _ = P(70, 0); c.line(xa, ya, xb, ya); c.setDash()
c.setFillColor(Color(0.3, 0.3, 0.3)); c.setFont('Helvetica', 6.5); c.drawRightString(P(-70,0)[0]-2, ya-2, 'wheel axle')

def hole(x, y, d):
    r = d/2*K; c.setStrokeColor(red); c.setFillColor(red)
    c.setLineWidth(0.5); c.circle(x, y, r)
    c.setLineWidth(0.25); L = r + 3*K
    c.line(x-L, y, x+L, y); c.line(x, y-L, x, y+L)
    c.circle(x, y, 0.35, fill=1, stroke=0)
# lidar
for sx in (-1, 1):
    for sy in (-1, 1):
        hole(*P(sx*LH, LY+sy*LH), 2.7)
c.setStrokeColor(red); c.setLineWidth(0.4); c.setDash(3, 2)
a, b = P(-LID/2, LY-LID/2); c.rect(a, b, LID*K, LID*K); c.setDash()
c.setFillColor(red); c.setFont('Helvetica-Bold', 7)
x, y = P(0, LY+2); c.drawCentredString(x, y, 'LIDAR 4x 2.7 mm (M2.5)')
c.setFont('Helvetica', 6)
x, y = P(0, LY-2.5); c.drawCentredString(x, y, '43 x 43 mm square')
# camera base line
c.setStrokeColor(blue); c.setFillColor(blue); c.setLineWidth(0.6)
xa, ya = P(-HW-4, CAM_LINE); xb, _ = P(HW+4, CAM_LINE); c.line(xa, ya, xb, ya)
c.setLineWidth(0.3); c.setDash(2, 2)
xa2, ya2 = P(-HW-4, LFRONT); xb2, _ = P(HW+4, LFRONT); c.line(xa2, ya2, xb2, ya2); c.setDash()
c.setFont('Helvetica', 6.5)
c.drawRightString(xa-2, ya-2, 'camera base rear edge, 5 mm under the lidar')
c.drawRightString(xa2-2, ya2-2, 'lidar front edge (0 mm overlap)')
c.setFont('Helvetica-Bold', 7)
x, y = P(0, CAM_LINE + 18); c.drawCentredString(x, y, 'CAMERA (C920s)')
c.setFont('Helvetica', 6.2)
x, y = P(0, CAM_LINE + 14.5); c.drawCentredString(x, y, 'base rear edge between')
x, y = P(0, CAM_LINE + 11.5); c.drawCentredString(x, y, 'the two blue lines;')
x, y = P(0, CAM_LINE + 8.5); c.drawCentredString(x, y, '6.5 mm hole under its')
x, y = P(0, CAM_LINE + 5.5); c.drawCentredString(x, y, '1/4"-20 thread, centreline')
c.setLineWidth(0.25); x, y = P(0, CAM_LINE); c.line(x, y, x, y+3*K)
# Pi holes
for sx in (-1, 1):
    for py in (PI_R, PI_F):
        hole(*P(sx*PIX, py), 2.7)
c.setFillColor(red); c.setFont('Helvetica-Bold', 6.5)
x, y = P(0, PI_F + 1.5); c.drawCentredString(x, y, 'Pi front holes 2.7 mm')
x, y = P(0, PI_R - 4.0); c.drawCentredString(x, y, 'Pi rear holes 2.7 mm')
c.setFont('Helvetica', 6)
x, y = P(0, PI_F - 2.5); c.drawCentredString(x, y, '49 mm across, 58 mm front-back')
# dimensions: rear Pi holes and lidar holes from the axle
c.setStrokeColor(red); c.setLineWidth(0.3)
def vdim(xmm, y1, y2, label, side=-1):
    x, a_ = P(xmm, y1); _, b_ = P(xmm, y2)
    c.line(x, a_, x, b_); c.line(x-3, a_, x+3, a_); c.line(x-3, b_, x+3, b_)
    c.saveState(); c.translate(x + (-3 if side < 0 else 8), (a_+b_)/2); c.rotate(90); c.drawCentredString(0, 0, label); c.restoreState()
c.setFont('Helvetica', 6)
vdim(-HW-13, 0, PI_F, '28.7', -1)
vdim(-HW-13, 0, PI_R, '29.3', -1)
vdim(-HW-21, 0, LY+LH, '23.0', -1)
vdim(-HW-21, LY+LH, LY-LH, '43.0', -1)
# notes
notes = [
 ('b', 'Order of work'),
 ('', '1. Cut the rectangle 56.0 x 150.0 mm.'),
 ('', '2. Drill the red holes, all 2.7 mm:'),
 ('', '   4 for the Pi, 4 for the lidar.'),
 ('b', 'Raspberry Pi holes'),
 ('', 'Rear pair: on the screws in the 4-cell'),
 ('', 'battery box (chassis hole row 29.3 mm'),
 ('', 'behind the axle). Front pair 58 mm ahead.'),
 ('', 'Check: lay the plate on the Pi before'),
 ('', 'drilling, the holes must match.'),
 ('b', 'Lidar'),
 ('', 'Moved 2.7 mm forward from the rear edge'),
 ('', 'so its front holes stay 7 mm away from'),
 ('', 'the Pi rear holes (screw head vs standoff).'),
 ('b', 'Camera hole'),
 ('', '3. Stand the camera on the plate, clip'),
 ('', '   folded, base rear edge between the'),
 ('', '   two blue lines, on the centreline.'),
 ('', '4. From below, through the acrylic, mark'),
 ('', '   its 1/4"-20 thread; drill 6.5 mm.'),
 ('', '   Screw from below: the Pi standoffs must'),
 ('', '   be taller than the screw head.'),
 ('b', 'Centre of gravity (plate payload)'),
 ('', 'Lidar 110 g, camera 162 g, plate ~30 g:'),
 ('', '~20 mm behind the wheel axle'),
 ('', '(rear caster 64 mm behind the axle).'),
 ('b', 'Lidar standoffs'),
 ('', 'Scan plane above the camera top'),
 ('', '(43 mm with clip) - measure.'),
]
y = H - 60
for kind, t in notes:
    if kind == 'b':
        y -= 4; c.setFont('Helvetica-Bold', 7.2)
    else: c.setFont('Helvetica', 6.9)
    c.setFillColor(black); c.drawString(697, y, t); y -= 9.2
c.save()

# compose: Pololu drawing (translated to the same place as in v1), then overlay
w = PdfWriter()
page = w.add_blank_page(842, 595)
src = PdfReader(pololu).pages[0]
page.merge_transformed_page(src, Transformation().translate(29.495, -9.0))
page.merge_page(PdfReader(ovl).pages[0])
w.write(dst)

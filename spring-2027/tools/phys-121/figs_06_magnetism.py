import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f
def dot(f, x, y, r=11, c=INK, lab=None): f.circle(x, y, r, c, 2.2, "#fff"); f.circle(x, y, 3, c, 1, c); return f
def cross(f, x, y, r=11, c=INK): f.circle(x, y, r, c, 2.2, "#fff"); k = r*.6; f.line(x-k, y-k, x+k, y+k, c, 2.2); f.line(x-k, y+k, x+k, y-k, c, 2.2); return f

f = new("charge-circle", 480, 290, "Charge circling in a magnetic field", "With the field into the page a positive charge circles counter-clockwise. The force always points to the centre.")
f.crosses(40, 30, 440, 270, 48); cx, cy, R = 230, 148, 92; f.circle(cx, cy, R, INK, 2.4, "none", "7 5")
for a in (20, 140, 260):
    b = math.radians(a); x, y = cx+R*math.cos(b), cy-R*math.sin(b); f.charge(x, y, "+", 13); f.arrow(x-16*math.sin(b), y-16*math.cos(b), x-62*math.sin(b), y-62*math.cos(b), BLUE, 3); f.arrow(x-16*math.cos(b), y+16*math.sin(b), x-54*math.cos(b), y+54*math.sin(b), RED, 3)
f.rect(300, 40, 26, 24, "#fff", 0, "#fff"); f.t(312, 60, "v", 19, BLUE); f.t(292, 144, "F", 19, RED); f.rect(392, 226, 74, 26, "#fff", 0, "#fff"); f.t(428, 246, "B (into)", 16, GREEN)

f = new("mass-spectrometer", 480, 290, "Velocity selector and mass spectrometer", "Crossed fields let only one speed through. In the second region the ions turn in half circles whose diameter depends on mass.")
f.rect(30, 212, 110, 8, RED, 1.6, PINK); f.rect(30, 268, 110, 8, BLUE, 1.6, SKY); f.t(85, 205, "selector: E and B", 15); f.line(190, 20, 190, 230, INK, 4); f.line(190, 256, 190, 284, INK, 4)
f.crosses(214, 34, 454, 270, 40); f.ray([(14, 244), (190, 244)], INK)
for r, c, l in ((62, RED, "m_1"), (92, BLUE, "m_2")):
    f.poly([(190+r*math.sin(math.pi*i/40), 244-r+r*math.cos(math.pi*i/40)) for i in range(41)], c, 2.8); f.circle(190, 244-2*r, 5, c, 1, c); f.t(176, 244-2*r+6, l, 17, c, "end")
for x in (60, 85, 110): f.arrow(x, 222, x, 264, GREEN, 1.4, s=8)

f = new("wire-force", 480, 230, "Force on a current-carrying wire", "A wire carrying current to the right in a field into the page is pushed upward.")
f.crosses(50, 30, 440, 210, 45); f.rect(30, 112, 420, 12, INK, 2, "#e5e7eb"); f.arrow(150, 118, 330, 118, RED, 3.4); f.arrow(240, 108, 240, 46, BLUE, 3.4); f.rect(338, 130, 22, 24, "#fff", 0, "#fff"); f.t(349, 148, "I", 19, RED); f.rect(250, 48, 24, 24, "#fff", 0, "#fff"); f.t(262, 66, "F", 19, BLUE); f.rect(386, 180, 66, 26, "#fff", 0, "#fff"); f.t(420, 199, "B (into)", 16, GREEN)

f = new("loop-torque", 480, 250, "Torque on a current loop seen from the side", "Current comes out of the page on one side of the loop and goes in on the other. The two forces turn the loop so that its magnetic moment lines up with the field.")
for y in (22, 228): f.arrow(20, y, 460, y, GREEN, 1.8)
f.t(446, 48, "B", 19, GREEN, b=True); a = math.radians(35); L = 78; x1, y1, x2, y2 = 230-L*math.sin(a), 125-L*math.cos(a), 230+L*math.sin(a), 125+L*math.cos(a); f.line(x1, y1, x2, y2, INK, 5); 
dot(f, x1, y1, 12); cross(f, x2, y2, 12); f.arrow(230, 125, 230+88*math.cos(a), 125-88*math.sin(a), RED, 3.4); f.t(230+100*math.cos(a), 118-100*math.sin(a), "μ", 20, RED, b=True); f.line(230, 125, 340, 125, GREY, 1.5, "5 5"); f.arc(230, 125, 44, 0, 35, INK, 1.6); f.t(288, 117, "θ", 18)
f.arrow(x1, y1-14, x1, y1-44, BLUE, 3); f.t(x1-18, y1-24, "F", 18, BLUE); f.arrow(x2, y2+14, x2, y2+42, BLUE, 3); f.t(x2+18, y2+36, "F", 18, BLUE)

f = new("hall-effect", 480, 250, "Hall effect in a metal strip", "Electrons drifting left in a field into the page are pushed to one edge. The other edge becomes positive, and a voltage appears across the strip.")
f.rect(60, 70, 340, 110, INK, 2, "#f3f4f6"); f.crosses(95, 98, 385, 160, 56)
f.arrow(120, 40, 220, 40, RED, 3); f.t(236, 46, "I", 19, RED); x, y = 262, 125; f.circle(x, y, 10, BLUE, 2.2, SKY); f.line(x-5, y, x+5, y, INK, 2.2); f.arrow(x-12, y, x-70, y, BLUE, 2.6); f.t(x-82, y+6, "v_d", 17, BLUE); f.arrow(x, y-12, x, y-46, ORANGE, 2.6); f.t(x+8, y-26, "F_B", 16, ORANGE, "start")
for k in range(9): f.t(80+38*k, 84, "−", 17, BLUE, b=True); f.t(80+38*k, 177, "+", 17, RED, b=True)
f.wire((400, 80), (440, 80), (440, 110)); f.wire((400, 172), (440, 172), (440, 140)); f.circle(440, 125, 15, INK, 2, "#fff"); f.t(440, 131, "V", 16, b=True); f.t(236, 212, "width w; thickness t along B", 16)

f = new("wire-field", 480, 260, "Field of a long straight wire", "Seen end-on with the current out of the page, field lines are circles running counter-clockwise, farther apart at larger distance.")
for r in (34, 60, 100): f.circle(150, 130, r, GREEN, 2); [f.head(150+r*math.cos(b), 130-r*math.sin(b), -b-math.pi/2, GREEN, 10) for b in (math.pi*.25, math.pi*1.25)]
dot(f, 150, 130, 13, RED); f.t(150, 254, "current out of the page", 16)
f.line(370, 30, 370, 225, RED, 4); f.arrow(370, 90, 370, 26, RED, 4); f.t(388, 40, "I", 19, RED); f.ellipse(370, 130, 62, 18, GREEN, 2.2); f.head(368, 148, 0, GREEN, 11); f.line(370, 130, 432, 130, INK, 1.4); f.t(404, 124, "r", 16); f.t(300, 134, "B", 19, GREEN)

f = new("biot-savart-element", 480, 230, "Field of a current element", "A short piece dl of a wire makes a small field at P, perpendicular to both the piece and the line joining it to P.")
f.line(30, 170, 450, 170, INK, 3); f.arrow(120, 170, 176, 170, RED, 5, s=14); f.t(146, 198, "I dl", 18, RED); f.arrow(148, 170, 296, 72, BLUE, 1.8); f.t(212, 108, "r", 18, BLUE); dot(f, 310, 62, 12, GREEN); f.t(330, 36, "P: dB out of the page", 16, GREEN); f.arc(148, 170, 36, 0, 33, INK, 1.6); f.t(196, 162, "θ", 18); f.line(310, 76, 310, 170, GREY, 1.6, "5 5"); f.t(322, 128, "R", 18, a="start"); f.arrow(400, 190, 444, 190, RED); f.t(420, 214, "I", 18, RED)

f = new("loop-field", 480, 270, "Field on the axis of a current loop", "Opposite elements of the loop make field contributions whose sideways parts cancel, leaving a field along the axis.")
f.ellipse(120, 135, 32, 95, RED, 4); f.head(88.5, 130, math.pi/2, RED, 14); f.t(66, 130, "I", 19, RED); f.line(30, 135, 460, 135, GREY, 1.6, "6 5"); f.line(120, 40, 330, 135, INK, 1.8); f.line(120, 135, 120, 44, INK, 1.4); a = math.atan2(210, 95); f.arrow(330, 135, 330+72*math.cos(a), 135-72*math.sin(a), GREEN, 2.4); f.arrow(330, 135, 440, 135, GREEN, 3.4); f.t(446, 122, "B", 19, GREEN)
f.t(108, 96, "R", 17, a="end"); f.t(232, 78, "r", 18); f.t(226, 156, "x", 18); f.t(326, 158, "P", 18, a="end"); f.t(368, 72, "dB", 17, GREEN, "start")

f = new("parallel-wires", 480, 230, "Forces between parallel currents", "Currents in the same direction attract, and opposite currents repel.")
for x0, s, lab in ((120, 1, "same direction: attract"), (360, -1, "opposite: repel")):
    f.line(x0-40, 30, x0-40, 180, INK, 4); f.line(x0+40, 30, x0+40, 180, INK, 4); f.arrow(x0-40, 80, x0-40, 34, RED, 4); f.arrow(x0+40, 80 if s > 0 else 130, x0+40, 34 if s > 0 else 176, RED, 4)
    for q in (-1, 1): X = x0+40*q; f.arrow(X-q*6*s, 110, X-q*34*s, 110, BLUE, 3)
    f.t(x0-58, 48, "I_1", 17, RED); f.t(x0+58, 48, "I_2", 17, RED); f.t(x0, 214, lab, 16)

f = new("ampere-loops", 480, 250, "Amperian loop around currents", "A closed path encircles 5 A out of the page and 2 A into the page. A 4 A current lies outside the path.")
f.path("M90,130 C80,50 190,20 270,50 C350,80 340,190 250,215 C160,235 100,200 90,130Z", GREEN, 2.6, "none", "8 5"); f.head(180, 34, math.pi-.12, GREEN, 13)
dot(f, 170, 110, 13, RED); f.t(170, 146, "5.0 A", 17); cross(f, 250, 150, 13, RED); f.t(250, 186, "2.0 A", 17); dot(f, 405, 110, 13, RED); f.t(405, 146, "4.0 A", 17); f.t(60, 60, "path", 16, GREEN)

f = new("solenoid", 480, 260, "Cross-section of a solenoid", "The field inside a long solenoid is uniform and along the axis; outside it is nearly zero. A rectangular path of length ℓ has one side inside.")
xs = [40+28*i for i in range(15)]
for x in xs: dot(f, x, 70, 9, RED); cross(f, x, 180, 9, RED)
for y in (98, 125, 152): f.arrow(34, y, 440, y, GREEN, 2) 
f.rect(150, 24, 168, 86, BLUE, 2.4, "none", "7 5"); f.t(234, 18, "ℓ", 18, BLUE); f.t(456, 130, "B", 19, GREEN); f.t(240, 222, "n turns per metre, current I", 16); f.t(240, 246, "top: out of the page, bottom: into the page", 15)

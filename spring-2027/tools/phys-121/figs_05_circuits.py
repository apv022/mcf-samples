import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f

f = new("drift-current", 480, 210, "Drift of electrons in a wire", "Electrons drift slowly opposite to the field while the conventional current points along the field.")
f.rect(50, 60, 370, 80, INK, 2, "#f3f4f6"); f.ellipse(420, 100, 14, 40, INK, 2, "#e5e7eb"); f.ellipse(50, 100, 14, 40, INK, 2, "#e5e7eb")
for x, y in ((110, 80), (170, 118), (230, 82), (290, 116), (350, 84), (385, 120)): f.circle(x, y, 8, BLUE, 2, SKY); f.line(x-4, y, x+4, y, INK, 2); f.arrow(x-10, y, x-36, y, BLUE, 1.8, s=9)
f.arrow(150, 34, 330, 34, RED, 3); f.t(345, 40, "current I, field E", 16, RED, "start"); f.t(120, 40, "", 16); f.t(235, 170, "electron drift v_d", 16, BLUE); f.t(452, 106, "A", 18)

f = new("iv-graphs", 480, 250, "Current against voltage", "A resistor gives a straight line through the origin. A filament lamp's curve bends over because its resistance rises as it heats.")
f.axes(50, 210, 460, 24, "V", "I"); f.line(50, 210, 400, 60, BLUE, 3); f.poly([(50+3.6*i, 210-150*(i/100)**.55) for i in range(101)], RED, 3); f.t(372, 108, "resistor", 16, BLUE, "start"); f.t(250, 74, "lamp", 16, RED, "end")

f = new("resistor-network", 480, 250, "Resistor network", "A 12 V battery drives current through 4 ohms in series with 6 ohms and 12 ohms in parallel.")
f.B(50, 70, 50, 190, "12.0 V", 22); f.wire((50, 70), (50, 40), (110, 40)); f.R(110, 40, 250, 40, "R_1 = 4.0 Ω", -28); f.wire((250, 40), (410, 40), (410, 70)); f.wire((290, 40), (290, 70)); f.R(290, 70, 290, 190, "R_2 = 6.0 Ω", -16); f.R(410, 70, 410, 190, "R_3 = 12.0 Ω", -14); f.wire((290, 190), (290, 220)); f.wire((410, 190), (410, 220), (50, 220), (50, 190)); f.node(290, 40); f.node(290, 220); f.arrow(68, 28, 100, 28, RED, 2.4, s=9); f.t(84, 20, "I", 17, RED)

f = new("real-battery", 480, 240, "Real battery with a load", "Inside the dashed box an ideal emf is in series with internal resistance r. The terminals A and B connect to a load R.")
f.rect(40, 30, 160, 180, GREY, 1.8, "none", "6 4"); f.B(120, 125, 120, 195, "ε", 22); f.R(120, 45, 120, 125, "r", 16); f.wire((120, 45), (120, 40), (380, 40), (380, 70)); f.R(380, 70, 380, 170, "R", 16); f.wire((380, 170), (380, 202), (120, 202), (120, 195)); f.node(200, 40, "A", 10, -10); f.node(200, 202, "B", 10, 24); f.arrow(260, 28, 310, 28, RED, 2.4); f.t(285, 20, "I", 17, RED); f.t(250, 126, "V_{AB} = ε − Ir", 17)

f = new("kirchhoff-circuit", 480, 280, "Two-loop circuit", "Two batteries, 10 V on the left and 4 V on the right, with 2 ohms, 3 ohms and 4 ohms. Currents I1 and I2 enter the top node, I3 leaves it through the middle branch.")
f.B(50, 90, 50, 190, "10.0 V", 22); f.wire((50, 90), (50, 50), (80, 50)); f.R(80, 50, 210, 50, "2.0 Ω", 16); f.wire((210, 50), (240, 50), (270, 50)); f.R(270, 50, 400, 50, "3.0 Ω", 16); f.wire((400, 50), (430, 50), (430, 90)); f.B(430, 90, 430, 190, "4.0 V", -24); f.wire((430, 190), (430, 235), (50, 235), (50, 190)); f.wire((240, 50), (240, 90)); f.R(240, 90, 240, 190, "4.0 Ω", 16); f.wire((240, 190), (240, 235)); f.node(240, 50, "N", 0, -12); f.node(240, 235)
f.arrow(80, 72, 122, 72, RED, 2.4); f.t(100, 92, "I_1", 17, RED); f.arrow(400, 72, 358, 72, RED, 2.4); f.t(380, 92, "I_2", 17, RED); f.arrow(222, 80, 222, 122, RED, 2.4); f.t(206, 108, "I_3", 17, RED)
for cx in (142, 336): f.path(f"M{cx-16},{160} a17,17 0 1 1 12,18", GREEN, 2); f.head(cx-4+0, 178, 2.8, GREEN, 9)
f.t(142, 166, "", 14)

f = new("meters", 480, 240, "Connecting meters", "The ammeter is in series with the lamp, so the lamp's current passes through it. The voltmeter is across the lamp.")
f.B(60, 70, 60, 180, "ε", 22); f.wire((60, 70), (60, 40), (100, 40)); f.M(100, 40, 200, 40, "A", "in series", -34); f.wire((200, 40), (290, 40), (290, 70)); f.R(290, 70, 290, 180, "R", -16); f.wire((290, 180), (290, 210), (60, 210), (60, 180)); f.wire((290, 60), (410, 60), (410, 70)); f.M(410, 70, 410, 180, "V", "", 24); f.wire((410, 180), (410, 190), (290, 190)); f.node(290, 60); f.node(290, 190); f.t(412, 222, "in parallel", 16)

f = new("wheatstone", 480, 270, "Wheatstone bridge", "Four resistors in a diamond with a meter across the middle. The meter reads zero when the two sides divide the voltage in the same ratio.")
T, B, L, R = (240, 30), (240, 230), (130, 130), (350, 130)
def dr(p, q, lab, ox, oy):
    f.R(*p, *q); f.t((p[0]+q[0])/2+ox, (p[1]+q[1])/2+oy, lab, 17)
dr(T, L, "R_1", -30, -8); dr(L, B, "R_2", -30, 20); dr(T, R, "R_3", 30, -8); dr(R, B, "R_x", 30, 20); f.M(*L, *R, "V"); [f.node(*p) for p in (T, B, L, R)]
f.wire(T, (240, 14), (40, 14), (40, 80)); f.B(40, 80, 40, 180, "ε", -26); f.wire((40, 180), (40, 252), (240, 252), B); f.t(112, 136, "a", 17); f.t(368, 136, "b", 17)

f = new("rc-circuit", 480, 240, "RC charging and discharging circuit", "With the switch at a the battery charges the capacitor through R. At b the capacitor discharges through R.")
f.B(60, 90, 60, 180, "ε", 22); f.wire((60, 90), (60, 40), (150, 40)); f.node(150, 40, "a", 0, -12); f.node(150, 96, "b", 14, 6); f.node(200, 62); f.line(150, 40, 200, 62, INK, 2.6); f.wire((200, 62), (240, 62)); f.R(240, 62, 370, 62, "R", 16); f.wire((370, 62), (420, 62), (420, 90)); f.C(420, 90, 420, 180, "C", -24); f.wire((420, 180), (420, 214), (60, 214), (60, 180)); f.wire((150, 96), (150, 214)); f.node(150, 214); f.t(446, 128, "+", 17, RED); f.t(446, 152, "−", 17, BLUE)

f = new("rc-curves", 480, 270, "Charging and discharging curves", "Charging approaches the battery voltage; discharging falls to zero. After one time constant charging has reached 63 percent and discharging has fallen to 37 percent.")
f.axes(56, 220, 462, 22, "t", "V_C"); X = lambda t: 56+78*t; Y = lambda v: 220-165*v
f.line(56, Y(1), 440, Y(1), GREY, 1.6, "6 5"); f.poly([(X(i/20), Y(1-math.exp(-i/20))) for i in range(100)], BLUE, 3); f.poly([(X(i/20), Y(math.exp(-i/20))) for i in range(100)], RED, 3)
f.line(X(1), Y(0), X(1), Y(.632), GREY, 1.6, "4 4"); f.line(56, Y(.632), X(1), Y(.632), GREY, 1.4, "4 4"); f.line(56, Y(.368), X(1), Y(.368), GREY, 1.4, "4 4")
for k in range(1, 5): f.line(X(k), 216, X(k), 224); f.t(X(k), 242, ("τ" if k == 1 else f"{k}τ"), 16)
f.t(50, Y(1)+5, "ε", 17, a="end"); f.t(50, Y(.632)+5, ".63", 14, a="end"); f.t(50, Y(.368)+5, ".37", 14, a="end"); f.t(300, Y(.86), "charging", 16, BLUE, "start"); f.t(300, Y(.14), "discharging", 16, RED, "start")

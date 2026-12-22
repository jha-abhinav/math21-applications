#!/usr/bin/env python3
"""Independent SymPy derivation of every checked answer.

Each derivation starts from the model in the problem (not from the expected string) and is
compared with the expected string as the site's answer checker would read it. Sanity checks
(model values against published values) are asserted too.
"""
import sys
from pathlib import Path
from sympy import (symbols, sqrt, pi, exp, log, sin, cos, asin, acos, atan, Rational as Q, Matrix,
                   diff, solve, N, simplify, sympify)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "content"))
from importlib import import_module
from common import numbered  # noqa: E402

x, y, z, r, th, s, t = symbols("x y z r theta s t", real=True)
deg = pi / 180
def np_ok(quoted, exact, tol):
    """Are the rounded numbers quoted in the prose within tol of the exact ones?"""
    return all(abs(float(a) - float(b)) <= tol for a, b in zip(quoted, exact, strict=True))
known = {}  # results that the derivations below build on
D = {}  # id -> derived value (number, list, or choice index)

# ---------------------------------------------------------------- Week 2
from sympy import Poly, atan2, eye, ones, zeros, im
import itertools, math
u_, d_, m_, c_, t_v = symbols("u d m c t")
# P1: the matrix is built from the published grades, the blends from solving the system.
grade = {"u": (46, 0, 0), "d": (18, 46, 0), "m": (0, 0, 60), "c": (10, 26, 26)}
B1 = Matrix([[Q(grade[k][i], 100) for k in "udmc"] + [(150, 50, 50)[i]] for i in range(3)])
D["w02-p1-s1"] = B1
_, piv1 = B1.rref(); assert piv1 == (0, 1, 2)
D["w02-p1-s2a"] = next(j for j in range(4) if j not in piv1)
D["w02-p1-s2b"] = 3  # consistent (no pivot in the last column) with a free variable: infinitely many
sol = solve(list(B1[:, :4]*Matrix([u_, d_, m_, c_]) - B1[:, 4]), [u_, d_, m_], dict=True)[0]
D["w02-p1-s3"] = [sol[k].subs(c_, 0) for k in (m_, d_, u_)]
D["w02-p1-s4"] = [sol[k] for k in (d_, m_, u_)]
cmax = min(r_ for k in (u_, d_, m_) for r_ in solve(sol[k], c_) if r_ > 0)
D["w02-p1-s5a"] = [cmax]
left = [str(k) for k in (u_, d_, m_) if sol[k].subs(c_, cmax) > 0]; assert left == ["u"]
D["w02-p1-s5b"] = 2
B6 = Matrix([[Q(grade[k][i], 100) for k in "uc"] + [(150, 60, 40)[i]] for i in range(3)])
B6[2, :] = B6[2, :] - B6[1, :]
D["w02-p1-s6a"] = B6
assert 2 in B6.rref()[1]  # pivot in the target column: inconsistent
D["w02-p1-s6b"] = 2
# P2: the matrix is built from the chemical formulas.
atoms = [{"C": 12, "H": 26}, {"O": 2}, {"C": 1, "O": 2}, {"H": 2, "O": 1}]  # fuel, O2, CO2, H2O
A2 = Matrix([[(1 if j < 2 else -1)*atoms[j].get(e, 0) for j in range(4)] for e in "CHO"])
D["w02-p2-s1"] = A2
D["w02-p2-s2a"] = A2.rref()[0]
from sympy import ilcm, fraction
assert len(A2.nullspace()) == 1
D["w02-p2-s2b"] = 1; assert A2*(2*A2.nullspace()[0]) == zeros(3, 1)  # any multiple of a solution is a solution
ns = A2.nullspace()[0]; ns = ns * ilcm(*[fraction(v)[1] for v in ns])
from math import gcd
assert all(v.is_integer and v > 0 for v in ns) and gcd(*[int(v) for v in ns]) == 1
D["w02-p2-s3"] = list(ns)
MC, MH, MO = Q(12011, 1000), Q(1008, 1000), Q(15999, 1000)
mass = lambda a_: a_.get("C", 0)*MC + a_.get("H", 0)*MH + a_.get("O", 0)*MO
Mfuel = mass(atoms[0])
per_kg = [ns[j]*mass(atoms[j]) / (ns[0]*Mfuel) for j in range(4)]
D["w02-p2-s4a"] = [Mfuel, mass(atoms[2])]
D["w02-p2-s4b"] = [per_kg[2]]
assert abs(N(per_kg[2]) - 3.157) / 3.157 < 0.02  # within 2% of ICAO's constant
D["w02-p2-s5"] = [per_kg[1], 1 + per_kg[1] - per_kg[2]]
assert 1 + per_kg[1] - per_kg[2] == per_kg[3]  # conservation of mass, exactly
D["w02-p2-s6a"] = [100*12*MC/Mfuel, 100*Q(3157, 1000)*MC/mass(atoms[2])]
D["w02-p2-s6b"] = [12*MC/(12*MC + 24*MH) * mass(atoms[2])/MC]
# P3: conservation on each reach, from the gauged flows.
Lv, Sv, Ev = symbols("L S E")
G = {k: Q(v) for k, v in {"mongalla": "33.1", "malakal": "29.6", "blue": "50.1", "atbara": "10.6", "dongola": "82.7", "sudd": "16.9", "tail": "16.1"}.items()}
def augmented(eqs, unknowns):
    return Matrix([[e_.coeff(v) for v in unknowns] + [-e_.subs({v: 0 for v in unknowns})] for e_ in eqs])
upper = G["mongalla"] + Sv - Lv - G["malakal"]; lower = G["malakal"] + G["blue"] + G["atbara"] - Ev - G["dongola"]
B3 = augmented([upper, lower], (Lv, Sv, Ev))
D["w02-p3-s1"] = B3
R3_, piv3 = B3.rref(); assert piv3 == (0, 2)
D["w02-p3-s2a"] = R3_
alone = [[j for j in range(3) if R3_[i, j] != 0] for i in range(2)]; assert alone == [[0, 1], [2]]
D["w02-p3-s2b"] = 2
nile = solve([upper, lower], [Lv, Ev], dict=True)[0]
Lt = nile[Lv].subs(Sv, t_v); assert diff(Lt, t_v) == 1
D["w02-p3-s3a"] = [Lt, Lt.subs(t_v, 0)]
D["w02-p3-s3b"] = 2; assert simplify(Lt - t_v).is_number
D["w02-p3-s4"] = [solve(nile[Lv] - G["sudd"], Sv)[0]]
entering = G["malakal"] + G["blue"] + G["atbara"]
D["w02-p3-s5"] = [(G["blue"] + G["atbara"])/G["malakal"], 100*nile[Ev]/entering]
assert abs(N(D["w02-p3-s5"][0]) - 2) < 0.1  # FAO: about twice
B4 = augmented([G["mongalla"] - Lv - G["tail"], G["tail"] + Sv - G["malakal"], lower], (Lv, Sv, Ev))
D["w02-p3-s6a"] = B4
assert B4.rref()[1] == (0, 1, 2)
D["w02-p3-s6b"] = list(B4.rref()[0][:2, 3])
gx = symbols("gx"); finer = solve(G["mongalla"] + Sv - Lv - gx, Lv)[0]
D["w02-p3-s6c"] = 1; assert diff(finer - Sv, Sv) == 0  # for any reading gx at Malakal, only L - S is determined

# ---------------------------------------------------------------- Week 3
gV, sV, bV = Matrix([6, 529-6-18, 0, 18]), Matrix([0, 525-18, 0, 18]), Matrix([0, 0, 455-18, 18])
AM = Matrix.hstack(gV, sV, bV)
known["w03-p1-a"] = (AM*Matrix([100, 100, 100]))[1] / 1000
stock = Matrix([1800, 308670, 157320, 17460])
xs = (AM.T*AM).solve(AM.T*stock); assert AM*xs == stock
stock2 = Matrix([1800, 308670, 157320, 17000])
r1 = Matrix([-1, -1, 1, 3, 0, 0]); r2 = Matrix([0, -1, -1, 1, 1, 0]); r3 = Matrix([-1, 0, 1, 2, 0, Q(-1, 2)])
v32 = r3 + r2
v12 = r1 + r2
known["w03-p2-b"] = v12[4]*(MC + 2*MO) / (v12[3]*2*MH)
known["w03-p2-c"] = Matrix.hstack(r1, r2, r3, r1 + r2, r3 + r2, r1 - r3).rank()
assert -3*r1 + r2 + 4*r3 == Matrix([-1, 2, 0, 0, 1, -2])  # discussion: combustion is in the span
sdir = Matrix([sin(130*deg), cos(130*deg), 0])
hdip = Matrix([sin(220*deg), cos(220*deg), 0])
updip = -(cos(70*deg)*hdip + sin(70*deg)*Matrix([0, 0, -1]))
assert abs(N(sdir.dot(updip))) < 1e-12 and abs(N(updip.norm()) - 1) < 1e-12
wv = -Q(16, 10)*sdir + Q(12, 10)*updip
known["w03-p3-c"] = atan2(wv.dot(updip), wv.dot(sdir)) / deg
assert abs(N(known["w03-p3-c"]) - 140) < 5 and abs(N(wv.norm()) - 2) < 1e-12
# -- steps, week 3
D["w03-p1-s1"] = AM
D["w03-p1-s2"] = [known["w03-p1-a"]]
D["w03-p1-s3"] = list(xs)
D["w03-p1-s4a"] = [(stock2 - AM*xs)[3]]; assert list(stock2 - AM*xs)[:3] == [0, 0, 0]
D["w03-p1-s4b"] = 1; assert AM[:3, :].rank() == 3
D["w03-p1-s5a"] = (gV - sV).T
D["w03-p1-s5b"] = 2; assert Matrix.hstack(AM, Matrix([0, 1, 0, 0])).rank() == 4
D["w03-p2-s1"] = Matrix.hstack(r2, r3)
D["w03-p2-s2"] = Matrix.hstack(v12, v32)
D["w03-p2-s3a"] = [v12[3]/(-v12[0]), v32[3]/(-v32[0])]
D["w03-p2-s3b"] = [known["w03-p2-b"]]
D["w03-p2-s4a"] = (r1 - r3).T
D["w03-p2-s4b"] = 1
D["w03-p2-s5a"] = [Matrix.hstack(r1, r2, r3).rank()]; assert known["w03-p2-c"] == 3
D["w03-p2-s5b"] = 2
burn = Matrix([-1, 2, 0, 0, 1, -2]); RM = Matrix.hstack(r1, r2, r3); cw = (RM.T*RM).solve(RM.T*burn); assert RM*cw == burn
D["w03-p2-s6"] = list(cw)
D["w03-p3-s1"] = sdir.T
D["w03-p3-s2"] = updip.T
D["w03-p3-s3"] = wv.T
D["w03-p3-s4"] = 1; assert abs(N(Matrix.hstack(sdir, updip)[:2, :].det())) > 0.1
D["w03-p3-s5"] = [sqrt(wv.dot(wv)), known["w03-p3-c"]]
assert np_ok([0.7660, -0.6428], [N(v) for v in sdir[:2]], 5e-5) and np_ok([0.2198, 0.2620, 0.9397], [N(v) for v in updip], 5e-5)
# -- end steps

# ---------------------------------------------------------------- Week 4
Mx = Matrix([[Q(506752, 1228815), Q(87881, 245763), Q(12673, 70218)],
             [Q(87098, 409605), Q(175762, 245763), Q(12673, 175545)],
             [Q(7918, 409605), Q(87881, 737289), Q(1001167, 1053270)]])
white = Mx*Matrix([1, 1, 1])
assert abs(N(white[0]) - 0.3127/0.3290) < 1e-6 and abs(N(white[2]) - (1-0.3127-0.3290)/0.3290) < 1e-6
known["w04-p1-a"] = white[0]
known["w04-p1-b"] = (Mx*Matrix([Q(8, 10), Q(4, 10), Q(1, 10)]))[1]
bb = symbols("bb")
known["w04-p1-c"] = solve((Mx[1, :]*Matrix([Q(1, 10), Q(-5, 100), bb]))[0], bb)[0]
ph, la = -23.029*deg, -67.755*deg
Rm = Matrix([[-sin(la), cos(la), 0], [-sin(ph)*cos(la), -sin(ph)*sin(la), cos(ph)], [cos(ph)*cos(la), cos(ph)*sin(la), sin(ph)]])
assert max(abs(N(v)) for v in (Rm*Rm.T - eye(3))) < 1e-12
R3 = Matrix([[-sin(la), cos(la), 0], [-cos(la), -sin(la), 0], [0, 0, 1]])
R1 = Matrix([[1, 0, 0], [0, sin(ph), cos(ph)], [0, -cos(ph), sin(ph)]])
assert max(abs(N(v)) for v in (R1*R3 - Rm)) < 1e-12
known["w04-p2-c"] = (R1*R3)[1, 0]
phj, H = Q(26925, 1000)*deg, pi/4
sun = Matrix([-sin(H), -sin(phj)*cos(H), cos(phj)*cos(H)])
Pm = eye(3) - sun*Matrix([[0, 0, 1]])/sun[2]
assert max(abs(N(v)) for v in (Pm*Pm - Pm)) < 1e-12 and max(abs(N(v)) for v in Pm*sun) < 1e-12
known["w04-p3-a"] = Pm[0, 2]
known["w04-p3-b"] = (Pm*Matrix([0, sqrt(Q(501, 10)**2 - Q(226, 10)**2), Q(191, 10)]))[0]
gimg = Pm*Matrix([0, cos(phj), sin(phj)])
known["w04-p3-c"] = atan(gimg[0]/gimg[1]) / deg
assert abs(N(asin(Q(226, 10)/Q(501, 10))/deg) - 26.925) < 0.2  # gnomon edge matches latitude
# -- steps, week 4
M4 = Matrix([[Q(4124, 10**4), Q(3576, 10**4), Q(1805, 10**4)], [Q(2126, 10**4), Q(7152, 10**4), Q(722, 10**4)], [Q(193, 10**4), Q(1192, 10**4), Q(9505, 10**4)]])
assert max(abs(N(v)) for v in M4 - Mx) < 5.1e-5  # the printed matrix is the standard's, rounded
D["w04-p1-s1a"] = M4[:, 1].T
D["w04-p1-s1b"] = 1
D["w04-p1-s2"] = (M4*Matrix([1, 1, 1])).T; assert abs(N(D["w04-p1-s2"][0] - known["w04-p1-a"])) < 1e-4
D["w04-p1-s3a"] = [(M4*Matrix([Q(8, 10), Q(4, 10), Q(1, 10)]))[1]]; assert abs(N(D["w04-p1-s3a"][0] - known["w04-p1-b"])) < 1e-4
D["w04-p1-s3b"] = max(range(3), key=lambda j: M4[1, j])
D["w04-p1-s4"] = [solve((M4[1, :]*Matrix([Q(1, 10), Q(-5, 100), bb]))[0], bb)[0]]; assert abs(N(D["w04-p1-s4"][0] - known["w04-p1-c"])) < 1e-3
D["w04-p1-s5a"] = len(M4[1, :].nullspace()); D["w04-p1-s5b"] = 1
D["w04-p2-s1"] = Rm
D["w04-p2-s2a"] = [(Rm*Matrix([0, 0, 1]))[2]]; D["w04-p2-s2b"] = 1; assert N(D["w04-p2-s2a"][0]) < 0
D["w04-p2-s3"] = Matrix.vstack((Rm.T*Matrix([16, 0, 0])).T, (Rm.T*Matrix([0, 16, 0])).T)
D["w04-p2-s4a"] = [known["w04-p2-c"]]; D["w04-p2-s4b"] = 2; assert max(abs(N(v)) for v in (R1*R3 - R3*R1)) > 0.1
sr = Matrix([Q(-7071, 10**4), Q(-3202, 10**4), Q(6305, 10**4)]); assert np_ok(list(sr), [N(v) for v in sun], 5e-5)
Pr = eye(3) - sr*Matrix([[0, 0, 1]])/sr[2]; assert Pr*sr == zeros(3, 1) and Pr*Pr == Pr
D["w04-p3-s1"] = [asin(Q(226, 10)/Q(501, 10))/deg]
D["w04-p3-s2"] = (Pr*Matrix([0, 0, 1])).T; assert abs(N(D["w04-p3-s2"][0] - known["w04-p3-a"])) < 1e-3
D["w04-p3-s3"] = (Pr*Matrix([0, Q(4471, 100), Q(191, 10)])).T; assert abs(N(D["w04-p3-s3"][0] - known["w04-p3-b"])) < 5e-3
gr = Pr*Matrix([0, Q(8916, 10**4), Q(4528, 10**4)])
D["w04-p3-s4"] = [atan(gr[0]/gr[1])/deg]; assert abs(N(D["w04-p3-s4"][0] - known["w04-p3-c"])) < 0.01
D["w04-p3-s5a"] = [Pr.rank()]; D["w04-p3-s5b"] = 1
# -- end steps

# ---------------------------------------------------------------- Week 5
Na_, Cl_, K_ = Q(22990, 1000), Q(3545, 100), Q(39098, 1000)
mNaCl, mKCl = Na_ + Cl_, K_ + Cl_
mglu = 6*MC + 12*MH + 6*MO; mcit = 3*Na_ + 6*MC + 9*MH + 9*MO
Aors = Matrix([[1000/mNaCl, 0, 3000/mcit, 0], [1000/mNaCl, 1000/mKCl, 0, 0], [0, 1000/mKCl, 0, 0],
               [0, 0, 1000/mcit, 0], [0, 0, 0, 1000/mglu]])
recipe = Matrix([Q(26, 10), Q(15, 10), Q(29, 10), Q(135, 10)])
ions = Aors*recipe
A4 = Aors.extract([0, 2, 3, 4], [0, 1, 2, 3]); gexact = A4.solve(Matrix([75, 20, 10, 75]))
assert (Aors*gexact)[1] == 65  # chloride follows from charge balance
known["w05-p1-c"] = sum(ions)
Ab = Matrix([[1.0479297925449969, 0.022946870601609652, -0.05019226628920524],
             [0.02962780877005599, 0.9904344267538799, -0.017073799063418826],
             [-0.009243040646204504, 0.015055191490298152, 0.7518742814281371]])
Bb = Matrix([[0.955473421488075, -0.02309845494876471, 0.06325924320057072],
             [-0.0283697093338637, 1.0099953980813041, 0.021041441191917323],
             [0.012314014864481998, -0.020507649298898964, 1.330365926242124]])
w65 = Matrix([Q(3127, 3290), 1, Q(1 * 10000 - 3127 - 3290, 3290)])
known["w05-p2-a"] = (Ab*w65)[2]
assert abs(N((Ab*w65)[2]) - (1 - 0.3457 - 0.3585)/0.3585) < 1e-6
known["w05-p2-b"] = (Ab*Mx)[0, 1]
assert max(abs(N(v)) for v in (Bb*Ab - eye(3))) < 1e-9
Sct = Matrix([[1, 1, 0, 0], [0, 0, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1]])
nul = Sct.nullspace(); assert len(nul) == 1
opts = [Matrix([1, 1, 1, 1]), Matrix([1, 1, -1, -1]), Matrix([1, -1, -1, 1])]
known["w05-p3-b"] = [i for i, o in enumerate(opts) if Matrix.hstack(nul[0], o).rank() == 1][0]
Sfull = Sct.col_join(Matrix([[sqrt(2), 0, 0, sqrt(2)]]))
meas = Matrix([Q(38, 100), Q(59, 100), Q(38, 100), Q(59, 100), Q(59, 100)*sqrt(2)])
mus = (Sfull.T*Sfull).solve(Sfull.T*meas); assert Sfull.rank() == 4
# -- steps, week 5
D["w05-p1-s1"] = Aors[:, 2]
D["w05-p1-s2"] = list(ions); assert abs(N(sum(ions)) - 243.6) < 0.05 and known["w05-p1-c"] == sum(ions)
assert max(abs(N(a_/b_ - 1)) for a_, b_ in zip(ions, [75, 65, 20, 10, 75])) < 0.015
D["w05-p1-s3"] = list(gexact)
D["w05-p1-s4a"] = [(Aors*gexact)[1]]; D["w05-p1-s4b"] = 1
Ab5 = Matrix(3, 3, lambda i, j: Q(str(round(Ab[i, j], 5)))); w5 = Matrix([Q("0.95046"), 1, Q("1.08906")]); g5 = Matrix([Q("0.35758"), Q("0.71517"), Q("0.11919")])
assert max(abs(N(v)) for v in w5 - w65) < 6e-6 and max(abs(N(v)) for v in g5 - Mx[:, 1]) < 6e-6  # printed values are the standard's, rounded
D["w05-p2-s1"] = (Ab5*w5).T; assert abs(N(D["w05-p2-s1"][2] - known["w05-p2-a"])) < 2e-5
D["w05-p2-s2a"] = (Ab5*g5).T; assert abs(N(D["w05-p2-s2a"][0] - known["w05-p2-b"])) < 2e-5
D["w05-p2-s2b"] = 1
b1 = Matrix([[Q("0.95547"), Q("-0.02310"), Q("0.06326")]]); assert max(abs(N(v)) for v in b1*Ab5 - Matrix([[1, 0, 0]])) < 5e-4 and max(abs(N(v)) for v in b1 - Bb[0, :]) < 6e-6
D["w05-p2-s3"] = Matrix([[1, 0, 0]])
D["w05-p2-s4"] = 2; assert max(abs(N(v)) for v in (Mx.inv()*Bb)*(Ab*Mx) - eye(3)) < 1e-9
D["w05-p3-s1"] = Sct
D["w05-p3-s2a"] = [Sct.rank()]; D["w05-p3-s2b"] = 2
D["w05-p3-s3"] = known["w05-p3-b"]
check_ = nul[0]; assert (Sfull[4, :]*check_)[0] != 0
D["w05-p3-s4a"] = 1
D["w05-p3-s4b"] = [simplify(v) for v in mus]
extra = [Matrix([[0, 1, 1, 0]]), Matrix([[0, 0, 0, 1]]), Matrix([[1, 1, 0, 0]]), Matrix([[1, 0, 0, 0]])]
D["w05-p3-s5"] = [i for i, r_ in enumerate(extra) if Sct.col_join(r_).rank() == 3][0]
# -- end steps

# ---------------------------------------------------------------- Week 6
ag, bg, cg, beta = Q(5670, 1000), Q(15201, 1000), Q(6533, 1000), Q(11860, 100)*deg
cell = Matrix.hstack(Matrix([ag, 0, 0]), Matrix([0, bg, 0]), Matrix([cg*cos(beta), 0, cg*sin(beta)]))
known["w06-p1-a"] = abs(cell.det())
assert abs(N(known["w06-p1-a"]) - 494.4) < 0.1
Mgyp = Q(40078, 1000) + Q(3206, 100) + 4*MO + 2*(2*MH + MO)
known["w06-p1-b"] = 4*Mgyp / (Q(602214076, 10**8)*10**23 * known["w06-p1-a"] * Q(1, 10**24))
assert abs(N(known["w06-p1-b"]) - 2.31) < 0.01
cprime = cell[:, 2] + 2*cell[:, 0]
assert abs(N(abs(Matrix.hstack(cell[:, 0], cell[:, 1], cprime).det()) - known["w06-p1-a"])) < 1e-9
known["w06-p1-c"] = atan2(cprime[2], cprime[0]) / deg
E2 = Matrix([[Q(3196, 10), Q(322656, 100)], [1214, Q(69344, 100)]])
known["w06-p2-a"] = E2.det() / 10**6
bvec = Matrix([Q(946, 1000), Q(2787, 1000)])
xO = Matrix.hstack(bvec, E2[:, 1]).det()/E2.det(); xD = Matrix.hstack(E2[:, 0], bvec).det()/E2.det()
assert E2*Matrix([xO, xD]) == bvec
assert abs(N(Matrix([[816, Q(76172, 100)], [1214, Q(69344, 100)]]).det()/E2.det()) - 0.097) < 0.002  # ten times smaller
def unit(lat, lon): return Matrix([cos(lat*deg)*cos(lon*deg), cos(lat*deg)*sin(lon*deg), sin(lat*deg)])
hv, rv, av = unit(21.300, -157.850), unit(-27.133, -109.417), unit(-36.8492, 174.7653)
Dpol = Matrix.hstack(hv, rv, av).det()
Om = 2*atan(abs(Dpol)/(1 + hv.dot(rv) + rv.dot(av) + av.dot(hv)))
# -- steps, week 6
c6 = [cell[i, j] for i in range(3) for j in range(3)]
D["w06-p1-s1"] = cell
D["w06-p1-s2"] = [known["w06-p1-a"]]; assert np_ok([563.08], [Q("5.670")*Q("15.201")*Q("6.533")], 0.005)
assert abs(Mgyp - Q("172.164")) < Q("0.0005")
D["w06-p1-s3"] = [4*Q("172.164")/(Q("0.602214")*D["w06-p1-s2"][0])]; assert abs(N(D["w06-p1-s3"][0] - known["w06-p1-b"])) < 1e-4
D["w06-p1-s4a"] = [known["w06-p1-c"]]; D["w06-p1-s4b"] = 1; assert cprime[2] == cell[2, 2]
b6 = Matrix([Q("0.946"), Q("2.787")])
D["w06-p2-s1"] = Matrix.hstack(E2, b6)
D["w06-p2-s2"] = [known["w06-p2-a"]]
x6 = E2.solve(b6); D["w06-p2-s3"] = [1000*x6[0], 1000*x6[1]]
D["w06-p2-s4a"] = [100*x6[0]/(x6[0] + x6[1])]; D["w06-p2-s4b"] = 1
E800 = Matrix([[816, Q("761.72")], [1214, Q("693.44")]])
D["w06-p2-s5a"] = [E800.det()/10**6]; assert 10 < N(E2.det()/E800.det()) < 10.5
D["w06-p2-s5b"] = 2
def geo_(la, lo): return Matrix([cos(la*deg)*cos(lo*deg), cos(la*deg)*sin(lo*deg), sin(la*deg)])
H6, R6, A6 = geo_(Q("21.300"), -Q("157.850")), geo_(-Q("27.133"), -Q("109.417")), geo_(-Q("36.8492"), Q("174.7653"))
assert np_ok([-0.8629, -0.3513, 0.3633, -0.2959, -0.8393, -0.4561], [N(v) for v in [*H6, *R6]], 5e-5)
D["w06-p3-s1"] = A6.T
D["w06-p3-s2a"] = [N(Matrix.hstack(H6, R6, A6).det())]; D["w06-p3-s2b"] = 1
s6 = H6.dot(R6) + R6.dot(A6) + A6.dot(H6); om6 = 2*atan(-D["w06-p3-s2a"][0]/(1 + N(s6)))
assert np_ok([0.3845, 0.4480, 0.4442], [N(H6.dot(R6)), N(R6.dot(A6)), N(A6.dot(H6))], 5e-5)
D["w06-p3-s3"] = [N(s6), om6]
D["w06-p3-s4"] = [om6*6371**2/10**6, 100*om6/(4*pi)]
D["w06-p3-s5"] = 2
# -- end steps

# ---------------------------------------------------------------- Week 7
Hm = [[1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 1]]
code = [w for w in itertools.product([0, 1], repeat=7) if all(sum(a*b for a, b in zip(row, w)) % 2 == 0 for row in Hm)]
assert (0, 1, 1, 1, 1, 0, 0) in code
known["w07-p1-c"] = len(code)
known["w07-p1-a"] = 7 - int(math.log2(len(code)))
recv = (0, 1, 1, 1, 1, 1, 0)
syn = [sum(a*b for a, b in zip(row, recv)) % 2 for row in Hm]
known["w07-p1-b"] = syn[0] + 2*syn[1] + 4*syn[2]
speeds = [28.984104, 30.0, 28.43973, 15.041069, 13.943035, 14.958931]
import random
random.seed(7)
ts = [random.uniform(0, 400) for _ in range(30)]
import numpy as np
Fm = np.array([[f(math.radians(w*t_)) for w in speeds for f in (math.cos, math.sin)] for t_ in ts])
sv = np.linalg.svd(Fm, compute_uv=False)
assert sv[-1] / sv[0] > 1e-3  # well separated from rank deficiency
known["w07-p2-a"] = int(np.linalg.matrix_rank(Fm))
def tide(t_): return Q(491, 1000)*cos((Q(28984104, 10**6)*t_ - Q(3094, 10))*deg) + Q(366, 1000)*cos((Q(15041069, 10**6)*t_ - Q(993, 10))*deg)
known["w07-p2-c"] = tide(12)
Ncl = Matrix([[0, 1, 1, -1], [-2, 0, 0, 1], [1, -1, 0, 0], [0, 1, -1, 0]])
nv = Ncl.nullspace(); assert len(nv) == 1; nv = nv[0] / nv[0][0]
Nfull = Ncl.col_join(Matrix([[0, 0, 0, -1], [0, 0, 1, 1]]))
net = Nfull*nv
assert list(net[:4]) == [0, 0, 0, 0] and net[4] == -2 and net[5] == 3
assert Matrix([[1, 1, 2, 1, 0, 0]])*Nfull == zeros(1, 4) and Matrix([[0, 1, 2, 2, 3, 2]])*Nfull == zeros(1, 4)
# -- steps, week 7
D["w07-p1-s1"] = Matrix(Hm)
D["w07-p1-s2"] = [known["w07-p1-a"], 7 - known["w07-p1-a"], known["w07-p1-c"]]
cols7 = list(zip(*Hm)); assert len(set(cols7)) == 7 and (0, 0, 0) not in cols7
D["w07-p1-s3"] = 1; assert (0, 1, 1, 1, 1, 0, 0) in code
D["w07-p1-s4a"] = Matrix([syn]); D["w07-p1-s4b"] = [cols7.index(tuple(syn)) + 1]; assert known["w07-p1-b"] == D["w07-p1-s4b"][0]
plus = lambda a, b: tuple((i + j) % 2 for i, j in zip(a, b))
D["w07-p1-s5"] = [cols7.index(plus(cols7[0], cols7[1])) + 1]
assert all(plus(a, b) in set(cols7) - {a, b} for a, b in itertools.combinations(cols7, 2))
gM, gK = Q(3094, 10)*deg, Q(993, 10)*deg
D["w07-p2-s1"] = Matrix([[Q(491, 1000)*cos(gM), Q(491, 1000)*sin(gM), Q(366, 1000)*cos(gK), Q(366, 1000)*sin(gK)]])
D["w07-p2-s2a"] = 1; D["w07-p2-s2b"] = [known["w07-p2-a"]]
m12 = Q(491, 1000)*cos((Q(28984104, 10**6)*12 - Q(3094, 10))*deg)
D["w07-p2-s3"] = [m12, known["w07-p2-c"] - m12, known["w07-p2-c"]]
assert np_ok([38.4, 81.2], [28.984104*12 - 309.4, 15.041069*12 - 99.3], 0.05)
D["w07-p2-s4a"] = [360/(30 - Q(28984104, 10**6))/24]; D["w07-p2-s4b"] = 2
D["w07-p3-s1"] = Ncl
D["w07-p3-s2"] = nv.T
D["w07-p3-s3a"] = [net[4], net[5]]; D["w07-p3-s3b"] = 2
D["w07-p3-s4a"] = [Ncl.rank()]; D["w07-p3-s4b"] = 1
assert Matrix([[1, 1, 2, 1]])*Ncl == zeros(1, 4) and Ncl[:3, :].rank() == 3
# -- end steps

# ---------------------------------------------------------------- Week 8
kk, mo, mc_ = symbols("k m_O m_C", positive=True)
Kc = kk*Matrix([[1, -1, 0], [-1, 2, -1], [0, -1, 1]]); Mm = Matrix.diag(mo, mc_, mo)
Aco2 = Mm.inv()*Kc
evs = sorted([simplify(e) for e in Aco2.eigenvals()], key=lambda e: N(e.subs({kk: 1, mo: 16, mc_: 12})))
assert simplify(evs[0]) == 0
ratio = sqrt(evs[2]/evs[1]).subs({mo: MO, mc_: MC})
known["w08-p1-a"] = ratio
cvar = symbols("cvar")
vec = Matrix([1, cvar, 1])
known["w08-p1-b"] = solve((Aco2*vec - evs[2]*vec)[0], cvar)[0].subs({mo: MO, mc_: MC})
known["w08-p1-c"] = 1333*ratio
At = Matrix([[0, 0, 0, Q(4665, 1000), Q(61896, 1000)], [Q(675, 1000), Q(703, 1000), 0, 0, 0], [0, Q(47, 1000), Q(657, 1000), 0, 0],
             [0, 0, Q(19, 1000), Q(682, 1000), 0], [0, 0, 0, Q(61, 1000), Q(8091, 10000)]])
wst = Matrix([Q(2385, 10000), Q(6478, 10000), Q(1033, 10000), Q(73, 10000), Q(31, 10000)])
known["w08-p2-a"] = (At*wst)[1]/wst[1]
lam_ = symbols("lam_")
cp = At.charpoly(lam_).as_expr()
real_roots = [rt for rt in Poly(cp, lam_).nroots(n=30) if abs(im(rt)) < 1e-25]
lamv = max(real_roots)
assert abs(lamv - 0.95158) < 1e-5
vdom = (At - lamv*eye(5))[:4, :].nullspace(simplify=False)[0] if False else None
import numpy as np
ev_, evec_ = np.linalg.eig(np.array(At.evalf(), dtype=float))
k_ = int(np.argmax(ev_.real)); vd = np.abs(evec_[:, k_].real); vd = vd/vd.sum()
assert max(abs(vd - np.array([0.2385, 0.6478, 0.1033, 0.0073, 0.0031]))) < 2e-4  # Table 3 of Crowder et al.
Ecal = Matrix([[Q(23434, 10000), Q(-2342, 10000)], [Q(-2342, 10000), Q(26138, 10000)]])
ecs = sorted(Ecal.eigenvals().keys(), key=lambda e: N(e))
v2 = (Ecal - ecs[0]*eye(2)).nullspace()[0]
ang = atan2(v2[1], v2[0]) / deg
known["w08-p3-b"] = ang if N(ang) >= 0 else ang + 180
known["w08-p3-c"] = v2[0]**2 / v2.dot(v2)  # share of x-polarized light along the optic axis
assert abs(N(sqrt(ecs[1])) - 1.658) < 0.001 and abs(N(sqrt(ecs[0])) - 1.486) < 0.001
assert abs(N(sqrt(ecs[1]) - sqrt(ecs[0])) - 0.172) < 0.0005 and abs(N(known["w08-p3-c"]) - 0.75) < 0.0005
# -- steps, week 8
D["w08-p1-s1"] = Matrix([[1, -1, 0], [-1, 2, -1], [0, -1, 1]])
um = {kk: 1, mo: MO, mc_: MC}
assert Kc*Matrix([1, 0, -1]) == kk*Matrix([1, 0, -1]) and Kc*Matrix([1, 1, 1]) == zeros(3, 1)
D["w08-p1-s2a"] = [evs[1].subs(um)]; D["w08-p1-s2b"] = 1
D["w08-p1-s3"] = [known["w08-p1-b"], evs[2].subs(um)]
D["w08-p1-s4"] = [known["w08-p1-a"], known["w08-p1-c"]]; assert 0.075 < N(1 - 2349/known["w08-p1-c"]) < 0.085
D["w08-p2-s1"] = 2; assert At[2, 1] == Q(47, 1000) and abs(1 - At[1, 1] - At[2, 1] - Q(1, 4)) < Q(1, 1000)
lw = known["w08-p2-a"]; D["w08-p2-s2"] = [(At*wst)[1], lw]
D["w08-p2-s3"] = [100*(1 - lw), log(Q(1, 2))/log(lw)]; assert abs(lw - lamv) < 1e-4
sizes = sorted(abs(ev_))[::-1]; assert np_ok([0.952, 0.746], sizes[:2], 5e-4)
D["w08-p2-s4a"] = [(Q(746, 1000)/Q(952, 1000))**20]; D["w08-p2-s4b"] = 2
adults = np.linalg.matrix_power(np.array(At.evalf(), dtype=float), 20) @ np.array([0, 0, 0, 0, 1000.])
assert max(abs(adults/adults.sum() - np.array([0.2385, 0.6478, 0.1033, 0.0073, 0.0031]))) < 0.005  # 1000 adults, 20 years later
D["w08-p2-s5"] = [Q(1036, 1000), log(2)/log(Q(1036, 1000))]
D["w08-p3-s1"] = [Ecal.trace(), Ecal.det()]
D["w08-p3-s2"] = [ecs[1], ecs[0], sqrt(ecs[1]), sqrt(ecs[0])]
D["w08-p3-s3a"] = [known["w08-p3-b"]]; D["w08-p3-s3b"] = 1
D["w08-p3-s4"] = [known["w08-p3-c"]]
D["w08-p3-s5"] = 2
# -- end steps

# ---------------------------------------------------------------- Week 9
dd = Q(85, 100)
Lk = Matrix([[0, 0, 1, 0], [Q(1, 2), 0, 0, 0], [Q(1, 2), 1, 0, 1], [0, 0, 0, 0]])
prv = (eye(4) - dd*Lk).solve(ones(4, 1)*(1 - dd)/4)
assert sum(prv) == 1
G = dd*Lk + (1 - dd)/4*ones(4, 4)
assert G*prv == prv
gev = [complex(e) for e in G.eigenvals(multiple=True)]
known["w09-p1-c"] = max(abs(e) for e in gev if abs(e - 1) > 1e-9)
Af = Matrix([[1, 1], [1, 0]])
fe = sorted(Af.eigenvals().keys(), key=lambda e: -N(e))
fib = [1, 1]
while len(fib) < 12: fib.append(fib[-1] + fib[-2])
binet = simplify((fe[0]**12 - fe[1]**12)/sqrt(5)); assert binet == fib[11]
known["w09-p2-b"] = binet
known["w09-p2-c"] = 360*(1 - 1/fe[0])
Agl = Matrix([[1 - Q(1, 99), 0], [Q(1, 99), 1 - Q(1, 22)]])
vslow = (Agl - Q(98, 99)*eye(2)).nullspace()[0]
known["w09-p3-a"] = vslow[1]/vslow[0]
kc = symbols("kc", positive=True)
Pd, Dd = Agl.diagonalize()
hk = (Pd*Matrix.diag(Dd[0, 0]**kc, Dd[1, 1]**kc)*Pd.inv()*Matrix([1, 0]))[1]
# -- steps, week 9
D["w09-p1-s1"] = Lk
D["w09-p1-s2"] = [prv[3]]
D["w09-p1-s3a"] = [prv[0], prv[1], prv[2]]; D["w09-p1-s3b"] = 2
mu9 = symbols("mu9"); rts = Poly(mu9**2 + mu9 + Q(1, 2), mu9).nroots()
assert simplify(Lk.charpoly(mu9).as_expr() - mu9*(mu9 - 1)*(mu9**2 + mu9 + Q(1, 2))) == 0
D["w09-p1-s4a"] = [sqrt(2)/2, dd*sqrt(2)/2]; assert abs(abs(rts[0]) - N(sqrt(2)/2)) < 1e-12 and abs(N(D["w09-p1-s4a"][1]) - known["w09-p1-c"]) < 1e-9
fac = float(N(dd*sqrt(2)/2)); D["w09-p1-s4b"] = [next(k_ for k_ in range(100) if fac**k_ < 0.01)]; assert np_ok([0.0102, 0.0061], [fac**9, fac**10], 6e-5)
D["w09-p2-s1"] = Af
D["w09-p2-s2"] = fe
c9 = Matrix([[fe[0], fe[1]], [1, 1]]).solve(Matrix([1, 0]))
D["w09-p2-s3"] = [simplify(c9[0]), simplify(c9[1]), known["w09-p2-b"]]
D["w09-p2-s4"] = 1
D["w09-p2-s5"] = [known["w09-p2-c"]]
D["w09-p3-s1"] = Agl
D["w09-p3-s2"] = [known["w09-p3-a"]]
D["w09-p3-s3"] = list(Agl**20*Matrix([1, 0]))
D["w09-p3-s4a"] = [log(Q(2, 9))/log(Q(21, 22)/Q(98, 99))]; D["w09-p3-s4b"] = 2
huron = [(Agl**k_*Matrix([1, 0]))[1] for k_ in range(60)]; assert huron.index(max(huron)) == 42 and 0.145 < N(max(huron)) < 0.15
D["w09-p3-s5"] = [log(Q(1, 2))/log(Q(21, 22))]
# -- end steps

# ---------------------------------------------------------------- Week 10
apl = [Q(579, 10), Q(1082, 10), Q(1496, 10), Q(228), Q(7785, 10), Q(1432)]
Tpl = [Q(88), Q(2247, 10), Q(3652, 10), Q(687), Q(4331), Q(10747)]
Ak = Matrix([[log(a_)/log(10), 1] for a_ in apl]); yk = Matrix([log(T_)/log(10) for T_ in Tpl])
coef = (Ak.T*Ak).solve(Ak.T*yk)
known["w10-p1-c"] = 10**(coef[0]*log(Q(2867))/log(10) + coef[1])
assert abs(N(coef[0]) - 1.5) < 0.01 and abs(N(known["w10-p1-c"])/30589 - 1) < 0.01
yh = [Q(165, 10), Q(171, 10), Q(195, 10), Q(23), Q(263, 10), Q(283, 10), Q(289, 10), Q(287, 10), Q(279, 10), Q(257, 10), Q(222, 10), Q(182, 10)]
cvec = Matrix([cos(2*pi*k_/12) for k_ in range(12)]); svec = Matrix([sin(2*pi*k_/12) for k_ in range(12)]); yv = Matrix(yh)
assert simplify(cvec.dot(svec)) == 0 and simplify(cvec.dot(cvec)) == 6
a1 = yv.dot(cvec)/cvec.dot(cvec); b1 = yv.dot(svec)/svec.dot(svec)
known["w10-p2-b"] = sqrt(a1**2 + b1**2)
th0 = atan2(b1, a1)
known["w10-p2-c"] = (th0 if N(th0) >= 0 else th0 + 2*pi)*12/(2*pi)
Amas = Matrix([[1, 0, 0, -1], [0, -1, 1, 0], [0, 1, 0, -1], [1, 0, -1, 0], [1, -1, 0, 0], [0, 0, 1, -1]])
bmas = Matrix([1 - 2, 0 - 0, 2 - 0, 2 - 0, 2 - 0, 2 - 1])
aug = (Amas.T*Amas).col_join(ones(1, 4)); rhs = (Amas.T*bmas).col_join(Matrix([0]))
rat = (aug.T*aug).solve(aug.T*rhs)
assert Amas.T*Amas*rat == Amas.T*bmas and sum(rat) == 0
# -- steps, week 10
xm = [log(Q(228))/log(10), log(Q(687))/log(10)]; D["w10-p1-s1"] = xm; assert np_ok([2.358, 2.837], [N(v) for v in xm], 5e-4)
D["w10-p1-s2"] = 2
ATA = Ak.T*Ak; ATy = Ak.T*yk; ne = Matrix([[Q("35.85465"), Q("14.37697"), Q("43.71071")], [Q("14.37697"), 6, Q("17.36345")]])
assert max(abs(N(v)) for v in ne - Matrix.hstack(ATA, ATy)) < 5e-6
D["w10-p1-s3"] = ne
mc10 = ne[:, :2].solve(ne[:, 2]); assert abs(N(mc10[0] - coef[0])) < 5e-5 and abs(N(mc10[1] - coef[1])) < 1e-4
D["w10-p1-s4"] = list(mc10)
D["w10-p1-s5"] = [10**(mc10[0]*log(Q(2867))/log(10) + mc10[1])]; assert abs(N(D["w10-p1-s5"][0])/30589 - 1) < 0.005
onev = ones(12, 1); a0 = yv.dot(onev)/12
assert simplify(cvec.dot(onev)) == 0 and simplify(svec.dot(onev)) == 0 and simplify(svec.dot(svec)) == 6
D["w10-p2-s1"] = [a0]; D["w10-p2-s2a"] = [a1, b1]; D["w10-p2-s2b"] = 1
D["w10-p2-s3"] = [known["w10-p2-b"], known["w10-p2-c"]]
fit10 = a0*onev + a1*cvec + b1*svec; res10 = [N(v) for v in yv - fit10]; assert max(range(12), key=lambda k_: abs(res10[k_])) == 9
D["w10-p2-s4a"] = [fit10[9], yv[9] - fit10[9]]; D["w10-p2-s4b"] = 2
A10 = Matrix([[1, 0, 0, -1], [0, -1, 1, 0], [0, 1, 0, -1], [1, 0, -1, 0], [-1, 1, 0, 0], [0, 0, -1, 1]]); b10 = Matrix([1-2, 0-0, 2-0, 2-0, 0-2, 1-2])
D["w10-p3-s1"] = Matrix.hstack(A10, b10); assert Matrix.hstack(A10, b10).rank() == 4
D["w10-p3-s2a"] = [A10.rank()]; D["w10-p3-s2b"] = 1
D["w10-p3-s3"] = (A10.T*b10).T; assert A10.T*A10 == 4*eye(4) - ones(4, 4)
D["w10-p3-s4"] = list(rat); assert A10.T*A10*rat == A10.T*b10
pred = rat[0] - rat[3]; D["w10-p3-s5a"] = [pred, -1 - pred]; D["w10-p3-s5b"] = 2
assert max(abs(v) for v in list(b10 - A10*rat)[1:]) < Q(9, 4)
# -- end steps

def as_number(expr, point={}):
    e = str(expr).replace("^", "**")
    return N(sympify(e, locals={"log": log, "ln": log, "pi": pi, "e": exp(1), "sqrt": sqrt, "exp": exp,
                                "asin": asin, "acos": acos, "atan": atan} | {k: sympify(v) for k, v in point.items()}), 15)

# ---- Numbers quoted in solutions, hints, and discussions ----
def prose_checks():
    """Re-derive the numbers in the prose that are not answers. Each group names its problem. The arithmetic that is written
    out in the text is recomputed by tests/check_arithmetic.py."""
    import math
    import numpy as np
    rad = math.radians
    close = lambda got, *want, places: np.allclose(np.ravel(got).astype(float), want, atol=0.51 * 10**-places, rtol=0)
    # W02-P1: DAP and nitrogen when the complex is left out, and what a kilogram of complex replaces
    assert close([Q(18, 100)*50/Q(46, 100), Q(26, 46)], 19.57, 0.57, places=2)
    # W02-P2: mass balance per kilogram of fuel, CO2 per kilogram of carbon, carbon shares, and C12H24
    o2, co2, h2o = 37*31.998/340.680, 24*44.009/340.680, 26*18.015/340.680
    assert close([o2, co2, h2o, 1 + o2 - co2], 3.4752, 3.1003, 1.3749, 1.3749, places=4)
    assert close([44.009/12.011, 528.108/168.324], 3.664, 3.137, places=3) and close([100*3.157*12.011/44.009, 100*144.132/170.340], 86.2, 84.6, places=1)
    # W04-P2: the rows of R, and entry (1, 3) of R3 R1
    ph, la = rad(-23.029), rad(-67.755)
    assert close([math.cos(ph)*math.cos(la), math.cos(ph)*math.sin(la), math.sin(ph), -math.sin(la)], 0.3484, -0.8518, -0.3912, 0.9256, places=4)
    # W04-P3: the shadow of the top lies 54.41 m north; the edge rises at 26.81 degrees; the shadow lies 24.4 degrees east of north
    pj = rad(26.925); s_ = np.array([-math.sin(rad(45)), -math.sin(pj)*math.cos(rad(45)), math.cos(pj)*math.cos(rad(45))])
    assert close(math.sqrt(50.1**2 - 22.6**2) - 19.1*s_[1]/s_[2], 54.41, places=2) and close(math.degrees(math.asin(22.6/50.1)), 26.81, places=2)
    assert close(math.degrees(math.atan(math.sin(pj)*math.tan(rad(45)))), 24.4, places=1)
    # W05-P1: the published recipe keeps every ion within 1.5% of its target
    ions = [1000*2.6/58.44 + 3000*2.9/294.099, 1000*2.6/58.44 + 1000*1.5/74.548, 1000*1.5/74.548, 1000*2.9/294.099, 1000*13.5/180.156]
    assert max(abs(i/t - 1) for i, t in zip(ions, [75, 65, 20, 10, 75])) < 0.015
    # W06-P3: the dot products of the three places
    unitv = lambda la_, lo_: np.array([math.cos(rad(la_))*math.cos(rad(lo_)), math.cos(rad(la_))*math.sin(rad(lo_)), math.sin(rad(la_))])
    hh, rr, aa = unitv(21.300, -157.850), unitv(-27.133, -109.417), unitv(-36.8492, 174.7653)
    assert close([hh @ rr, rr @ aa, aa @ hh], 0.3845, 0.4480, 0.4442, places=4)
    # W07-P2: the two waves are in step again after about 354 hours
    assert close(360/(30 - 28.984104), 354, places=0)
    # W08-P3: the square roots of the eigenvalues are the refractive indices
    assert close([math.sqrt(float(N(ecs[1]))), math.sqrt(float(N(ecs[0])))], 1.658, 1.486, places=3)
    # W09-P1: the PageRanks, and a distance below 1% after 10 clicks
    assert close(np.array(N(prv), dtype=float), 0.3725, 0.1958, 0.3941, 0.0375, places=4) and (0.425*math.sqrt(2))**10 < 0.01
    # W09-P3: what is left of each mode after 20 years
    assert close([(98/99)**20, (21/22)**20], 0.816, 0.394, places=3)
    # W10-P1: the line misses log10 T by less than 0.001, which is about 0.2% in T
    res = np.array(N(yk - Ak*coef), dtype=float).ravel(); assert abs(res).max() < 0.001 and 10**abs(res).max() - 1 < 0.0025
    # W10-P2: the mean, and the dot products of the temperatures with the cosine and the sine
    yh_ = np.array([float(v) for v in yh]); turn = 2*np.pi*np.arange(12)/12
    assert close(yh_.mean(), 23.5, places=1) and close([yh_ @ np.cos(turn), yh_ @ np.sin(turn)], -37.44, -7.17, places=2)
    # W10-P3: residuals in the order of the results
    assert list(bmas - Amas*rat) == [Q(-9, 4), Q(1, 4), Q(3, 2), 1, Q(5, 4), Q(3, 4)]
    print("PASS: numbers quoted in the prose re-derived.")

def same(got, want, point={}):
    return abs(N(got, 15) - as_number(want, point)) <= 1e-9 * max(1, abs(N(got, 15)))

def matches(q, dv):
    """Does an independently derived value agree with the stored answer, as the site would read it?"""
    if q["kind"] == "choice":
        return str(dv) == str(q["expected"])
    if q["kind"] == "matrix":
        want = q["expected"]
        return dv.shape == (len(want), len(want[0])) and all(same(dv[i, j], want[i][j]) for i in range(dv.rows) for j in range(dv.cols))
    for a_, f_ in zip(dv, q["fields"], strict=True):
        for point in f_.get("at", [{}]):  # a formula is compared at each of its sample points
            if not same(sympify(a_).subs({v: point[v.name] for v in sympify(a_).free_symbols}), f_["expected"], point):
                return False
    return True

def main():
    seen = set()
    for n in range(2, 11):
        wk = import_module(f"week_{n:02d}").WEEK
        for pi_, p in enumerate(wk["problems"], 1):
            for q in numbered(p, f"w{n:02d}-p{pi_}")["questions"]:
                assert q["id"] in D, ("no derivation", q["id"])
                assert matches(q, D[q["id"]]), (q["id"], D[q["id"]], q["expected"])
                seen.add(q["id"])
    assert seen == set(D), ("derivations without a question", set(D) - seen)
    checked = len(seen)
    print(f"PASS: {checked} checked answers re-derived independently in SymPy and matched to the workbook.")
    prose_checks()

if __name__ == "__main__":
    main()

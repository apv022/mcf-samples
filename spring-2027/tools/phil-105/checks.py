# Checks run by verify.py (executed in its namespace). One block per chapter.
# ===== start =====
D='diagnostic'
num(D,'d1',F(15,100)*240); num(D,'d2',F(10,40)*100); mc(D,'d3',f'{30-20} percentage points',f'{F(10,20)*100}% increase'); num(D,'d4',F(3,8)*100)
t=[12,15,18,20,60]; num(D,'d5',F(sum(t),5)); num(D,'d6',sorted(t)[2]); num(D,'d7',F(60,4)/3); num(D,'d8',F(8,20))
# ===== arguments =====
def surviving(lines,dead): return sum(1 for l in lines if dead not in l)
num('argument-maps','p4',surviving([{1,2},{3},{5}],2)); num('arguments-review','r8',surviving([{3,4},{5}],4))
edges={3:[{1,2}],6:[{3},{4,5}]}; num('argument-maps','c3',sum(1 for c in edges if any(c in s for v in edges.values() for s in v)))
# ===== standards =====
opts('argument-forms','c3',lambda s:{'P or Q. Not Q. So P.':valid(['P \\lor Q','\\neg Q'],'P'),
 'If P then Q. If Q then R. Not R. So not P.':valid(['P\\to Q','Q\\to R','\\neg R'],'\\neg P'),'If not P then Q. Not Q. So P.':valid(['\\neg P\\to Q','\\neg Q'],'P'),
 'If P then Q. If R then Q. Q. So P or R.':valid(['P\\to Q','R\\to Q','Q'],'P\\lor R'),'If P then Q. Not P. So not Q.':valid(['P\\to Q','\\neg P'],'\\neg Q')}[s])
forms={'Modus ponens':(['P\\to Q','P'],'Q'),'Modus tollens':(['P\\to Q','\\neg Q'],'\\neg P'),'Affirming the consequent':(['P\\to Q','Q'],'P'),'Denying the antecedent':(['P\\to Q','\\neg P'],'\\neg Q')}
assert {k:valid(*v) for k,v in forms.items()}=={'Modus ponens':True,'Modus tollens':True,'Affirming the consequent':False,'Denying the antecedent':False}
mc('argument-forms','p2','No','affirms the consequent') if not valid(['\\neg C\\to D','D'],'\\neg C') else bad.append('forms p2')
mc('argument-forms','p3','Invalid','both') if not valid(['C\\lor B','C'],'\\neg B') else bad.append('forms p3')
mc('argument-forms','p4',"isn't at the party") if valid(['S\\to P','P\\to A'],'\\neg A\\to\\neg S') and not valid(['S\\to P','P\\to A'],'A\\to S') and not valid(['S\\to P','P\\to A'],'A') and not valid(['S\\to P','P\\to A'],'\\neg S\\to\\neg A') else bad.append('forms p4')
mc('argument-forms','c1','Modus tollens, valid') if valid(['P\\to I','\\neg I'],'\\neg P') else bad.append('forms c1')
mc('argument-forms','c4','only if') if valid(['C\\to W','W\\to C','W'],'C') and not valid(['C\\to W','\\neg W\\to\\neg C','W'],'C') else bad.append('forms c4')
assert valid(['P\\lor R','P\\to Q','R\\to S'],'Q\\lor S') and valid(['U\\to C','\\neg C','\\neg U\\to S'],'S')
opts('necessary-sufficient','c3',lambda s:equiv({'The light is red only if the door is locked.':'R\\to L','If the door is not locked, the light is not red.':'\\neg L\\to\\neg R','The door is locked whenever the light is red.':'R\\to L','The door is locked only if the light is red.':'L\\to R','If the light is not red, the door is not locked.':'\\neg R\\to\\neg L'}[s],'R\\to L'))
faces={'A':[(1,e) for e in(0,1)],'K':[(0,e) for e in(0,1)],'4':[(v,1) for v in(0,1)],'7':[(v,0) for v in(0,1)]}
num('necessary-sufficient','c4',sum(1 for h in faces.values() if any(v and not e for v,e in h)))
assert equiv('P\\to Q','\\neg Q\\to\\neg P') and not equiv('P\\to Q','Q\\to P')
for n_,ok in ((10,1),(15,0)): assert (n_%10==0)==bool(ok) and n_%5==0
S='standards-review'
ps=['P\\to Q','Q\\to R','\\neg R']; num(S,'r14',sum(valid(ps,c) for c in('\\neg Q','\\neg P','P\\lor\\neg R','R\\to P')))
mc(S,'r5','X is necessary for Z') if valid(['Y\\to X','Z\\to Y'],'Z\\to X') and not valid(['Y\\to X','Z\\to Y'],'X\\to Z') else bad.append('sr r5')
mc(S,'r8','Modus tollens, valid') if valid(['D\\to(C\\lor B)','\\neg C\\land\\neg B'],'\\neg D') and not valid(['D\\to(C\\lor B)','\\neg C'],'\\neg D') else bad.append('sr r8')
mc(S,'r9','affirms the consequent') if not valid(['(S\\lor O)\\to D','D'],'S\\lor O') else bad.append('sr r9')
tf(S,'r10',valid(['P','\\neg P'],'Q')); assert valid(['A\\to F','\\neg F'],'\\neg A')
r4={'The motor runs if the battery is charged.':'B\\to M','The motor runs only if the battery is charged.':'M\\to B','The motor runs unless the battery is charged.':'\\neg B\\to M',"The motor doesn't run if the battery is charged.":'B\\to\\neg M'}
f4={'If B then M.':'B\\to M','If M then B.':'M\\to B','If not B then M.':'\\neg B\\to M','If B then not M.':'B\\to\\neg M'}
rec(S,'r4',all(equiv(r4[k],f4[v]) for k,v in pairs(S,'r4').items()))
# ===== formal logic =====
T='truth-tables'
sym={'It is windy but not raining.':'W\\land\\neg R','It is neither rainy nor windy.':'\\neg(R\\lor W)',"It isn't both rainy and windy.":'\\neg R\\lor\\neg W','It rains only if it is windy.':'\\neg W\\to\\neg R','It rains if it is windy.':'\\neg R\\to\\neg W'}
rec(T,'p1',all(equiv(sym[k],tex(v)) for k,v in pairs(T,'p1').items()))
num(T,'p2',2**5); num(T,'p3',sum(table('\\neg(P\\lor Q)'))); mc(T,'p4','is positive and','not ill') if equiv('\\neg(P\\to I)','P\\land\\neg I') and not any(equiv('\\neg(P\\to I)',x) for x in('P\\to\\neg I','\\neg P\\to\\neg I','\\neg I')) else bad.append('tt p4')
mc(T,'p5',str(parse('(A\\to B)\\lor(B\\to C)')(dict(A=True,B=False,C=False)))); opts(T,'p6',lambda s:kind(tex(s))=='Tautology')
mc(T,'c1','\\neg F\\to B'); opts(T,'c1',lambda s:equiv(tex(s),'F\\lor B')); num(T,'c2',sum(not x for x in table('(P\\land Q)\\to R'))); opts(T,'c3',lambda s:equiv(tex(s),'\\neg(P\\land\\neg Q)'))
rec(T,'c4',all(kind(tex(k))==v for k,v in pairs(T,'c4').items())); opts(T,'c5',lambda s:equiv(tex(s),'\\neg F\\land\\neg D'))
V='table-validity'
def assign(s): return {a:b=='true' for a,b in re.findall(r'\$?([A-Z])\$? (true|false)',s)}
def is_bad(ps,c,v): return all(parse(p)(v) for p in ps) and not parse(c)(v)
mc(V,'p1','Valid','only row') if valid(['P\\lor Q','\\neg P'],'Q') and sum(1 for v in rows('P\\lor Q') if (v['P'] or v['Q']) and not v['P'])==1 else bad.append('tv p1')
opts(V,'p2',lambda s:is_bad(['P\\to Q','R\\to Q','Q'],'P\\lor R',assign(s)))
mc(V,'p3','Valid') if valid(['P\\to(Q\\land R)','\\neg R'],'\\neg P') else bad.append('tv p3')
num(V,'p4',len(badrows(['P\\lor Q','Q\\lor R'],'Q'))); assert valid(['A\\to B','\\neg B\\lor C'],'A\\to C')
mc(V,'p6','Invalid','S and O false and L true') if badrows(['S\\to L','O\\to L','\\neg S\\land\\neg O'],'\\neg L')==[dict(L=True,O=False,S=False)] else bad.append('tv p6')
mc(V,'c1','P false, Q false') if badrows(['\\neg(P\\land Q)','\\neg P'],'Q')==[dict(P=False,Q=False)] else bad.append('tv c1')
opts(V,'c2',lambda s:valid(*seq(s)))
assert valid(['O\\to F','F\\to R','\\neg R'],'\\neg O') and badrows(['C\\to(T\\lor L)','\\neg L','T'],'C')==[dict(C=False,L=False,T=True)]
C='categorical-venn'
def imm(s): return syl({'No reptiles are mammals. So no mammals are reptiles.':'E SP / E PS','Some poets are nurses. So some nurses are poets.':'I SP / I PS','All nurses are employees. So all employees are nurses.':'A SP / A PS','Some machines are not computers. So some computers are not machines.':'O SP / O PS','All entries received by email were read. So some entries were received by email.':'A SP / I SS','All squares are rectangles. So all non-rectangles are non-squares.':'A SP / A SP'}[s])
opts(C,'p4',imm); tf(C,'c3',syl('I SP / O SP'))
assert not syl('A SP / I SP') and not syl('A SP / A PS') and syl('A SP, I SS / I SP')
Y='syllogisms'
def vv(l,q,spec,*subs):
    ok=syl(spec); word=keytext(Q[l,q])[0]
    rec(l,q,(('nvalid' in word)!=ok) and (ok==('Valid' in word or 'alid:' in word and 'nvalid' not in word)),f'{spec} valid={ok} key {word[:40]}')
    rec(l,q,all(x in word for x in subs),str(subs))
rec(Y,'p1',{int(d) for d in re.findall(r'\d',keytext(Q[Y,'p1'])[0])}==shaded('E SM'))
vv(Y,'p2','E MP, A SM / E SP'); vv(Y,'p3','I SM, I MP / I SP','invalid'); vv(Y,'p4','A PM, E SM / E SP','Valid','first premise is false')
opts(Y,'p5',lambda s:syl(english(s))); vv(Y,'p6','A MP, I SM / I SP','Valid'); vv(Y,'c1','A SM, A PM / A SP','invalid','still possible'); vv(Y,'c2','I SM, E MP / O SP')
for f,k in(('E SP','No otters'),('A PS','All amphibians'),('O PS','Some amphibians'),('I SM','Some otters')): assert syl('E PM, A SM / '+f)==(k=='No otters')
mc(Y,'c3','No otters'); num(Y,'c4',len(shaded('A PM, E MS')))
assert syl('A SM, A MP / A SP') and not syl('A SM, A PM / A SP') and syl('A MP, I MS / I SP') and not syl('I MP, I MS / I SP') and shaded('A SM')=={1,2} and shaded('E MP')=={5,6} and shaded('A MP')=={4,7} and shaded('A PM')=={2,3}
allf=[(a,x) for a in 'AEIO' for x in('MP','PM')]; alls=[(a,x) for a in 'AEIO' for x in('SM','MS')]
val=[(a,b,c) for a in allf for b in alls for c in 'AEIO' if syl(f'{a[0]} {a[1]}, {b[0]} {b[1]} / {c} SP')]
assert len(val)==15 # the fifteen unconditionally valid moods and figures
for a,b,c in val:
    assert not(a[0] in 'IO' and b[0] in 'IO') and not(a[0] in 'EO' and b[0] in 'EO') and ((a[0] in 'EO' or b[0] in 'EO')==(c in 'EO')) and not(a[0] in 'AE' and b[0] in 'AE' and c in 'IO')
L='logic-review'
mc(L,'r1','\\neg(T\\land C)\\land(T\\lor C)'); opts(L,'r1',lambda s:equiv(tex(s),'T\\leftrightarrow\\neg C')); num(L,'r2',sum(table('P\\leftrightarrow\\neg Q')))
mc(L,'r3','or both') if equiv('\\neg(\\neg P\\land\\neg V)','P\\lor V') else bad.append('lr r3')
mc(L,'r4','Valid') if valid(['A\\lor B','A\\to C','B\\to D','\\neg C'],'D') else bad.append('lr r4')
mc(L,'r5',"grant isn't renewed",'with other money') if badrows(['G\\to T','G\\to M','M'],'T')==[dict(G=False,M=True,T=False)] else bad.append('lr r5')
opts(L,'r6',lambda s:equiv(*[tex(p) for p in s.split(' and ')]))
vv(L,'r8','E MP, I SM / O SP','not paid'); vv(L,'r9','A SM, I MP / I SP','Invalid','line'); assert syl('A MP, I SM / I SP')
tf(L,'r12',all(valid([p],'R\\lor\\neg R') for p in('P','\\neg P','P\\land\\neg P'))); num(L,'r14',len({1,2,4,5}-shaded('A SM, E PM')))
assert valid(['D\\to W','\\neg W'],'\\neg D')
# ===== language, fallacies =====
mc('rhetoric-loaded-language','p4','Clinic X',f'{100-10}%')
num('fallacies-presumption','p4',F(9,10)**5); num('fallacies-review','r7',F(7,10)*F(1,2)*F(2,5)*100); assert round(.8**4,2)==.41
mc('fallacies-review','r14','form is valid','doubtful') if valid(['I\\to T','\\neg T'],'\\neg I') else bad.append('fr r14')
# ===== generalizing =====
G='sampling'; m=lambda n:100/sqrt(n)
num(G,'p1',m(1600)); num(G,'p2',4*500); num(G,'c1',m(100)); rec(G,'c2',abs(m(1000)-3.16)<.01 and 'nearly the same' in keytext(Q[G,'c2'])[0])
assert [round(m(n),1) for n in(100,400,1000,2500,10000)]==[10,5,3.2,2,1] and round(m(9000))==1 and F(88,100)*9000==7920
I='interpreting-statistics'
num(I,'p1',(F(10,200)-F(6,200))/F(10,200)*100); num(I,'p2',1/(F(10,200)-F(6,200)))
pay=[38,40,41,42,45,47,160]; mc(I,'p3',f'{sorted(pay)[3]} 000',f'{sum(pay)//7} 000'); assert sum(pay)==59*7
num(I,'p4',200*F(125,100)*F(75,100)); num(I,'c1',(F(3,5000)-F(1,5000))*10000); mc(I,'c2',f'{F(101-97,98-97)} times'); num(I,'c3',F(20*70+40,20))
day={'m':(72,90),'n':(5,10)}; eve={'m':(9,10),'n':(54,90)}; r=lambda d,k:F(*d[k]); tot=lambda d:F(d['m'][0]+d['n'][0],d['m'][1]+d['n'][1])
facts={'among majors':r(eve,'m')>r(day,'m'),'among non-majors':r(eve,'n')>r(day,'n'),'higher overall':tot(day)>tot(eve)}
opts(I,'p6',lambda s:next((v for k,v in facts.items() if k in s),False))
assert F(360,1000)==F(36,100) and F(740,1000)==F(74,100) and F(90,100)>F(720,900) and F(270,900)>F(20,100)
assert round(1/(F(8,1000)-F(2,1000)))==167 and F(6,8)==F(3,4) and F(9*40+140,10)==50 and F(9*40+190,10)==55
R='generalizing-review'
num(R,'r1',36+m(900),.002); num(R,'r3',F(12-8,8)*100); mc(R,'r4','60% to 66%'); num(R,'r5',1/(F(50,1000)-F(45,1000))); num(R,'r9',F(30-24,60)*100)
assert round(196*sqrt(.36*.64/900),1)==3.1
# ===== causes =====
C1='correlation-causation'; num(C1,'p5',(F(50,200)-F(30,120))*100); assert F(300-210,300)==F(30,100)
def joint(l,q,effect='yes'):
    """factors whose column matches the effect column in the prompt's table"""
    t=[[c.strip() for c in r.strip('|').split('|')] for r in Q[l,q]['prompt'].split('\n') if r.startswith('|')]; h,b=t[0],t[2:]
    return h[1:-1],[f for i,f in enumerate(h[1:-1],1) if all((r[i]=='yes')==(r[-1]==effect) for r in b)],b
M='mills-methods'
h,j,b=joint(M,'p2'); mc(M,'p2',*j); assert len(j)==1
h,j,b=joint(M,'c2','failed'); assert j==['Old browser'] and any(r[1]=='yes' and r[-1]!='failed' for r in b) and any(r[1]=='no' and r[-1]=='failed' for r in b) and any(r[3]=='no' and r[-1]=='failed' for r in b) and any(r[3]=='yes' and r[-1]!='failed' for r in b)
h,j,b=joint('causes-review','r3'); assert j==['Heat lamp']; mc('causes-review','r3','heat lamp')
num(M,'p5',900-(310+45+60+85+100)); assert 300-80-60==160
X='designing-experiments'
num(X,'p2',F(1,comb(8,4))); num(X,'p3',1-F(95,100)**10); mc(X,'c4',f'About {F(5,100)*100}, and every'); assert comb(6,3)==20 and round(1-.95**20,2)==.64
num('causes-review','r2',(F(66,120)-F(45,100))*100); num('causes-review','r7',F(95,100)**6)
# ===== probability =====
def ppv(b,se,fp): return F(b)*F(se)/(F(b)*F(se)+(1-F(b))*F(fp))
def upd(p,*lr):
    o=F(p)/(1-F(p))
    for x in lr: o*=F(x)
    return o/(1+o)
R='probability-rules'
num(R,'p1',F('0.4')+F('0.5')-F('0.3')); num(R,'p2',1-F(3,4)**5); rec(R,'p4',keytext(Q[R,'p4'])==['1/2']); assert F(1,2)**6==F(1,64); num(R,'p5',F(5,8)*F(4,7)); mc(R,'p6',f'{float(F(9,10)**3)*100:.0f}%'); num(R,'c1',100-(45+35-10)); num(R,'c3',F(99,100)**20)
assert F(6,10)+F(3,10)-F(2,10)==F(7,10) and 1-F(9,10)**3==F(271,1000) and round(1-.9**10,2)==.65
B='base-rates'
num(B,'p1',ppv('0.05','0.96','0.04')*100); num(B,'p2',10000*F(5,100)*F(4,100)); num(B,'p4',200000*F(1,20000)); num(B,'c1',ppv('0.1','0.7','0.2')); num(B,'c2',ppv('0.1','0.3','0.8')); mc(B,'c5',f"{float(ppv('0.15','0.8','0.2'))*100:.0f}%")
assert ppv('0.02','0.9','0.05')==F(18,67) and ppv('0.01','0.8','0.1')==F(8,107) and ppv('0.01','0.2','0.9')==F(2,893) and ppv('0.4','0.8','0.1')==F(320,380) and ppv(F(1,200),'0.99','0.01')==F(99,298)
Y1='bayes-updating'
num(Y1,'p1',F(75,25)); num(Y1,'p2',upd('0.1',10)); num(Y1,'p4',upd(F(1,5),6)); num(Y1,'c1',upd('0.25',3)); num(Y1,'c4',F(64,100)); mc(Y1,'c2',f"{float(upd('0.5',20))*100:.0f}%",f"{float(upd('0.05',20))*100:.0f}%")
assert upd('0.2',8)==F(2,3)==ppv('0.2','0.8','0.1') and upd('0.3',12)==F(36,43)==F(180,215) and round(float(upd('0.3',F(40,95))),2)==.15 and round(float(upd('0.3',F(40,95),F(40,95))),2)==.07
V1='probability-review'
num(V1,'r1',55+40-25); num(V1,'r2',F(25,40)*100); num(V1,'r3',1-F(15,100)**4); mc(V1,'r4',f'{float(1-F(5,6)**6)*100:.0f}%'); num(V1,'r5',ppv('0.03','0.9','0.02')*100); num(V1,'r6',upd('0.2',9))
opts(V1,'r8',lambda s:(lambda a:a[0]>a[1])([float(x) for x in re.findall(r'=([\d.]+)',s)])); num(V1,'r10',ppv('0.005','0.95','0.02')); num(V1,'r11',upd(ppv('0.005','0.95','0.02'),F(95,2)))
# ===== judgement =====
B1='cognitive-biases'
mc(B1,'p3','salesperson',f'{F(4,100)*5000} salespeople'); mc(B1,'c4',f'{10*F(16,10)} weeks'); assert F(5,40)*100==12.5 and F(6,40)*100==15 and F(40,100)*100==40
D1='confirmation-calibration'; num(D1,'p2',70-F(22,40)*100); num(D1,'c3',F(164,200)*100); assert round(sqrt(50*.9*.1))==2
U1='decisions-uncertainty'
num(U1,'p1',F(1000,400)+F(200,400)-5); num(U1,'p2',F(500,1100)); num(U1,'c1',F(6,10)*500-F(4,10)*200-210)
assert F(7,10)*20+F(3,10)*60==32 and F(9,10)*30+F(1,10)*40==31 and F(6,10)*2000-F(4,10)*500==1000 and F(56,100)*2000-F(44,100)*500==900 and F(8,100)*400==32 and F(1,1000)*50000==50 and F(1,2)*2100000==1050000
W='judgement-review'
num(W,'r2',75-F(36,60)*100); num(W,'r3',F(45000,2)-F(42000,2)); num(W,'r4',F(13,29)); num(W,'r13',F(130,2)); assert round(1-.99**30,2)==.26

"""Real bought parts of Monolith as lists of (solid, material). Boards: u = robot y, v = robot z, h = height above the board face.
The servo adapter is redrawn from Waveshare's own top view of the Bus Servo Adapter (A)."""
from models import *
import math
FX=6.25; DZ=1.4                       # board face, and how far both front boards sit above the first layout
def board(out,s=1,x=FX):
    def bx(u0,u1,v0,v1,h0,h1,m): a,b=sorted((x+s*h0,x+s*h1)); out.append((box(a,b,min(u0,u1),max(u0,u1),min(v0,v1),max(v0,v1)),m))
    def cy(u,v,r,h0,h1,m): out.append((cyl((x+s*h0,u,v),'x' if s>0 else '-x',r,h1-h0,seg=28),m))
    def tx(t,u,v,size,m='label',h=.03,rot=0):
        q=M.extrude(text(t,size*.95,'mono').rotate(math.degrees(rot)),.05); out.append((q.transform([[0,0,1,x+h],[1,0,0,u],[0,1,0,v]] if s>0 else [[0,0,-1,x-h],[-1,0,0,u],[0,1,0,v]]),m))
    return bx,cy,tx
def adapter():
    out=[]; bx,cy,tx=board(out); PX=lambda X:-1+(X-768)/11.05; PY=lambda Y:276+DZ-(Y-1386)/11.03
    PCB,CREAM,YEL,TG,STEEL,CAPB,IC,GREY,WHITE,DK,SOL='pcbk','cream','yel','tgreen','steel','capb','ic','greyd','label','dk','solder'
    def b(X0,X1,Y0,Y1,h0,h1,m,bev=0): bx(PX(X0),PX(X1),PY(Y1),PY(Y0),h0,h1,m)
    def t(s_,X,Y,px,m=None,rot=0,h=.03): tx(s_,PX(X),PY(Y),px/11.05,m or WHITE,h,rot)
    def frame(X0,X1,Y0,Y1,w=1.6):
        for a in((X0,X1,Y0,Y0+w),(X0,X1,Y1-w,Y1),(X0,X0+w,Y0,Y1),(X1-w,X1,Y0,Y1)): b(*a,0,.03,WHITE,0)
    b(768,1232,1386,1750,-1.6,0,PCB,.1)
    for X0,X1 in((829,935),(962,1077)):
        b(X0,X1,1386,1443,0,6.5,CREAM,.25); b(X0+9,X1-9,1392,1430,6.3,6.56,'creamdk',0); frame(X0-4,X1+3,1384,1447)
        if X0==829:
            for k in(-1,0,1): cy(PX((X0+X1)/2+k*28),PY(1410),.5,3,6.9,'steel')
        for k,l in((-1,'D'),(0,'V'),(1,'G')): t(l,(X0+X1)/2+k*28,1457,13)
    b(974,1065,1394,1428,6,9.6,CREAM,.25)
    for k in(-1,0,1): b(1019+k*28-7,1019+k*28+7,1400,1416,9.55,9.65,DK,0)
    b(1092,1178,1390,1417,0,2.5,IC)
    for k,l in((0,'TX'),(1,'RX'),(2,'GND')): b(1101+k*32,1108+k*32,1400,1407,2,8.5,STEEL,0); t(l,1101+k*32,1429,12)
    b(1113,1160,1440,1460,0,.03,WHITE,0); t('UART',1136,1450,13,PCB)
    frame(1098,1224,1468,1486); frame(1098,1224,1484,1503); t('A',1106,1477,11); t('B',1106,1494,11); t('UART~SERVO',1169,1477,12); t('USB~SERVO',1169,1494,12)
    b(1137,1195,1505,1595,0,2.5,IC)
    for X in(1150,1182):
        b(X-13,X+13,1511,1569,2.5,8.5,YEL,.4); b(X-4,X+4,1522,1558,8.4,8.56,DK,0); b(X-3,X+3,1581,1587,2,8.5,STEEL,0)   # position A = UART to servo, because the ESP32 drives the bus
    for X in(1111,1217):
        t('A',X,1528,15); t('B',X,1560,15)
    t('DC 9~12.6V',877,1577,14)
    b(825,925,1720,1762,0,11,IC,.5)
    b(828,922,1600,1722,0,6,IC,.3); b(858,892,1597,1606,0,3,STEEL); b(925,936,1620,1662,0,2.5,STEEL)
    b(960,1042,1684,1760,0,8,TG,.3); b(960,1042,1700,1748,7.9,10,TG,.4)
    for X in(982,1020):
        cy(PX(X),PY(1724),1.55,9.6,10.05,'steel'); b(X-15,X+15,1722,1726,10,10.1,DK,0)
    t('DC+',978,1671,14); t('DC-',1020,1671,14)
    b(1076,1173,1682,1762,0,3.3,STEEL,.6); b(1140,1180,1644,1661,0,.03,WHITE,0); t('USB',1160,1652.5,14,PCB); t('PWR',1211,1672,13)
    b(970,1022,1597,1638,0,1.6,IC); 
    for k in range(4): b(973+k*13,979+k*13,1588,1598,0,.6,SOL,0); b(973+k*13,979+k*13,1637,1647,0,.6,SOL,0)
    t('4407A',996,1614,9,GREY); t('GV2A08',996,1625,9,GREY)
    b(1034,1071,1610,1655,0,3,GREY,.3)
    t('4R7',1052,1632,15.5,None,-math.pi/2,3.03)
    b(1095,1130,1600,1637,0,.9,IC); b(1016,1048,1474,1540,0,1.7,IC); b(1048,1074,1488,1522,0,1,SOL)
    for k in(1484,1507,1530): b(987,1016,k-5,k+5,0,.6,SOL,0)
    b(781,806,1633,1676,0,2,IC); b(784,803,1625,1634,0,1,SOL); b(784,803,1675,1684,0,1,SOL)
    for X in(795,889):   # small transistors
        b(X,X+26,1542,1558,0,1.1,IC); b(X+1,X+25,1536,1564,0,.5,SOL,0)
    for X,Y in((836,1490),(912,1490)): b(X,X+20,Y-14,Y+14,0,1.1,IC); b(X-6,X+26,Y-10,Y-5,0,.4,SOL,0); b(X-6,X+26,Y+5,Y+10,0,.4,SOL,0)
    for X,Y,w,h_,m in((808,1493,8,24,IC),(883,1482,22,10,IC),(883,1501,22,10,IC),(858,1550,10,20,CAPB),(872,1550,10,20,IC),(960,1483,14,24,CAPB),(960,1521,14,24,CAPB),(935,1552,10,20,CAPB),(1090,1495,8,16,CAPB),(988,1554,26,8,IC),(1041,1585,14,20,CAPB),(1049,1561,7,16,IC),(1061,1561,7,16,IC),(1073,1561,7,16,IC),(1085,1561,7,16,IC),(1097,1561,7,16,CAPB),(1074,1590,20,14,IC),(955,1638,9,22,IC),(955,1605,14,16,IC),(1052,1667,24,12,CAPB),(1090,1654,8,16,IC),(1103,1654,8,16,CAPB),(1120,1654,8,16,IC),(1148,1618,12,18,IC),(1187,1618,14,20,CAPB),(1210,1616,10,22,IC),(1210,1646,10,20,WHITE)):
        b(X-w/2-1,X+w/2+1,Y-h_/2-1,Y+h_/2+1,0,.45,SOL,0)
        if h_>=w: b(X-w/2-1.2,X+w/2+1.2,Y-h_/2+4,Y+h_/2-4,0,.62,m,0)
        else: b(X-w/2+4,X+w/2-4,Y-h_/2-1.2,Y+h_/2+1.2,0,.62,m,0)
    t('Bus Servo Adapter (A)',777,1532,15.5,None,math.pi/2); t('V1.1',793,1455,13,None,math.pi/2); t('Waveshare',792,1565,15.5,None,math.pi/2)
    
    # print, placed after Waveshare's own top photo of the V1.1 board: X, Y are pixels of that photo
    def thin(q): b=q.bounding_box(); return b[3]-b[0]<.15
    out[:]=[(q,c) for q,c in out if not(thin(q) and c in('label','pcbk','greyd'))]
    for i,(q,c) in enumerate(out):      # the small transistor beside the print sits 2.1 mm further in
        b_=q.bounding_box()
        if c in('ic','solder') and b_[1]>1 and b_[4]<4.2 and b_[2]>260.5 and b_[5]<264.5: out[i]=(q.translate([0,2.1,0]),c)
    UU=lambda X:-1+(X-291)/23.83; ZZ=lambda Y:277.4-(Y-220)/23.6
    def txt(t,X,Y,cap_,al='C',rot=0,h=.03,m='label',uv=None,wide=None):      # Y is the baseline
        q=text(t,cap_/23.7,'sans'); x0,y0_,x1,y1=q.bounds(); q=q.translate([-(x0+x1)/2 if al=='C' else -x0,cap_/23.7/2 if not uv else 0]); w=x1-x0
        if wide: q=q.scale([wide/23.7/w,1])
        q=q.rotate(rot); u,v=uv or (UU(X),ZZ(Y)); out.append((M.extrude(q,.05).transform([[0,0,1,FX+h],[1,0,0,u],[0,1,0,v]]),m))
    def bar(X0,X1,Y0,Y1): bx(UU(X0),UU(X1),ZZ(Y1),ZZ(Y0),0,.03,'label')
    def fr(X0,X1,Y0,Y1,w=3.2): bar(X0,X1,Y0,Y0+w); bar(X0,X1,Y1-w,Y1); bar(X0,X0+w,Y0,Y1); bar(X1-w,X1,Y0,Y1)
    txt('Bus Servo Adapter (A)',331,694,24,'L',90,wide=350); txt('Waveshare',361.5,691,24,'L',90,wide=173); txt('V1.1',362,404,22,'L',90,wide=60)
    for t_,X in(('TX',1008),('RX',1072),('GND',1145)): txt(t_,X,325,22)
    bar(1034,1135,334,379); txt('UART',1084.5,366,20,h=.04,m='pcbk'); bar(1092,1179,770,809); txt('USB',1135.5,799,20,h=.04,m='pcbk')
    for t_,X in(('D',486),('V',547),('G',607),('D',769.5),('V',830.5),('G',889.5)): txt(t_,X,384,24)
    fr(424,670,219,347); fr(707,956,219,347); fr(1001,1276,396,468); bar(1001,1276,431,434); bar(1046,1049,396,468)
    txt('A',1024,425,20); txt('B',1024,458.5,20); txt('UART ~ SERVO',1160,425,20,wide=208); txt('USB ~ SERVO',1160,458.5,20,wide=190)
    for X,g in((1033,1),(1246,-1)):
        for t_,y_ in(('A',545),('B',607)):
            txt(t_,X,y_,25); x=X+24*g; bar(min(x,x+3*g),max(x,x+3*g),y_-37,y_+10); bar(min(x,x+12*g),max(x,x+12*g),y_-37,y_-34); bar(min(x,x+12*g),max(x,x+12*g),y_+7,y_+10)
    txt('DC 9~12.6V',533,640,22,wide=175); txt('DC+',746,835,21); txt('DC-',836,835,21); txt('PWR',1239,844,22); txt('4R7',0,0,30,rot=-90,h=3.03,uv=(24.05,255.1),m='dk')
    out.append((cyl((FX+6.2,PX(875),PY(1722)),'z',4.3,(1722-1600)/11.03,seg=48),IC))      # barrel of the DC jack
    for i,(m,c) in enumerate(out):
        if c=='pcbk' and m.volume()>1000: out[i]=(m-U(*[cyl((0,y,246.9+z),'x',1.25,20,seg=20) for y in(1.5,38.5) for z in(0,28)]),c)
    plug(out,'x',PX(1019.5),PY(1410))                                                    # the lead from the splitter, in the second servo socket
    for k,m in((0,'ic'),(1,'ic'),(2,'ic')): bx(PX(1104.5+k*32)-1.25,PX(1104.5+k*32)+1.25,PY(1403.5)-1.25,PY(1403.5)+1.25,2.6,16.6,m)   # jumper-wire sockets on the UART pins
    return out
PH=12.0                               # top of a plugged-in 5264 connector above the board (housing length estimated)
def plug(out,_,u,v):
    bx,cy,tx=board(out); bx(u-3.75,u+3.75,v-2.4,v+2.4,3,PH,'cream')
    for k in(-1,0,1): bx(u+k*2.5-.6,u+k*2.5+.6,v-1.4,v+.4,PH,PH+.06,'dk')
SOCK={(r,i):(-33.74+2.54*(1+4*i),244.26+DZ+2.54*(3 if r==0 else 11)) for r in(0,1) for i in range(3)}      # splitter sockets: row 0 below, row 1 above
SPH=[(-32.5,247.4),(-4.5,247.4),(-26.1,263.4),(-4.5,263.4)]
def splitter():
    out=[]; bx,cy,tx=board(out); z0=243+DZ; out.append((box(FX-1.6,FX,-35,-2,z0,z0+33)-U(*[cyl((0,y,z),'x',1.25,20,seg=20) for y,z in SPH]),'pcbg')); U_=[-33.74+2.54*i for i in range(13)]; V_=[244.26+DZ+2.54*i for i in range(13)]
    cy_=lambda u,v,r,h0,h1:cyl((FX+h0,u,v),'x',r,h1-h0,seg=10)
    out.append((U(*[cy_(u,v,.88,0,.03) for u in U_ for v in V_]),'solder')); out.append((U(*[cy_(u,v,.45,0,.05) for u in U_ for v in V_]),'dk'))
    for (r,i),(u,v) in SOCK.items():
        bx(u-4,u+4,v-3.2,v+3.2,0,6.5,'cream'); plug(out,'x',u,v)
        for k in(-1,0,1): out.append((cy_(u+k*2.54,v+(5.08 if r==0 else -5.08),.95,0,.7),'solder'))
    G,P=V_[6],V_[8]; h=lambda u,a,b,m,z0=.9:bx(u-.55,u+.55,min(a,b),max(a,b),z0,z0+1.1,m)      # G = ground rail, P = 12 V rail
    for v in(G,P): bx(-35,-2.8,v-.4,v+.4,.1,.9,'solder')
    for i in range(3):      # every plug reads data, 12 V, ground from left to right, like the D V G print on the servo adapter
        u=SOCK[0,i][0]; h(u-2.54,V_[5],V_[9],'wwht'); h(u,V_[5],P,'wred'); h(u,V_[9],P,'wred',.2); h(u+2.54,V_[9],G,'wblk'); h(u+2.54,V_[5],G,'wblk',.2)
    bx(SOCK[0,0][0]-3,SOCK[0,2][0]-2.1,V_[5]-.5,V_[5]+.5,-2.7,-1.6,'wwht')      # data link between the three columns, on the back of the board
    return out
XB=-5.0
def xiao():      # Seeed Studio XIAO ESP32S3, 21 x 17.8 mm, USB-C at the top
    out=[]; bx,cy,tx=board(out,-1,XB); y0,y1,z0,z1=12.3,30.1,251.0,272.0; ym=(y0+y1)/2; bx(y0,y1,z0,z1,0,1.1,'pcbk'); bx(ym-4.5,ym+4.5,z1-6,z1+1.4,1.1,4.3,'steel'); bx(ym-6,ym+6,z0+3,z1-7.5,1.1,2.6,'steel')
    for i in range(7):
        for y in(y0+1.2,y1-1.2): cy(y,z0+2.9+2.54*i,.75,1.1,1.16,'gold')
    tx('XIAO',ym,z0+9.4,2.2,'dk',2.62); tx('ESP32S3',ym,z0+6.2,1.5,'dk',2.62); return out
def buck():      # Pololu D36V6F5, 0.4 x 0.5 inch
    out=[]; bx,cy,tx=board(out,-1,XB); y0,z0=30.6,252.5; bx(y0,y0+10.2,z0,z0+12.7,0,1.2,'pcbg'); bx(y0+2.6,y0+7.6,z0+5.2,z0+9.6,1.2,2.9,'greyd'); bx(y0+3.4,y0+5.6,z0+10.2,z0+12,1.2,2,'ic'); bx(y0+6.6,y0+8.2,z0+10.4,z0+11.8,1.2,2,'capb')
    for i in range(4): cy(y0+1.3+2.54*i,z0+1.4,.8,1.2,1.26,'solder')
    return out
def imu():       # Adafruit 4754, 25.6 x 22.7 x 4.6 mm, two STEMMA QT sockets
    out=[]; bx,cy,tx=board(out,-1,XB); y0,y1,z0,z1=-40.8,-15.2,250.7,273.4; ym,zm=(y0+y1)/2,(z0+z1)/2; q=box(XB-1.6,XB,y0,y1,z0,z1)
    for y in(y0+2.6,y1-2.6):
        for z in(z0+2.6,z1-2.6): q=q-cyl((XB+1,y,z),'-x',1.25,4,seg=20)
    out.append((q,'pcbk')); bx(ym-1.9,ym+1.9,zm-.6,zm+4.6,1.6,2.8,'ic')
    for a,b in((y0+.2,y0+4.7),(y1-4.7,y1-.2)): bx(a,b,zm-3,zm+3,1.6,4.6,'ic')
    for i in range(8): cy(ym-8.9+2.54*i,z0+1.6,.8,1.6,1.66,'gold')
    tx('BNO085',ym,zm-4.6,1.9,h=1.63); return out
def fuse():      # Littelfuse MINI in-line holder, black. Body size estimated: the maker's page does not give it
    return [(box(-19,-2.3,-38,-12,275.6,287.2)-box(-20,-17.6,-39,-11,275,277)-box(-20,-17.6,-39,-11,286,288),'ic'),(box(-19.4,-10.5,-34.5,-15.5,275.3,287.5),'greyd'),(cyl((-7,-12,281.4),'y',2.2,3.5),'ic'),(cyl((-7,-38,281.4),'-y',2.2,3),'ic')]
BZ0,BZ1=196.6,223.1
def battery():   # Zeee 3S 2200 mAh shorty: foil pack, black foam above and below
    x0,x1,y=-17.5,16.5,37.4; return [(box(x0+.4,x1-.4,-y+.8,y-.8,BZ0+1.5,BZ1-1.5),'foil'),(box(x0,x1,-y,y,BZ1-3.4,BZ1),'foam'),(box(x0,x1,-y,y,BZ0,BZ0+3),'foam'),(box(x0+.2,x1-.2,-y,-y+2.8,BZ0,BZ1),'foam')]
XT=(-3,8)        # centre of the XT60 pair: it lies on top of the battery
def xt60():
    x,y=XT; z=BZ1+.4; return [(box(x-8,x+8,y-15,y+.3,z,z+8.1),'xt'),(box(x-7.4,x+7.4,y+.3,y+16,z+.3,z+7.8),'xt')]
JST=(-10,-34,-24)
def balance(): return [(box(-7,5,-27,-17.5,BZ1+.3,BZ1+6.1),'cream')]
def solid(l): return U(*[m for m,c in l if m.volume()>.5])

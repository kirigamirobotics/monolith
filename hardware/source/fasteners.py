"""Screw list for one robot. Checks itself against the screws drawn in the model, then writes screws.csv"""
from monolith import *
import csv,collections
T=[ # qty, kind in the model, size, what it holds, what it screws into
 (4,'M3','M3 x 8 button head','foot decks onto the foot trays, from the top','heat-set insert'),
 (4,'M3','M3 x 8 button head','side plates of the foot decks onto the foot trays','heat-set insert'),
 (4,'M3','M3 x 10 button head','foot decks to the leg cores, from below (fit before the wheel motors)','heat-set insert'),
 (8,'M3','M3 x 8 button head','leg plates to the leg cores','heat-set insert'),
 (4,'M3','M3 x 12 button head','hips to the leg cores, from inside the hips','heat-set insert'),
 (4,'M3','M3 x 12 button head','chassis through the belt into the hips, from inside the chassis','heat-set insert'),
 (2,'M3','M3 x 8 button head','battery door','heat-set insert'),
 (2,'M3','M3 x 6 button head','electronics tray, from below through the battery opening','heat-set insert'),
 (8,'M3','M3 x 8 button head','chest plate and back plate','heat-set insert'),
 (4,'M3','M3 x 10 button head','hands: palm, forearm bracket and forearm core together (fit before the hand motors)','heat-set insert'),
 (4,'M3','M3 x 8 button head','head plate to the tilt cradle, from the phone side','heat-set insert'),
 (8,'M3','M3 x 6 button head','wheel discs','shaft plate of the wheel motor'),
 (8,'M3','M3 x 6 button head','shoulder brackets (fit before the motor that sits inside them)','shaft plate of the shoulder motor'),
 (16,'M3','M3 x 6 button head','arm brackets, front and back, under the caps','both shaft plates of the shoulder-sideways motor'),
 (16,'M3','M3 x 6 button head','forearm brackets, outside and inside, under the caps','both shaft plates of the elbow motor'),
 (4,'M3','M3 x 6 button head','neck yoke, down the four holes in its post','shaft plate of the neck motor'),
 (8,'M3','M3 x 6 button head','neck yoke arms','both shaft plates of the tilt motor'),
 (2,'M3hex','M3 x 12 hex head','phone jaws: one bolt sits in each black knob','heat-set insert in the head plate'),
 (8,'M2w','M2 x 6 self-tapping, with washer','wheel motors to the foot decks','motor case'),
 (8,'M2','M2 x 6 self-tapping','shoulder motors to the chassis','motor case'),
 (4,'M2','M2 x 6 self-tapping','neck motor to the top of the chassis','motor case'),
 (8,'M2w','M2 x 8 self-tapping, with washer','shoulder-sideways motors in the shoulder brackets','motor case'),
 (8,'M2w','M2 x 8 self-tapping, with washer','elbow motors in the arm brackets','motor case'),
 (4,'M2w','M2 x 8 self-tapping, with washer','tilt motor in the tilt cradle','motor case'),
 (4,'M2','M2 x 6 self-tapping','hand motors to the palms, through the two ears','plastic'),
 (4,'M2','M2 x 5 self-tapping','finger hubs to the fingers','plastic'),
 (2,'M2','centre screw from the hand motor box','finger hubs onto the hand motor shafts','motor shaft'),
 (8,'M2','M2 x 6 self-tapping','servo adapter and splitter board to the electronics tray','plastic'),
]
X=[(2,'M3 x 25 socket head','heel rollers: the screw is the axle','plastic'),(2,'M4 x 40 button head, with lock nut','toe wheels: the bolt is the axle','nut')]
if __name__=='__main__':
    B=MODELS['monolith'](); c=collections.Counter(k for *_,k in B.screws); t=collections.Counter()
    for q,k,*_ in T: t[k]+=q
    assert c==t,(c,t); ins=sum(q for q,k,s,w,i in T if 'insert' in i)
    by=collections.Counter()
    for q,k,s,w,i in T: by[s]+=q
    print('drawn screws',sum(c.values()),dict(c),'inserts',ins); [print(f'{n:4d}  {s}') for s,n in by.items()]
    with open('export/monolith/screws.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['qty','screw','holds','goes into']); w.writerows([(q,s,wh,i) for q,k,s,wh,i in T]+list(X)); w.writerow([ins,'M3 heat-set insert, 4 mm hole, up to 5 mm long (3 mm long for the electronics tray)','',''])

import json, random, datetime
random.seed(7)
L={'SD':['SD Telkom Batam','SD Telkom Makassar','SD Telkom Padang'],
   'SMP':['SMP Telkom Bandung','SMP Telkom Makassar','SMP Telkom Purwokerto','SMP Telkom Padang'],
   'SMA':['SMA Telkom Bandung'],
   'SMK':['SMK Telkom 1 Medan','SMK Telkom 2 Medan','SMK Telkom Jakarta','SMK Telkom Bandung','SMK Pariwisata Telkom Bandung','SMK Telkom Purwokerto','SMK Telkom Malang','SMK Telkom Sidoarjo','SMK Telkom Banjarbaru','SMK Telkom Makassar','SMK Telkom Lampung']}
TR={'SD':(110,190),'SMP':(150,260),'SMA':(150,300),'SMK':(260,450)}
FIN={'SD':(0.45,0.85),'SMP':(0.7,1.05),'SMA':(0.2,0.45),'SMK':(0.22,0.5)}
schools=[];i=0
for lv,cs in L.items():
  for c in cs:
    i+=1
    schools.append({'id':'s%02d'%i,'name':c,'level':lv,'target':random.randrange(*TR[lv])//5*5})
d0=datetime.date(2026,8,28); n=17
weeks=[]
prev={}
fin={s['id']:random.uniform(*FIN[s['level']]) for s in schools}
for t in range(n):
  rows={}
  for s in schools:
    x=t/(n-1)
    b=round(s['target']*fin[s['id']]*(0.12+0.88*x**1.15)+random.uniform(-1,1))
    p0=prev.get(s['id'],[0,0,0])
    b=max(b,p0[2])
    d=max(round(b*random.uniform(1.15,1.35)),p0[1],b)
    p=max(round(d*random.uniform(1.1,1.3)),p0[0],d)
    rows[s['id']]=[p,d,b]
  prev=rows
  weeks.append({'date':(d0+datetime.timedelta(days=7*t)).isoformat(),'rows':rows})
print(json.dumps({'sample':True,'schools':schools,'weeks':weeks},separators=(',',':')))

import openpyxl,json,statistics as st
S=r"C:/Users/KABIR'~1/AppData/Local/Temp/claude/5bb3f19340b53a36/09b5e445-7b77-49de-a6ae-6c2e4f5d9eb5/scratchpad/"
wb=openpyxl.load_workbook(r"C:\Users\Kabir's PC\Downloads\TheMink_MIS_02122026.xlsx",read_only=True,data_only=True)
rows=list(wb['Stores Data'].iter_rows(values_only=True)); h=rows[0]
M=[x.replace(' Gross','') for x in h if isinstance(x,str) and x.endswith(' Gross')]
def col(k): return h.index(k)
pos=json.load(open(S+'pos_metrics.json'))
alias={'Lake Shore Mall - Thane':'Viviana Mall','JHV Mall, Varanasi':'Uncommon EBO Varanasi','Surya Treasure Island Mall, Bhilai':'Uncommon EBO TI Bhilai','The Opulent Mall, Ghaziabad':'Uncommon EBO Ghazibad','G Square - Solan':'G Square','Avani Riverside Mall':'Avani Mall','The Capital Mall':'Capital Mall','Pacific Mall Jasola':'Pacific Mall Jashola','V3S Mall Nirman Vihar':'V3S Mall','All Scent Popup':'allscentpopup','PVR Pacific Mall (Subhash Nagar)':'Pacific Mall Subhash Nagar','Pacific D21 Mall':'Pacfic Mall Dwarka','KW Delhi 6 Mall - Ghaziabaad (Love & More)':'Love & More'}
comp={'PVR Pacific Mall (Subhash Nagar)':'MYOP, Ajmal','Pacific Mall-NSP,Pitampura':'Perfume Point','Pacific Mall Jaipur, All Scents':'MYOP','Pacific Mall Dehradhun':'Ajmal','Pebble Downtown':'Perfume Point','Logix Mall Noida':'MYOP, Ajmal','Nexus Celebration Mall, Udaipur':'Ajmal','Nexus MBD Neopolis Mall, Ludhiana':'Ajmal','Airia Mall':'Ajmal','Avani Riverside Mall':'Ajmal','Z Square Mall, Kanpur':'MYOP','Amanora Mall, All Scents':'MYOP','Ambuja City Centre Mall':'MYOP','Acropolis Mall':'Ajmal','Lake Shore Mall - Thane':'Ajmal'}
stores=[]
for r in rows[1:]:
  if not r[0] or r[2]!='Kiosk': continue
  mon={}
  for m in M:
    g=r[col(m+' Gross')] or 0; rent=r[col(m+' Rent')] or 0; staff=r[col(m+' Staff')] or 0
    lg=r[col(m+' Logist')] or 0; el=r[col(m+' Elec')] or 0; bl=r[col(m+' Billing')] or 0
    if g==0 and rent==0 and staff==0: continue
    mon[m]=[round(g),round(rent),round(staff),round(lg),round(el),round(bl)]
  p=pos.get(alias.get(r[0],r[0]))
  stores.append({'name':r[0],'brand':r[3],'open':r[5].strftime('%Y-%m-%d') if hasattr(r[5],'strftime') else str(r[4]),'comp':comp.get(r[0]),'m':mon,'pos':p})
json.dump({'months':M,'stores':stores},open(S+'pnl.json','w'),separators=(',',':'))
# analysis on Nov-26 and Sep-Nov
def cm2(v,rate=.55): g,rent,staff,lg,el,bl=v; return g/1.18*rate-(rent+staff+lg+el+bl)
A=[s for s in stores if s['brand']=='All Scents' and 'Nov-26' in s['m']]
print('missing pos:',[s['name'] for s in A if not s['pos']])
res=[]
for s in A:
  last3=[m for m in ['Sep-26','Oct-26','Nov-26'] if m in s['m']]
  g=sum(s['m'][m][0] for m in last3); c=sum(cm2(s['m'][m]) for m in last3); rent=sum(s['m'][m][1] for m in last3); staff=sum(s['m'][m][2] for m in last3)
  res.append((s['name'],len(s['m']),round(g/len(last3)/1000),round(c/len(last3)/1000),round(100*rent/g) if g else 0,round(100*staff/g) if g else 0,round(rent/len(last3)/1000),s['comp'] or '',s['pos']))
res.sort(key=lambda x:x[3])
for x in res: print(x[:8], {k:x[8][k] for k in ['aov','gift','rep','zero_pct','days','oud','bbb','disc']} if x[8] else None)
pos_=[x for x in res if x[3]>=0]; neg=[x for x in res if x[3]<0]
def avg(L,i): return round(st.mean([x[i] for x in L]),1)
print('pos n',len(pos_),'neg n',len(neg))
for lbl,i in [('gross',2),('rent%',4),('staff%',5),('rent',6)]: print(lbl,avg(pos_,i),avg(neg,i))
for k in ['aov','gift','rep','zero_pct','oud','bbb','disc','days','bpd']:
  a=[x[8][k] for x in pos_ if x[8] and x[8][k] is not None]; b=[x[8][k] for x in neg if x[8] and x[8][k] is not None]
  print(k, round(st.median(a),1), round(st.median(b),1))
C=[x for x in res if x[7]]; N=[x for x in res if not x[7]]
print('comp n',len(C),'cm2 avg',avg(C,3),'median',st.median([x[3] for x in C]),'gross',avg(C,2),'rent',avg(C,6),'rent%',avg(C,4))
print('non  n',len(N),'cm2 avg',avg(N,3),'median',st.median([x[3] for x in N]),'gross',avg(N,2),'rent',avg(N,6),'rent%',avg(N,4))
for who in ['MYOP','Ajmal','Perfume Point']:
  L=[x for x in res if who in x[7]]; print(who,len(L),avg(L,3),[ (x[0],x[3]) for x in L])

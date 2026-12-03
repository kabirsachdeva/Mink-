import csv,collections,json,re,datetime
f=r"C:\Users\Kabir's PC\Downloads\Sales Data Official_rows.csv"
W={'09/2026','10/2026','11/2026'}
orders={}  # oid -> dict
phone_bills=collections.defaultdict(set)
with open(f,encoding='utf-8',errors='replace') as fh:
  for r in csv.DictReader(fh):
    oid=r['Order_Id']; dt=r['OrderDateTime']
    try: d=datetime.datetime.strptime(dt[:10],'%d/%m/%Y').date()
    except: continue
    def fl(x):
      try: return float(x or 0)
      except: return 0.0
    v=fl(r['TotalValue']); mrp=fl(r['TotalMRPValue']); q=fl(r['Quantity'])
    o=orders.get(oid)
    if o is None:
      o=orders[oid]={'s':r['SourceName'],'d':d,'ph':re.sub(r'\D','',r['Client Phone'])[-10:],'v':0,'mrp':0,'pb':0,'free':0,'brand':collections.Counter(),'rem':r['OrderRemarks']}
    o['v']+=v; o['mrp']+=mrp
    if r['ProDivision']=='All Scents':
      if v>0: o['pb']+=q; o['brand'][r['Brand Name']]+=v
      elif v==0: o['free']+=q
# phones
for oid,o in orders.items():
  if o['v']>0 and len(o['ph'])==10 and o['ph'][0] in '6789': phone_bills[o['ph']].add(o['d'])
shared={p for p,ds in phone_bills.items() if len(ds)>15}
first={p:min(ds) for p,ds in phone_bills.items()}
st=collections.defaultdict(lambda: collections.Counter())
days=collections.defaultdict(set)
for oid,o in orders.items():
  if o['d'].strftime('%m/%Y') not in W: continue
  s=o['s']; c=st[s]
  if o['v']<=0:
    if o['free']>0: c['free_unpaid']+=o['free']; c['zero_bills']+=1
    continue
  days[s].add(o['d'])
  c['bills']+=1; c['gross']+=o['v']; c['mrp']+=o['mrp']; c['pb']+=o['pb']; c['free_paid']+=o['free']
  for b,v in o['brand'].items(): c['b_'+b]+=v
  if o['v']>=2000:
    c['b2k']+=1
    if o['free']>0: c['b2k_gift']+=1
  p=o['ph']
  if len(p)==10 and p[0] in '6789' and p not in shared:
    c['ph']+=1
    if first[p]<o['d']: c['rep']+=1
out={}
for s,c in st.items():
  if c['bills']<30: continue
  g=c['gross']; nd=len(days[s]) or 1
  out[s]=dict(bills=c['bills'],gross=round(g),days=nd,bpd=round(c['bills']/nd,1),aov=round(g/c['bills']),bpb=round(c['pb']/c['bills'],2),
    disc=round(100*(1-g/c['mrp']),1) if c['mrp'] else None,
    oud=round(100*c['b_Oud Legacy']/g,1),bbb=round(100*c['b_Bla Bli Blu']/g,1),fra=round(100*c['b_Fraganote']/g,1),
    zero_pct=round(100*(c['free_unpaid']+c['free_paid'])/max(c['pb'],1),1),unpaid_free=int(c['free_unpaid']),
    gift=round(100*c['b2k_gift']/c['b2k'],0) if c['b2k'] else None,
    phone=round(100*c['ph']/c['bills']),rep=round(100*c['rep']/max(c['ph'],1),1))
json.dump(out,open(r"C:/Users/KABIR'~1/AppData/Local/Temp/claude/5bb3f19340b53a36/09b5e445-7b77-49de-a6ae-6c2e4f5d9eb5/scratchpad/pos_metrics.json",'w'),indent=0)
for s,m in sorted(out.items(),key=lambda x:-x[1]['gross']): print(s,m)

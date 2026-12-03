{
const P=JSON.parse(document.getElementById('pnl').textContent);
const $=id=>document.getElementById(id);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const L=v=>v==null||isNaN(v)?'–':(v<0?'−':'')+'₹'+Math.round(Math.abs(v)).toLocaleString('en-IN');
const K=v=>(v<0?'−':'+')+'₹'+(Math.abs(v)/1000).toFixed(0)+'k';
const CITY={"JHV Mall, Varanasi":"Varanasi|UP","The Opulent Mall, Ghaziabad":"Ghaziabad|Delhi NCR","Surya Treasure Island Mall, Bhilai":"Bhilai|Chhattisgarh","G Square - Solan":"Solan|North (other)","Acropolis Mall":"Kolkata|Kolkata","Avani Riverside Mall":"Howrah|Kolkata","The Capital Mall":"?|Unmapped","Logix Mall Noida":"Noida|Delhi NCR","Mani Square Mall":"Kolkata|Kolkata","MGF Mall Gurgaon":"Gurgaon|Delhi NCR","Lake Shore Mall - Thane":"Thane|West","Pacific D21 Mall":"Dwarka|Delhi NCR","The Mall of Faridabad":"Faridabad|Delhi NCR","V3S Mall Nirman Vihar":"Delhi|Delhi NCR","Pacific Mall Jasola":"Delhi|Delhi NCR","Pacific Mall Faridabad":"Faridabad|Delhi NCR","Fun Republic Mall, Lucknow":"Lucknow|UP","PVR Pacific Mall (Subhash Nagar)":"Delhi|Delhi NCR","All Scent Popup":"Pop-up|Unmapped","KW Delhi 6 Mall - Ghaziabaad (Love & More)":"Ghaziabad|Delhi NCR","Mall Of Dehradun":"Dehradun|Uttarakhand","Pacific Mall Dehradhun":"Dehradun|Uttarakhand","Aurum Square Mall Big":"?|Unmapped","Aurum Square Mall Small":"?|Unmapped","DLF Mall - Saket(love & More)":"Delhi|Delhi NCR","V3S Mall - Estailo":"Delhi|Delhi NCR","G Square - Solan (Estailo)":"Solan|North (other)","MGF Mall - Jaipur":"Jaipur|Rajasthan","Pacific Mall-NSP,Pitampura":"Delhi|Delhi NCR","Pink Square Mall - Jaipur":"Jaipur|Rajasthan","P&M Mall - Jamshedpur":"Jamshedpur|East (other)","Polo Central Mall - Agartala":"Agartala|East (other)","City Centre Rohini":"Delhi|Delhi NCR","Pebble Downtown":"Faridabad|Delhi NCR","South City Mall":"Kolkata|Kolkata","Airia Mall":"Gurgaon|Delhi NCR","Ambuja City Centre Mall":"Raipur|Chhattisgarh","Raipur City Centre Mall":"Raipur|Chhattisgarh","Zora The Mall Raipur":"Raipur|Chhattisgarh","BMS MALL, Jagdalpur":"Jagdalpur|Chhattisgarh","City Mall 36, Bilaspur":"Bilaspur|Chhattisgarh","Crystal Mall, Rajkot":"Rajkot|West","Mittal Mall, Ajmer":"Ajmer|Rajasthan","Nexus Celebration Mall, Udaipur":"Udaipur|Rajasthan","Rohini City Centre, All Bling":"Delhi|Delhi NCR","RR Mall, Surat":"Surat|West","Amanora Mall, All Scents":"Pune|West","City Centre 2, Hatiara":"Kolkata|Kolkata","City Centre Mall, Siliguri":"Siliguri|East (other)","Cosmos Mall, Siliguri":"Siliguri|East (other)","Grand Highstreet, Hinjawadi":"Pune|West","Pacific Mall Jaipur, All Bling":"Jaipur|Rajasthan","Pacific Mall Jaipur, All Scents":"Jaipur|Rajasthan","City Centre Mall, Patna":"Patna|East (other)","iThums Galleria, All Scents":"Greater Noida|Delhi NCR","Nexus MBD Neopolis Mall, Ludhiana":"Ludhiana|North (other)","Z Square Mall, Kanpur":"Kanpur|UP"};
const city=s=>(CITY[s.name]||'?|Unmapped').split('|');
const MS=P.months;
const pl=(v,r)=>{const[g,rent,staff,lg,el,bl]=v;const net=g/1.18,cm1=net*r,other=lg+el+bl,opex=rent+staff+other,cm2=cm1-opex;return{g,net,cm1,rent,staff,other,opex,cm2,be:opex*1.18/r};};
const ageAt=(s,m)=>{const i=MS.indexOf(m);const o=new Date(s.open);const mi=(2025-2025)*0;const om=MS.findIndex(x=>{const d=new Date('1 '+x.replace('-',' 20'));return d.getFullYear()==o.getFullYear()&&d.getMonth()==o.getMonth();});return om<0?null:i-om+1;};

/* tabs */
const tabs=[['weekly','Weekly brief'],['pnl','Kiosk P&L'],['ins','Kiosk insights'],['rep','Repeat & WhatsApp'],['del','Home delivery']];
$('tabbar').innerHTML=tabs.map(t=>'<button type="button" data-t="'+t[0]+'">'+t[1]+'</button>').join('');
const show=t=>{tabs.forEach(x=>{$('tab-'+x[0]).hidden=x[0]!==t;});[...$('tabbar').children].forEach(b=>b.classList.toggle('on',b.dataset.t===t));if(location.hash!=='#'+t)history.replaceState(null,'','#'+t);};
$('tabbar').onclick=e=>{if(e.target.dataset.t)show(e.target.dataset.t);};
window.addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(tabs.some(t=>t[0]===h))show(h);});

/* ---------- P&L tab ---------- */
$('pMonth').innerHTML=MS.slice().reverse().map(m=>'<option>'+m+'</option>').join('');
let sortK='cm2',sortD=1,openK=null;
const cols=[['name','Kiosk',0],['city','City',0],['age','Month #',1],['g','Gross',1],['net','Net',1],['cm1','CM1',1],['rent','Rent',1],['staff','Staff',1],['other','Other',1],['cm2','CM2',1],['cm2p','CM2 % net',1],['rentp','Rent % gross',1],['be','Break-even gross',1],['gap','Gap to break-even',1]];
const rowsFor=()=>{const m=$('pMonth').value,r=+$('pRate').value,b=$('pBrand').value;
 return P.stores.filter(s=>(b==='all'||s.brand==='All Scents')&&s.m[m]).map(s=>{const x=pl(s.m[m],r);return Object.assign({name:s.name,brand:s.brand,city:city(s)[0],age:ageAt(s,m),cm2p:x.net?x.cm2/x.net*100:null,rentp:x.g?x.rent/x.g*100:null,gap:x.g-x.be,s},x);});};
const drawPnl=()=>{const R=rowsFor();
 R.sort((a,b)=>{const A=a[sortK],B=b[sortK];return (typeof A==='string'?A.localeCompare(B):((A??-1e12)-(B??-1e12)))*sortD;});
 const t=R.reduce((a,x)=>{['g','net','cm1','rent','staff','other','cm2'].forEach(k=>a[k]=(a[k]||0)+x[k]);return a;},{});
 const pos=R.filter(x=>x.cm2>=0).length;const med=R.map(x=>x.g).sort((a,b)=>a-b)[Math.floor(R.length/2)]||0;
 $('pKpis').innerHTML=[['Kiosks trading',R.length],['Gross',L(t.g)],['CM1',L(t.cm1)],['OPEX',L(t.rent+t.staff+t.other)],['CM2',L(t.cm2)],['CM2-positive kiosks',pos+' of '+R.length],['Median kiosk gross',L(med)]].map(k=>'<div class="kpi"><div class="n">'+k[0]+'</div><div class="v'+(k[0]==='CM2'?(t.cm2<0?' down':' up'):'')+'">'+k[1]+'</div></div>').join('');
 const fmt=(k,x)=>k==='name'?'<td class="kn">'+esc(x.name)+(x.brand!=='All Scents'?' <span class="tag">'+esc(x.brand)+'</span>':'')+'</td>':k==='city'?'<td>'+esc(x.city)+'</td>':k==='age'?'<td class="num">'+(x.age??'–')+'</td>':/p$/.test(k)?'<td class="num'+(k==='rentp'&&x.rentp>=40?' down':'')+'">'+(x[k]==null?'–':x[k].toFixed(0)+'%')+'</td>':'<td class="num'+((k==='cm2'||k==='gap')?(x[k]<0?' down':' up'):'')+'">'+L(x[k])+'</td>';
 $('pTable').innerHTML='<thead><tr>'+cols.map(c=>'<th data-k="'+c[0]+'" class="'+(c[2]?'num':'')+(sortK===c[0]?' sorted':'')+'">'+c[1]+(sortK===c[0]?(sortD>0?' ▲':' ▼'):'')+'</th>').join('')+'</tr></thead><tbody>'+R.map((x,i)=>'<tr data-i="'+esc(x.name)+'">'+cols.map(c=>fmt(c[0],x)).join('')+'</tr>').join('')+'</tbody><tfoot><tr><td>Total</td><td></td><td></td>'+['g','net','cm1','rent','staff','other','cm2'].map(k=>'<td class="num">'+L(t[k])+'</td>').join('')+'<td class="num">'+(t.cm2/t.net*100).toFixed(0)+'%</td><td class="num">'+(t.rent/t.g*100).toFixed(0)+'%</td><td></td><td></td></tr></tfoot>';
 if(openK)drawDetail(openK);};
const drawDetail=name=>{const s=P.stores.find(x=>x.name===name);if(!s){$('pDetail').hidden=true;return;}openK=name;const r=+$('pRate').value;
 const ms=MS.filter(m=>s.m[m]);const X=ms.map(m=>pl(s.m[m],r));
 const line=(lbl,f,cls)=>'<tr class="'+(cls||'')+'"><td>'+lbl+'</td>'+X.map(x=>{const v=f(x);return '<td class="num'+(cls==='cm2'?(v<0?' down':' up'):'')+'">'+L(v)+'</td>';}).join('')+'<td class="num">'+L(X.reduce((a,x)=>a+f(x),0))+'</td></tr>';
 const c=city(s);
 $('pDetail').hidden=false;
 $('pDetail').innerHTML='<h3>'+esc(s.name)+' <span class="hint">'+esc(c[0])+' · '+esc(s.brand)+' · opened '+esc(s.open)+(s.comp?' · competitor in mall: '+esc(s.comp):'')+' · CM1 at '+(r*100)+'%</span> <button type="button" id="pClose">Close</button></h3><div class="scroll"><table class="pl"><thead><tr><th>Line</th>'+ms.map(m=>'<th class="num">'+m+'</th>').join('')+'<th class="num">Total</th></tr></thead><tbody>'+
 line('Gross sales',x=>x.g)+line('Net revenue (÷1.18)',x=>x.net)+line('CM1',x=>x.cm1,'sub')+line('Rent',x=>-x.rent)+line('Sales staff',x=>-x.staff)+line('Logistics, electricity, billing',x=>-x.other)+line('Total OPEX',x=>-x.opex,'sub')+line('CM2',x=>x.cm2,'cm2')+line('Break-even gross',x=>x.be)+'</tbody></table></div>';
 $('pClose').onclick=()=>{openK=null;$('pDetail').hidden=true;};
 $('pDetail').scrollIntoView({behavior:'smooth',block:'start'});};
$('pTable').onclick=e=>{const th=e.target.closest('th');if(th){const k=th.dataset.k;sortD=sortK===k?-sortD:(k==='name'||k==='city'?1:1);sortK=k;drawPnl();return;}const tr=e.target.closest('tbody tr');if(tr)drawDetail(tr.dataset.i);};
['pMonth','pRate','pBrand'].forEach(id=>$(id).onchange=drawPnl);
$('pCsv').onclick=()=>{const r=+$('pRate').value;const head=['Kiosk','Brand','City','Month','Gross','Net','CM1','Rent','Staff','Other','OPEX','CM2'];const lines=[head.join(',')];
 P.stores.forEach(s=>MS.forEach(m=>{if(!s.m[m])return;const x=pl(s.m[m],r);lines.push(['"'+s.name.replace(/"/g,'""')+'"',s.brand,city(s)[0],m,...['g','net','cm1','rent','staff','other','opex','cm2'].map(k=>Math.round(x[k]))].join(','));}));
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/csv'}));a.download='kiosk-pnl-monthly-cm1-'+(r*100)+'.csv';document.body.appendChild(a);a.click();a.remove();};
drawPnl();

/* ---------- Insights tab ---------- */
const W=['Sep-26','Oct-26','Nov-26'];
const winEnd=new Date('2026-11-30');
const A=P.stores.filter(s=>s.brand==='All Scents'&&s.m['Nov-26']).map(s=>{const ms=W.filter(m=>s.m[m]);const X=ms.map(m=>pl(s.m[m],.55));const n=ms.length;const sum=k=>X.reduce((a,x)=>a+x[k],0);
 const o=new Date(s.open),st=o>new Date('2026-09-01')?o:new Date('2026-09-01');const possible=Math.max(1,Math.round((winEnd-st)/864e5)+1);const p=s.pos||{};
 return{s,name:s.name,city:city(s)[0],region:city(s)[1],comp:s.comp,age:ageAt(s,'Nov-26'),g:sum('g')/n,cm2:sum('cm2')/n,rent:sum('rent')/n,rentp:sum('rent')/sum('g')*100,staffp:sum('staff')/sum('g')*100,
 aov:p.aov,gift:p.gift,rep:p.rep,zero:p.zero_pct,bbb:p.bbb,oud:p.oud,bpd:(p.bills||0)/possible,logged:Math.min(100,(p.days||0)/possible*100),possible};});
const median=a=>{a=a.filter(v=>v!=null&&!isNaN(v)).sort((x,y)=>x-y);return a.length?a[Math.floor(a.length/2)]:null;};
const POS=A.filter(x=>x.cm2>=0),NEG=A.filter(x=>x.cm2<0);
const tot=A.reduce((a,x)=>a+x.cm2,0);
const kol=A.filter(x=>x.region==='Kolkata');const kolT=kol.reduce((a,x)=>a+x.cm2,0);
$('iHead').innerHTML='<b>'+POS.length+' of '+A.length+' All Scents kiosks made money</b> on a 3-month average, and together the kiosks made '+K(tot)+' a month. The losses sit in rent and in one city: the '+kol.length+' Kolkata kiosks lost '+K(kolT)+' a month between them.';
const top=A.slice().sort((a,b)=>b.cm2-a.cm2).slice(0,6),bot=A.slice().sort((a,b)=>a.cm2-b.cm2).slice(0,6);
const mini=(L_,cls)=>'<table class="mini">'+L_.map(x=>'<tr><td>'+esc(x.name)+'<div class="hint">'+esc(x.city)+' · gross '+K(x.g).replace('+','')+'/mo · rent '+x.rentp.toFixed(0)+'% of gross</div></td><td class="num '+cls+'">'+K(x.cm2)+'</td></tr>').join('')+'</table>';
$('iWork').innerHTML=mini(top,'up')+'<ul><li><b>Low rent for the footfall.</b> The top six pay 15 to 30% of gross in rent.</li><li><b>Mature NCR, Thane and Varanasi malls</b> with steady daily traffic. Nine of the top 12 kiosks are in Delhi NCR, Thane or UP.</li><li><b>Tier-2 cities work when the rent is right:</b> Bhilai, Agartala, Raipur Zora and Siliguri City Centre are all positive.</li><li><b>Where the gift offer runs, bills grow.</b> Ops found +7.7% bill size Oct to Nov at offer kiosks vs −1.9% elsewhere.</li></ul>';
$('iNot').innerHTML=mini(bot,'down')+'<ul><li><b>Rent at 40%+ of gross</b> in every one of the bottom six except the newest. No counter fix closes that gap.</li><li><b>Kolkata:</b> the one city where you entered Tier-1 malls, against your own rule. It is the network\'s biggest loss centre.</li><li><b>Bills keyed in batches</b> at several kiosks (sales logged on a handful of days), which hides real performance and breaks WhatsApp timing.</li><li><b>Gift offer skipped</b> at Mani Square, South City, Acropolis, Opulent Ghaziabad, Avani and MGF Jaipur.</li></ul>';
const cmpRows=[['Avg monthly gross','g',v=>K(v).replace('+','')],['Rent as % of gross','rentp',v=>v.toFixed(0)+'%'],['Staff as % of gross','staffp',v=>v.toFixed(0)+'%'],['Bills per open day','bpd',v=>v.toFixed(1)],['Average bill','aov',v=>L(v)],['Gift on ₹2,000+ bills','gift',v=>v.toFixed(0)+'%'],['Returning-customer bills','rep',v=>v.toFixed(1)+'%'],['Free bottles vs paid','zero',v=>v.toFixed(0)+'%'],['Bla Bli Blu share','bbb',v=>v.toFixed(0)+'%'],['Days with bills logged','logged',v=>v.toFixed(0)+'%']];
$('iCmp').innerHTML='<tr><th>Measure (median)</th><th class="num">Profitable ('+POS.length+')</th><th class="num">Loss-making ('+NEG.length+')</th></tr>'+cmpRows.map(r=>{const a=median(POS.map(x=>x[r[1]])),b=median(NEG.map(x=>x[r[1]]));return '<tr><td>'+r[0]+'</td><td class="num">'+(a==null?'–':r[2](a))+'</td><td class="num">'+(b==null?'–':r[2](b))+'</td></tr>';}).join('');
$('iCmpNote').textContent='Read: loss-making kiosks sell less and pay roughly double the rent share. Bill size, gift use, repeat rate and free bottles look about the same in both groups, so the counter is not what separates them. They also lean on Bla Bli Blu, the 50% margin brand, and log sales on fewer days.';
const diag=x=>{const R=[];
 if(x.rentp>=40)R.push(['Rent too high','Renegotiate to revenue share or rent ≤ '+L(x.g*0.25)+' (25% of gross). Set an exit date if refused.']);
 if(x.age!=null&&x.age<=4)R.push(['Still ramping','Judge at month 6 on the gross trend, not CM2.']);
 if(x.bpd<4)R.push(['Low traffic','Inviter staff at peak hours, fresh testers, mall activation, review ask. Check kiosk position in the mall.']);
 if(x.gift!=null&&x.gift<20)R.push(['Gift offer skipped','Counter card step 1. Area manager checks bills weekly.']);
 if(x.logged<60)R.push(['Bills keyed late','Bill every sale at the counter, in real time. Check cash vs POS.']);
 if(x.bbb>=40)R.push(['Low-margin mix','Offer Fraganote or Jannat first on oud and gift asks.']);
 if(x.zero>=20)R.push(['Free-bottle leak','Code every ₹0 line; area manager approves testers.']);
 if(x.staffp>=30)R.push(['Staff cost high','One staff on weekdays, two on weekends, until gross grows.']);
 if(!R.length)R.push(['Near break-even','Counter card and review ask should close the gap.']);return R;};
$('iDiag').innerHTML='<tr><th>Kiosk</th><th>City</th><th class="num">Month #</th><th class="num">Gross/mo</th><th class="num">CM2/mo</th><th class="num">Rent %</th><th>Likely reasons</th><th>What to do</th></tr>'+NEG.sort((a,b)=>a.cm2-b.cm2).map(x=>{const d=diag(x);return '<tr><td class="kn">'+esc(x.name)+(x.comp?'<div class="hint">Competitor: '+esc(x.comp)+'</div>':'')+'</td><td>'+esc(x.city)+'</td><td class="num">'+(x.age??'–')+'</td><td class="num">'+K(x.g).replace('+','')+'</td><td class="num down">'+K(x.cm2)+'</td><td class="num'+(x.rentp>=40?' down':'')+'">'+x.rentp.toFixed(0)+'%</td><td>'+d.map(r=>'<span class="tag">'+r[0]+'</span>').join(' ')+'</td><td><ul class="tight">'+d.map(r=>'<li>'+r[1]+'</li>').join('')+'</ul></td></tr>';}).join('');
const C=A.filter(x=>x.comp),N=A.filter(x=>!x.comp);const avg=(a,k)=>a.reduce((s,x)=>s+x[k],0)/a.length;
const byC=w=>A.filter(x=>x.comp&&x.comp.includes(w));
$('iComp').innerHTML='<table><tr><th></th><th class="num">Competitor in mall ('+C.length+')</th><th class="num">No tracked competitor ('+N.length+')</th></tr><tr><td>Avg CM2 / month</td><td class="num">'+L(avg(C,'cm2'))+'</td><td class="num">'+L(avg(N,'cm2'))+'</td></tr><tr><td>Avg gross / month</td><td class="num">'+K(avg(C,'g')).replace('+','')+'</td><td class="num">'+K(avg(N,'g')).replace('+','')+'</td></tr><tr><td>Avg rent / month</td><td class="num">'+K(avg(C,'rent')).replace('+','')+'</td><td class="num">'+K(avg(N,'rent')).replace('+','')+'</td></tr></table>'+
 '<p><b>No, competition isn\'t what\'s hurting CM2.</b> Kiosks that share a mall with MYOP, Ajmal or Perfume Point sell more on average, and their CM2 is about the same as the rest. The pattern is that competitors pick the bigger, pricier malls, so those kiosks also pay more rent.</p>'+
 '<ul><li><b>Where it goes wrong:</b> '+C.filter(x=>x.cm2<0).sort((a,b)=>a.cm2-b.cm2).map(x=>esc(x.name)+' ('+K(x.cm2)+', rent '+x.rentp.toFixed(0)+'%)').join('; ')+'. Most have rent at 40%+ of gross: a rent problem first.</li>'+
 '<li><b>Where we beat them:</b> '+C.filter(x=>x.cm2>=0).sort((a,b)=>b.cm2-a.cm2).map(x=>esc(x.name)+' ('+K(x.cm2)+')').join('; ')+'.</li>'+
 '<li>MYOP malls: '+byC('MYOP').length+' kiosks, avg '+K(avg(byC('MYOP'),'cm2'))+'. Ajmal malls: '+byC('Ajmal').length+', avg '+K(avg(byC('Ajmal'),'cm2'))+'.</li>'+
 '<li><b>What to watch:</b> MYOP\'s 1 lakh Google reviews win the "perfume near me" search inside these malls. Start the review ask here first.</li></ul><p class="note">Competitor map from Market Analyst v2 plus Ajmal at Viviana/Lake Shore (CLAUDE.md). Lake Shore opened after Ajmal, so no before/after read is possible.</p>';
const regs={};A.forEach(x=>{(regs[x.region]=regs[x.region]||[]).push(x);});
$('iReg').innerHTML='<tr><th>Region</th><th class="num">Kiosks</th><th class="num">Profitable</th><th class="num">CM2 / month</th><th class="num">Rent % gross</th></tr>'+Object.entries(regs).map(([r,a])=>({r,a,c:a.reduce((s,x)=>s+x.cm2,0),rp:a.reduce((s,x)=>s+x.rent,0)/a.reduce((s,x)=>s+x.g,0)*100})).sort((a,b)=>a.c-b.c).map(o=>'<tr><td>'+esc(o.r)+'</td><td class="num">'+o.a.length+'</td><td class="num">'+o.a.filter(x=>x.cm2>=0).length+'</td><td class="num '+(o.c<0?'down':'up')+'">'+K(o.c)+'</td><td class="num">'+o.rp.toFixed(0)+'%</td></tr>').join('');
$('iRegNote').textContent='Kolkata is the clearest pattern in the network: Tier-1 rents, the one thing CLAUDE.md says never to chase. City mapping is mine from mall names; Capital Mall, Aurum Square and the pop-up are unmapped. Please correct any that are wrong.';
const late=A.filter(x=>x.logged<60&&x.possible>20&&x.name!=='All Scent Popup').sort((a,b)=>a.logged-b.logged);
$('iData').innerHTML='<ul><li><b>Bills keyed late at '+late.length+' kiosks:</b> '+late.map(x=>esc(x.name)+' ('+x.logged.toFixed(0)+'% of days)').join('; ')+'. Daily sales are being entered in batches. That hides real days, breaks the WhatsApp bill message and is a cash-control risk.</li>'+
 '<li><b>Repeat rates look too high at a few kiosks</b> (MGF Jaipur, Pink Square, RR Surat at 27 to 41% vs a 9% network median). Likely staff entering the same number. Check before trusting them.</li>'+
 '<li><b>CM1 is a flat 55% in the MIS.</b> Switch the P&amp;L tab to 53% to see the true brand blend. Free bottles are not in the MIS at all.</li>'+
 '<li><b>MIS and POS gross differ</b> for some kiosks (e.g. Pacific D21: MIS ₹2.63 L vs POS ₹3.07 L in Nov). P&amp;L uses the MIS.</li></ul>';
const h=location.hash.slice(1);show(tabs.some(t=>t[0]===h)?h:'weekly');
}

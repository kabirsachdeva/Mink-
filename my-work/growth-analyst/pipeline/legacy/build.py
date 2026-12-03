import os
S=r"C:/Users/KABIR'~1/AppData/Local/Temp/claude/5bb3f19340b53a36/09b5e445-7b77-49de-a6ae-6c2e4f5d9eb5/scratchpad/"
D=r"C:/Users/Kabir's PC/allscents-by-mink/my-work/growth-analyst/"
src=open(D+'data/archive/2026-12-02-dashboard.html',encoding='utf-8').read()
addon=open(S+'addon.html',encoding='utf-8').read()
js=open(S+'addon.js',encoding='utf-8').read()
data=open(S+'pnl.json',encoding='utf-8').read().replace('</','<\\/')
css="""
.tabbar{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 22px;position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:5;border-bottom:1px solid var(--line)}
.tabbar button{font:inherit;font-size:14px;padding:8px 14px;border:1px solid var(--line);background:var(--card);border-radius:999px;cursor:pointer;color:var(--ink)}
.tabbar button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
main{max-width:1240px}
.hero h1{font-size:14px}
.ctl{display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.ctl label{font-size:13px;color:var(--muted);display:flex;gap:6px;align-items:center}
.ctl select,.ctl button,#pDetail button{font:inherit;font-size:14px;padding:6px 10px;border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink)}
.ctl button,#pDetail button{cursor:pointer}
.scroll{overflow-x:auto}
table.pl{font-size:13px}table.pl td,table.pl th{white-space:nowrap;padding:7px 8px}
table.pl th{cursor:pointer;user-select:none}table.pl th.sorted{color:var(--ink)}
table.pl tbody tr{cursor:pointer}table.pl tbody tr:hover{background:#f6f1ea}
table.pl tfoot td{font-weight:600;border-top:2px solid var(--ink)}
table.pl tr.sub td{font-weight:600;background:#faf6f0}table.pl tr.cm2 td{font-weight:700;border-top:2px solid var(--ink)}
td.kn{font-weight:500;white-space:normal!important;min-width:180px}
.down{color:var(--down)}.up{color:var(--up)}
.hint{font-size:12px;color:var(--muted);font-weight:400}
.note{font-size:13px;color:var(--muted);margin:10px 0 0}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:18px;margin-bottom:18px}.two .card{margin-bottom:0}
.good{border-top:4px solid var(--up)}.bad{border-top:4px solid var(--down)}
table.mini td{padding:7px 4px}
.tag{display:inline-block;font-size:11.5px;padding:2px 7px;border-radius:999px;background:#f3e6dc;color:var(--accent);margin:1px 0;white-space:nowrap}
ul.tight{margin:0;padding-left:16px}ul.tight li{margin:2px 0;font-size:13px}
#iDiag td{vertical-align:top;font-size:13.5px}
.steps li{margin:9px 0}
details.legend{margin-top:12px;font-size:13px}details.legend summary{cursor:pointer;color:var(--accent)}
.flows td{font-size:13.5px;vertical-align:top}
code{background:#f3e6dc;padding:1px 5px;border-radius:4px}
@media(max-width:600px){main{padding:16px 12px 40px}.tabbar button{padding:7px 10px;font-size:13px}}
"""
out=src.replace('</style>',css+'</style>',1)
out=out.replace('<body><main>','<body><main><nav class="tabbar" id="tabbar"></nav><div id="tab-weekly" class="tab">',1)
out=out.replace('</main>','</div>'+addon+'</main><script type="application/json" id="pnl">'+data+'</script>',1)
out=out.replace('</script></body></html>','</script><script>'+js+'</script></body></html>')
open(D+'dashboard.html','w',encoding='utf-8').write(out)
print(len(out))

import json,os
from playwright.sync_api import sync_playwright
SEED="""(()=>{let s=%d>>>0;Math.random=()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}})();"""
RUN="""([type,mode,control,approveFix])=>{const m=window.__m;m.init(mode);document.getElementById('auto').checked=!control;
const tgt={memleak:['node-3','mem',92],overheat:['node-4','temp',90],diskfill:['node-2','disk',90]}[type];
m.inject(type);const t0=m.S.t;let warn=null,warnEta=null,d25=null,e25=null,act=null,actKind=null,limit=null,maxv=0;
for(let i=0;i<150;i++){m.tick();const n=m.nd(tgt[0]);const S=m.S;
 {const e=m.eta(n,tgt[1]);if(d25===null&&e!==null&&e<=25){d25=S.t-t0;e25=e}}
 if(warn===null&&S.log.some(e=>e.txt.startsWith('Early warning: '+tgt[0]))){warn=S.t-t0;warnEta=m.eta(n,tgt[1])}
 if(!control&&act===null){ if(n.state==='drained'){act=S.t-t0;actKind='drain'} else if(S.plan&&S.plan.node===tgt[0]){act=S.t-t0;actKind='survival';S.plan.opts.forEach((o,j)=>m.applyPlan(j))} }
 if(approveFix&&S.inc&&S.inc.status==='awaiting'&&!control)m.approve();
 maxv=Math.max(maxv,n.v[tgt[1]]); if(limit===null&&n.v[tgt[1]]>=tgt[2])limit=S.t-t0;}
return {d25,e25,warn,warnEta,act,actKind,limit,maxv:Math.round(maxv*10)/10,status:m.S.inc&&m.S.inc.status}}"""
out=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for type in ['memleak','overheat','diskfill']:
        for mode in ['backup','nobackup']:
            for seed in range(1,11):
                r={}
                for ctrl,ap,key in [(True,False,'control'),(False,False,'failover'),(False,True,'fullloop')]:
                    pg=b.new_page(); pg.add_init_script(SEED%seed)
                    pg.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'console_instrumented.html')); pg.wait_for_timeout(150)
                    r[key]=pg.evaluate(RUN,[type,mode,ctrl,ap]); pg.close()
                out.append({'type':type,'mode':mode,'seed':seed,**r})
    b.close()
json.dump(out,open('results/sim_results.json','w'),indent=1)
print(len(out))

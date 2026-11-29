import json,statistics as st
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Liberation Serif'; plt.rcParams['font.size']=10
d=json.load(open('results/sim_results.json'))
types=[('memleak','Memory leak\n(node-3)'),('overheat','GPU overheating\n(node-4)'),('diskfill','Disk filling\n(node-2)')]
# Fig 7.1 forecast abs error at two decision points (spare-node mode control runs = same physics); use both modes pooled
fig,ax=plt.subplots(figsize=(6.2,3.0),dpi=300)
x=range(len(types));w=0.36
e60=[];e25=[];s60=[];s25=[]
for t,_ in types:
    C=[r['control'] for r in d if r['type']==t]
    a=[abs(c['warnEta']-(c['limit']-c['warn'])) for c in C]; b=[abs(c['e25']-(c['limit']-c['d25'])) for c in C if c['d25'] is not None]
    e60.append(st.mean(a)); e25.append(st.mean(b))
b1=ax.bar([i-w/2 for i in x],e60,w,color='#9E9E9E',label='At first warning (forecast <= 60 min)')
b2=ax.bar([i+w/2 for i in x],e25,w,color='#8A1C1C',label='At action point (forecast <= 25 min)')
for bars in (b1,b2):
    for r in bars: ax.text(r.get_x()+r.get_width()/2,r.get_height()+0.6,f'{r.get_height():.1f}',ha='center',fontsize=8.5)
ax.set_xticks(list(x)); ax.set_xticklabels([l for _,l in types]); ax.set_ylabel('Mean absolute error (simulated min)')
ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#DDDDDD',lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False,fontsize=8.5,loc='upper right'); ax.set_ylim(0,max(e60)*1.25)
plt.tight_layout(); plt.savefig('results/c7_1.png')
# Fig 7.2 time to limit: control vs survival plan (no spare node), median with min-max whiskers
fig,ax=plt.subplots(figsize=(6.2,3.3),dpi=300)
labs=[]
for i,(t,l) in enumerate(types):
    rs=[r for r in d if r['type']==t and r['mode']=='nobackup']
    c=[r['control']['limit'] for r in rs]; f=[r['failover']['limit'] for r in rs if r['failover']['limit'] is not None]
    for j,(vals,col,lab) in enumerate([(c,'#9E9E9E','No action (control)'),(f,'#8A1C1C','Survival plan applied')]):
        m=st.median(vals); xx=i+(-0.15 if j==0 else 0.15)
        ax.errorbar(xx,m,yerr=[[m-min(vals)],[max(vals)-m]],fmt='o',color=col,capsize=4,ms=6,label=lab if i==0 else None)
        ax.text(xx+0.06,m,f'{m:g}',fontsize=8.5,va='center')
    labs.append(f'{l}\nwith plan: limit in {len(f)}/10')
ax.set_xticks(range(3)); ax.set_xticklabels(labs,fontsize=8.6); ax.set_ylabel('Minutes from injection to limit\n(simulated, median, min-max)')
ax.set_ylim(0,160); ax.set_xlim(-0.5,2.6); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#DDDDDD',lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False,fontsize=8.5,loc='upper left')
plt.tight_layout(); plt.savefig('results/c7_2.png')
# Fig 9.1 plan by capstone week
fig,ax=plt.subplots(figsize=(6.4,3.3),dpi=300)
rows=[('Study and literature survey',1,4,'done'),('Gap analysis and architecture',4,9,'done'),('Requirements and ADRs',6,11,'done'),('Prototype console (O1, O2)',11,15,'done'),
('Testbed and telemetry (O3)',16,19,'plan'),('Diagnosis agent + memory (O4)',18,23,'plan'),('Forecast models + StackStorm (O2 full)',20,25,'plan'),('Paired experiment, 60 runs (O5)',24,28,'plan'),('Analysis, paper, final report',27,30,'plan')]
for i,(n,a,b,s) in enumerate(rows):
    ax.barh(len(rows)-1-i,b-a+1,left=a-0.5,color='#8A1C1C' if s=='done' else 'white',edgecolor='#8A1C1C',height=0.55)
    ax.text(0,len(rows)-1-i,n,ha='right',va='center',fontsize=8.6)
for g,wk in [('G0',2),('R1',6),('PDR',15),('CDR',18),('Final',30)]:
    ax.axvline(wk,color='#666',ls=':',lw=0.8); ax.text(wk,len(rows)-0.3,g,ha='center',fontsize=8,color='#333',bbox=dict(fc='white',ec='none',pad=0.4))
ax.axvline(15.5,color='#000',lw=0.9); ax.text(8,-1.15,'Semester VII (CP1 weeks 1-15)',ha='center',fontsize=8.5,bbox=dict(fc='white',ec='none',pad=0.5)); ax.text(23,-1.15,'Semester VIII (CP2 weeks 1-15)',ha='center',fontsize=8.5,bbox=dict(fc='white',ec='none',pad=0.5))
ax.set_xlim(0.5,31); ax.set_ylim(-1.6,len(rows)+0.2); ax.set_yticks([]); ax.set_xticks([1,5,10,15,20,25,30]); ax.set_xticklabels(['W1','W5','W10','W15','CP2 W5','CP2 W10','CP2 W15'],fontsize=8)
ax.spines[['top','right','left']].set_visible(False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(fc='#8A1C1C',ec='#8A1C1C',label='Completed'),Patch(fc='white',ec='#8A1C1C',label='Planned')],frameon=False,fontsize=8,loc='lower right',bbox_to_anchor=(1,1.02),ncol=2)
plt.tight_layout(); plt.savefig('results/c9_1.png',bbox_inches='tight')
print(e60,e25)

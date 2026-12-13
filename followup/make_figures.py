"""Draw revised and new publication figures from aggregate tables only."""
from pathlib import Path
import argparse
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch,FancyBboxPatch
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output-dir',type=Path,default=ROOT/'followup/figures');p.add_argument('--checks-dir',type=Path,default=ROOT/'followup/expected');a=p.parse_args();a.output_dir.mkdir(parents=True,exist_ok=True)
read=lambda p:pd.read_csv(p,sep='\t')
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif','DejaVu Serif'],'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white'})
blue='#275D79';grey='#666666';dark='#202020';light='#b1b1b1';labels=['Military men','Civilian men','Civilian women']
def save(fig,name):
 for ext in ['png','pdf','svg']:fig.savefig(a.output_dir/f'{name}.{ext}',dpi=400,bbox_inches='tight',pad_inches=.12)
 plt.close(fig)
def dot(ax,x,lo,hi,y,c,marker='o',filled=True):ax.errorbar(x,y,xerr=[[x-lo],[hi-x]],fmt=marker,color=c,mfc=c if filled else 'white',mec=c,capsize=2,ms=4.5,lw=1.1)
def forest(ax,xlim=(-.2,.5)):
 ax.axvline(0,color='#888888',ls='--',lw=.8);ax.set_xlim(*xlim);ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0);ax.grid(axis='y',color='#eeeeee',lw=.5)
D=read(ROOT/'expected/contact_phase9/bootstrap_standardised.tsv');H=read(ROOT/'expected/contact_nicol/joint_regressions.tsv');H=H[~H.age_adjusted];R=read(a.checks_dir/'robustness.tsv');R0=R[R.specification=='Archived']
fig,ax=plt.subplots(1,2,figsize=(6.6,4.0),gridspec_kw={'width_ratios':[1.25,1]});fig.subplots_adjust(left=.30,right=.98,bottom=.17,top=.81,wspace=.30)
for i,j in enumerate([1,2,3]):
 y=5-i*2
 for stat,term,y0,c in [('beta_Q','Q',y,grey),('beta_V','V',y-1,blue)]:
  b=D[(D['sample'].astype(str)==str(j))&(D.statistic==stat)].iloc[0];h=H[(H.study==j)&(H.term==term)].iloc[0];dot(ax[0],h.beta,h.low,h.high,y0+.15,c,'o',False);dot(ax[0],b.estimate,b.lo,b.hi,y0-.15,c,'s')
 b=D[(D['sample'].astype(str)==str(j))&(D.statistic=='beta_V_minus_Q')].iloc[0];h=R0[R0.study==j].iloc[0];dot(ax[1],h.contrast,h.contrast_low,h.contrast_high,y-.35,dark,'o',False);dot(ax[1],b.estimate,b.lo,b.hi,y-.65,dark,'s')
for z in ax:forest(z,(-.20,.50));z.set_ylim(-.5,5.5);z.set_xlabel('Standardised coefficient');z.set_xticks([-.2,0,.2,.4])
ax[0].set_yticks(range(5,-1,-1),[f'{g} • quantity' if k==0 else 'quality' for g in labels for k in range(2)]);ax[1].set_yticks([4.5,2.5,.5],['','','']);ax[1].set_xlabel('Quality − quantity');ax[0].set_title('A  Joint slopes',loc='left',fontweight='bold');ax[1].set_title('B  Direct contrasts',loc='left',fontweight='bold');fig.legend(handles=[Line2D([0],[0],marker='o',mfc='white',color=dark,label='HC3'),Line2D([0],[0],marker='s',color=dark,label='Bootstrap')],loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(.65,.99));save(fig,'figure_caseB_slopes')
# Single structural schematic; optional restrictions are specified in Table 1.
fig,ax=plt.subplots(figsize=(6.6,3.55)); ax.set_xlim(0,10);ax.set_ylim(0,5.4);ax.axis('off')
coords={'C':(.7,2.7),'H':(3.2,4.0),'B':(3.2,1.3),'R':(6.2,2.7),'Y':(9.3,2.7),'eH':(3.2,3.35),'eB':(3.2,1.95)}
for name,(x,y) in coords.items():
 if name.startswith('e'):
  ax.add_patch(plt.Circle((x,y),.22,fc='white',ec=grey,lw=.9,zorder=5));ax.text(x,y,r'$\varepsilon_'+name[1]+r'$',ha='center',va='center',zorder=6,fontsize=10)
 else:
  ax.add_patch(FancyBboxPatch((x-.35,y-.23),.70,.46,boxstyle='round,pad=.03',ec=dark,fc='white',lw=1,zorder=5));ax.text(x,y,name,ha='center',va='center',fontweight='bold',zorder=6)
def arrow(fr,to,rad=0,col=grey,ls='-',style='-|>'):
 p=np.array(coords[fr]);q=np.array(coords[to]);d=q-p
 def k(n):return .23/np.linalg.norm(d) if n.startswith('e') else min(.39/max(abs(d[0]),1e-10),.26/max(abs(d[1]),1e-10))
 ax.add_patch(FancyArrowPatch(p+k(fr)*d,q-k(to)*d,connectionstyle=f'arc3,rad={rad}',arrowstyle=style,mutation_scale=12,color=col,lw=1.5 if col==blue else 1.0,linestyle=ls,zorder=3))
for fr,to,rad in [('C','H',0),('C','B',0),('C','R',0),('H','R',0),('B','R',0),('H','Y',-.13),('B','Y',.13),('R','Y',0),('eH','H',0),('eB','B',0)]:arrow(fr,to,rad)
arrow('eH','eB',.9,blue,'-','<->')
# route optional path above the diagram, well clear of the regression paths
ax.add_patch(FancyArrowPatch((.7,2.96),(9.3,2.96),connectionstyle='arc3,rad=-.50',arrowstyle='-|>',mutation_scale=12,color=blue,lw=1.5,ls='--',zorder=2))
ax.text(5,5.12,'Optional direct C–Y path',ha='center',color=blue,fontsize=10,bbox=dict(fc='white',ec='none',pad=1))
# a separated legend avoids putting labels on regression lines
ax.plot([.6,1.3],[.44,.44],color=blue,lw=1.5);ax.text(1.45,.44,'Optional residual covariance (double-headed curve)',va='center',fontsize=9)
ax.plot([.6,1.3],[.10,.10],color=blue,lw=1.5,ls='--');ax.text(1.45,.10,'Optional direct path (dashed); grey = retained regressions',va='center',fontsize=9)
save(fig,'figure_caseA_structure')
# Shared-factor scenarios: original curve plus contrasting loadings at 10%.
F=read(ROOT/'expected/contact_phase9/hypothetical_shared_factor.tsv');A=read(a.checks_dir/'alternative_shared_factor.tsv')
fig,axs=plt.subplots(1,2,figsize=(6.7,3.65),gridspec_kw={'width_ratios':[1,1.12]});fig.subplots_adjust(left=.11,right=.98,bottom=.20,top=.75,wspace=.50)
cols=[grey,blue,dark];marks=['o','s','^']
for j,(g,col,m) in enumerate(zip(labels,cols,marks),1):
 f=F[F['sample']==j].sort_values('shared_variance_fraction');axs[0].plot(100*f.shared_variance_fraction,f.contrast,marker=m,ms=3,color=col,ls=[':', '-', '--'][j-1],label=g)
 zero=f[f.contrast.abs()<1e-10];axs[0].scatter(100*zero.shared_variance_fraction,zero.contrast,facecolors='white',edgecolors=col,marker=m,s=30,zorder=5)
 for i,k in enumerate(['quality_outcome','both_exposures_outcome','quantity_outcome']):
  row=A[(A.study==j)&(A.scenario==k)].iloc[0];axs[1].plot(row.contrast,2-i+(j-2)*.15,marker=m,ms=5,color=col,ls='none')
axs[0].axhline(0,color=light,ls='--');axs[0].set(xlabel='Assumed shared variance (%)',ylabel='Quality − quantity');axs[0].set_title('A  Quality and outcome',loc='left',fontweight='bold',fontsize=10)
axs[1].set_yticks([2,1,0],['V + Y','Q + V + Y','Q + Y']);axs[1].set_ylim(-.45,2.45);axs[1].set_xlim(0,.46);axs[1].set_xlabel('Quality − quantity');axs[1].set_title('B  Alternative loadings (10%)',loc='left',fontweight='bold',fontsize=10);axs[1].grid(axis='x',alpha=.2)
fig.legend(handles=[Line2D([0],[0],marker=m,color=c,ls='none',label=g) for m,c,g in zip(marks,cols,labels)],loc='upper center',ncol=3,frameon=False,bbox_to_anchor=(.52,.99),fontsize=9)
save(fig,'figure_S1_shared_factor')
# All 17 additive specs in grouped forest panels, incl direct contrast covariance-based intervals.
fig,ax=plt.subplots(1,2,figsize=(6.6,6.6),gridspec_kw={'width_ratios':[1,1]});fig.subplots_adjust(left=.43,right=.98,top=.90,bottom=.09,wspace=.28)
y=[];ticks=[];names=[];pos=0
for j,g in enumerate(labels,1):
 ticks.append(-pos);names.append(g);pos+=1
 for r in R[(R.study==j)&~((R.study==1)&(R.specification=='Exclude under 4 min'))].itertuples():
  yy=-pos;ticks.append(yy);names.append(f'{r.specification} ({r.n})');dot(ax[0],r.beta_v,r.v_low,r.v_high,yy,blue,'s');dot(ax[1],r.contrast,r.contrast_low,r.contrast_high,yy,dark,'D');pos+=1
 pos+=.6
for z in ax:forest(z,(-.20,.50));z.set_ylim(-pos+.2,1);z.set_xticks([-.2,0,.2,.4]);z.set_yticks(ticks);z.set_xlabel('Standardised coefficient')
ax[0].set_yticklabels(names,fontsize=8);ax[1].set_yticklabels([]);ax[1].set_xlabel('Quality − quantity');ax[0].set_title('A  Quality',loc='left',fontweight='bold');ax[1].set_title('B  Quality − quantity',loc='left',fontweight='bold');save(fig,'figure_S2_robustness')
B=read(a.checks_dir/'quality_bins_equal_width.tsv');S=read(a.checks_dir/'quality_summary.tsv');fig,axs=plt.subplots(3,1,figsize=(6.6,4.8),sharex=True,sharey=True);fig.subplots_adjust(hspace=.45)
for j,(ax,g) in enumerate(zip(axs,labels),1):
 b=B[B.study==j];s=S[S.study==j].iloc[0];ax.bar(b.lower,100*b.fraction,color=blue,width=.5,align='edge',edgecolor='white',linewidth=.6);ax.set_title(f'{g} (n = {int(s.n)}): skew {s["skew"]:.2f} | ≥ 6.5: {100*s.fraction_ge_6_5:.1f}%',loc='left',fontsize=10);ax.set_ylabel('%');ax.set_ylim(0,40);ax.grid(axis='y',alpha=.2)
axs[-1].set_xticks(np.arange(1,7.1,1));axs[-1].set_xlim(1,7);axs[-1].set_xlabel('Archived quality score (0.5-point bins; percent of sample)');save(fig,'figure_S3_quality_distribution')
I=read(ROOT/'expected/contact_nicol_psychometrics/items.tsv');I=I[(I.scale=='Y')&(I.scoring=='archived')];fig,ax=plt.subplots(figsize=(6.6,3));fig.subplots_adjust(left=.12,right=.97,bottom=.19,top=.80)
for j,(g,col,m) in enumerate(zip(labels,[grey,blue,dark],['o','s','^']),1):
 b=I[I.study==j];ax.plot(b.item+(j-2)*.12,b.corrected_item_total,marker=m,ms=4.5,color=col,label=g,linestyle='none')
ax.axhline(0,color=light,ls='--');ax.axvspan(10.65,11.35,color='#dce6ed',alpha=.8);ax.set_xticks(range(1,12));ax.set(xlabel='Attitude item (WM)',ylabel='Corrected item–rest r',ylim=(-.8,.85),xlim=(.65,11.4));ax.legend(loc='lower center',bbox_to_anchor=(.5,1.02),ncol=3,frameon=False,fontsize=9);ax.grid(axis='y',alpha=.2);save(fig,'figure_S4_item_rest')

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
# Case A schematic. Arrows mark specified regressions, not causal identification.
from matplotlib.path import Path as MPath
fig,axs=plt.subplots(3,1,figsize=(6.6,6.1));fig.subplots_adjust(hspace=.45)
coords={'C':(.08,.50),'H':(.33,.80),'B':(.33,.20),'R':(.62,.50),'Y':(.91,.50),'eH':(.33,1.10),'eB':(.33,-.10)}
fits=read(ROOT/'expected/contact_taschler/model_fit.tsv')
for ax,model,title,free,direct in zip(axs,['A1_inferred','A2_free_cov','A3_free_cov_direct'],['A  Restricted (2 df)','B  Free residual covariance (1 df)','C  Also free direct path (saturated, 0 df)'],[False,True,True],[False,False,True]):
 ax.set_xlim(-.02,1.02);ax.set_ylim(-.28,1.40);ax.axis('off');ax.set_title(title,loc='left',fontweight='bold',pad=2)
 for name,(x,y) in coords.items():
  if name.startswith('e'):ax.text(x,y,r'$\varepsilon_'+name[1]+r'$',ha='center',va='center',fontsize=10,color=grey)
  else:ax.add_patch(FancyBboxPatch((x-.044,y-.12),.088,.24,boxstyle='round,pad=.004',ec=dark,fc='white',lw=.8,zorder=3));ax.text(x,y,name,ha='center',va='center',zorder=5,fontweight='bold')
 def edge(fr,to):
  p=np.array(coords[fr]);q=np.array(coords[to]);d=q-p
  def k(n):return min(.048/max(abs(d[0]),1e-10),.124/max(abs(d[1]),1e-10)) if not n.startswith('e') else min(.022/max(abs(d[0]),1e-10),.08/max(abs(d[1]),1e-10))
  return p+k(fr)*d,q-k(to)*d
 def arrow(fr,to,col=grey,rad=0):
  p,q=edge(fr,to);ax.add_patch(FancyArrowPatch(p,q,connectionstyle=f'arc3,rad={rad}',arrowstyle='-|>',mutation_scale=9,color=col,lw=1.05,shrinkA=0,shrinkB=0,zorder=4))
 def routed(points,style,col,ls='-'):
  path=MPath(points,[MPath.MOVETO]+[MPath.LINETO]*(len(points)-1));ax.add_patch(FancyArrowPatch(path=path,arrowstyle=style,mutation_scale=10,color=col,lw=1.4,linestyle=ls,zorder=4))
 for fr,to,rad in [('C','H',0),('C','B',0),('C','R',0),('H','R',0),('B','R',0),('H','Y',-.13),('B','Y',.13),('R','Y',0)]:arrow(fr,to,rad=rad)
 arrow('eH','H');arrow('eB','B')
 if free:
  routed([(.305,1.10),(.22,1.10),(.22,-.10),(.305,-.10)],'<->',blue)
  ax.text(.22,.50,'free',color=blue,fontsize=8,ha='center',bbox=dict(fc='white',ec='none',pad=.6),zorder=5)
 else:ax.text(.22,1.10,'cov = 0',color=grey,fontsize=8,ha='center')
 if direct:
  routed([(.08,.625),(.08,1.30),(.91,1.30),(.91,.625)],'-|>',blue,'--')
  ax.text(.65,1.31,'direct C → Y',color=blue,fontsize=8,ha='center',bbox=dict(fc='white',ec='none',pad=.6),zorder=5)
 vals=fits[fits.model==model].sort_values('study').chi_square
 ax.text(.99,-.19,'Discrepancy (men / women): '+ ' / '.join(f'{v:.3f}' for v in vals),ha='right',va='center',fontsize=9)
save(fig,'figure_caseA_structure')
# All 17 additive specs in grouped forest panels, incl direct contrast covariance-based intervals.
fig,ax=plt.subplots(1,2,figsize=(6.6,6.6),gridspec_kw={'width_ratios':[1,1]});fig.subplots_adjust(left=.43,right=.98,top=.90,bottom=.09,wspace=.28)
y=[];ticks=[];names=[];pos=0
for j,g in enumerate(labels,1):
 ticks.append(-pos);names.append(g);pos+=1
 for r in R[R.study==j].itertuples():
  yy=-pos;ticks.append(yy);names.append(f'{r.specification} ({r.n})');dot(ax[0],r.beta_v,r.v_low,r.v_high,yy,blue,'s');dot(ax[1],r.contrast,r.contrast_low,r.contrast_high,yy,dark,'D');pos+=1
 pos+=.6
for z in ax:forest(z,(-.20,.50));z.set_ylim(-pos+.2,1);z.set_xticks([-.2,0,.2,.4]);z.set_yticks(ticks);z.set_xlabel('Standardised coefficient')
ax[0].set_yticklabels(names,fontsize=8);ax[1].set_yticklabels([]);ax[0].set_title('A  Quality',loc='left',fontweight='bold');ax[1].set_title('B  Quality − quantity',loc='left',fontweight='bold');save(fig,'figure_S2_robustness')
B=read(a.checks_dir/'quality_bins.tsv');S=read(a.checks_dir/'quality_summary.tsv');fig,axs=plt.subplots(3,1,figsize=(6.6,4.8),sharex=True,sharey=True);fig.subplots_adjust(hspace=.45)
for j,(ax,g) in enumerate(zip(axs,labels),1):
 b=B[B.study==j];s=S[S.study==j].iloc[0];ax.bar(range(len(b)),100*b.fraction,color=[blue]*(len(b)-1)+['#758d9f'],width=.8);ax.set_title(f'{g} (n = {int(s.n)}): skew {s["skew"]:.2f} | ≥ 6.5: {100*s.fraction_ge_6_5:.1f}%',loc='left',fontsize=10);ax.set_ylabel('%');ax.set_ylim(0,40);ax.grid(axis='y',alpha=.2)
axs[-1].set_xticks(range(len(b)),[f'{l:g}–<{u:g}' if u!=7 else '6.5–7' for l,u in zip(b.lower,b.upper)],fontsize=8);axs[-1].set_xlabel('Archived quality score (bins of unequal width; percent of sample)');save(fig,'figure_S3_quality_distribution')
I=read(ROOT/'expected/contact_nicol_psychometrics/items.tsv');I=I[(I.scale=='Y')&(I.scoring=='archived')];fig,ax=plt.subplots(figsize=(6.6,3));fig.subplots_adjust(left=.12,right=.97,bottom=.19,top=.80)
for j,(g,col,m) in enumerate(zip(labels,[grey,blue,dark],['o','s','^']),1):
 b=I[I.study==j];ax.plot(b.item,b.corrected_item_total,marker=m,ms=4,color=col,label=g,linestyle='-' if j==2 else '--' if j==3 else ':')
ax.axhline(0,color=light,ls='--');ax.axvspan(10.65,11.35,color='#dce6ed',alpha=.8);ax.set_xticks(range(1,12));ax.set(xlabel='Attitude item (WM)',ylabel='Corrected item–rest r',ylim=(-.8,.85),xlim=(.65,11.4));ax.legend(loc='lower center',bbox_to_anchor=(.5,1.02),ncol=3,frameon=False,fontsize=9);ax.grid(axis='y',alpha=.2);save(fig,'figure_S4_item_rest')

"""Draw two publication figures directly from frozen aggregate replication outputs.
No models refitted; no participant data required. Run from any directory."""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator, PercentFormatter
import numpy as np
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description="Draw figures from frozen or regenerated aggregate outputs.")
parser.add_argument('--source', choices=['reference','regenerated'], default='reference')
parser.add_argument('--output-dir', type=Path, default=ROOT/'generated')
args=parser.parse_args()
INPUT=(ROOT.parent/'expected'/'contact_phase9' if args.source=='reference' else ROOT.parent/'contact_phase9')
OUT=args.output_dir.resolve()
OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif','DejaVu Serif'], 'font.size':10, 'axes.titlesize':10.5,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':10,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.65,'savefig.facecolor':'white'})
D=pd.read_csv(INPUT/'bootstrap_standardised.tsv',sep='\t',dtype={'sample':str})
S=pd.read_csv(INPUT/'hypothetical_shared_factor.tsv',sep='\t')
blue='#275D79'; dark='#202020'; grey='#686868'
fig,axs=plt.subplots(1,2,figsize=(6.55,2.52),gridspec_kw={'width_ratios':[1,1]})
fig.subplots_adjust(left=.23,right=.985,bottom=.235,top=.81,wspace=.21)
for ax in axs:
 ax.set_xlim(-.22,.47);ax.set_ylim(-.45,2.45);ax.axvline(0,color='#828282',ls='--',lw=.8,zorder=0)
 ax.xaxis.set_major_locator(MultipleLocator(.2));ax.tick_params(axis='y',length=0,pad=6);ax.tick_params(axis='x',length=3)
 ax.spines['left'].set_visible(False); ax.set_yticks([2,1,0]);ax.grid(axis='y',color='#e5e5e5',lw=.65,zorder=0)
axs[0].set_yticklabels(['Military men\n(n = 95)','Civilian men\n(n = 367)','Civilian women\n(n = 374)'])
axs[1].set_yticklabels([])
axs[0].set_title('A  Joint regression slopes',loc='left',fontweight='bold',pad=8)
axs[1].set_title('B  Quality − quantity',loc='left',fontweight='bold',pad=8)
for i,j in enumerate(['1','2','3']):
 y=2-i
 for stat,dy,c,marker,fill in [('beta_Q',.16,grey,'o','white'),('beta_V',-.16,blue,'s',blue)]:
  row=D[(D['sample']==j)&(D.statistic==stat)].iloc[0]
  axs[0].errorbar(row.estimate,y+dy,xerr=[[row.estimate-row.lo],[row.hi-row.estimate]],fmt=marker,color=c,mfc=fill,mec=c,ms=4.8,capsize=2.3,lw=1.15,zorder=3)
 row=D[(D['sample']==j)&(D.statistic=='beta_V_minus_Q')].iloc[0]
 axs[1].errorbar(row.estimate,y,xerr=[[row.estimate-row.lo],[row.hi-row.estimate]],fmt='D',color=dark,ms=4.5,capsize=2.3,lw=1.15,zorder=3)
axs[0].set_xlabel('Standardised coefficient'); axs[1].set_xlabel('Difference in coefficients')
fig.legend(handles=[Line2D([0],[0],marker='o',color=grey,mfc='white',markersize=5,label='Quantity'),Line2D([0],[0],marker='s',color=blue,mfc=blue,markersize=5,label='Quality')],loc='upper center',bbox_to_anchor=(.57,.995),ncol=2,frameon=False,fontsize=9,handlelength=1.5,columnspacing=1.3)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'figure_1_nicol_slopes.{ext}',dpi=600)
plt.close(fig)
fig,ax=plt.subplots(figsize=(6.55,2.7));fig.subplots_adjust(left=.13,right=.975,bottom=.21,top=.81)
for i,label,color,ls,marker in [(1,'Military men',grey,':','o'),(2,'Civilian men',blue,'-','s'),(3,'Civilian women',dark,'--','^')]:
 z=S[S['sample']==i].sort_values('shared_variance_fraction');x=z.shared_variance_fraction.to_numpy(); y=z.contrast.to_numpy();
 ax.plot(x,y,label=label,color=color,ls=ls,marker=marker,ms=3.6,mfc='white' if i==1 else color,lw=1.35)
 # exact tabulated equality threshold, rather than a fitted empirical crossing
 eq=z.loc[z.contrast.abs()<1e-12].iloc[0];ax.plot(eq.shared_variance_fraction,0,marker=marker,mfc='white',mec=color,ms=5.1,zorder=5)
ax.axhline(0,color='#828282',ls='--',lw=.85,zorder=2);ax.set(xlim=(-.006,.306),ylim=(-.30,.28),xlabel='Assumed shared variance fraction',ylabel='Quality − quantity\n(standardised coefficients)')
ax.xaxis.set_major_locator(MultipleLocator(.05));ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.yaxis.set_major_locator(MultipleLocator(.1));ax.grid(axis='y',color='#e6e6e6',lw=.65,zorder=0)
ax.legend(loc='lower center',bbox_to_anchor=(.5,1.015),ncol=3,frameon=False,fontsize=9,handlelength=2.0,columnspacing=1.25)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'figure_S1_shared_factor.{ext}',dpi=600)
plt.close(fig)

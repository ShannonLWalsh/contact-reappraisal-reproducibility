"""Post-review aggregate checks. Retains the five original modules unchanged.
Usage: python followup/checks.py PATH_TO_ORIGINAL_OSF_ZIP [--output-dir PATH]
No participant-level output is written. Reference numbers in original tables remain historical.
"""
from pathlib import Path
import argparse,sys
import numpy as np,pandas as pd,statsmodels.api as sm
from scipy.stats import skew
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'contact_nicol'))
from read_sav import load_archive
parser=argparse.ArgumentParser();parser.add_argument('archive',type=Path);parser.add_argument('--output-dir',type=Path,default=ROOT/'followup/generated');args=parser.parse_args();out=args.output_dir;out.mkdir(parents=True,exist_ok=True)
read=lambda p:pd.read_csv(ROOT/'expected'/p,sep='\t')
ledger=read('contact_nicol/reproduction_ledger.tsv'); ref=read('contact_nicol/sample_audit.tsv'); rows=[]; corr=[]; hist=[]; dist=[]
for j,(d,_,h) in enumerate(load_archive(args.archive),1):
 assert h==ref.loc[ref.study==j,'sha256'].iloc[0], 'Unexpected input file'
 d.columns=d.columns.str.lower();d=d[d['filter_$']==1].copy() if j==2 else d.copy();y='womm_tot' if j==2 else 'wm_tot'; q='quan_tot';v='qual_tot'
 s=pd.DataFrame({'Q':d[q]*6/5,'V':d[v],'A':d.ia_tot,'P':d.pt_tot,'E':d.em_tot,'Y':d[y],'age':d.age})
 if j==1:
  s['years']=d.yrscol;cc=s.dropna(); assert len(cc)==94
  for r in ledger[(ledger.study==1)&(ledger.stat=='r')].itertuples():
   x,z=r.variable.split('~');pair=s[[x,z]].dropna();a=pair[x].corr(pair[z]);b=cc[x].corr(cc[z]);corr.append([x,z,r.published,len(pair),a,b,len(cc),abs(a-r.published)<.005000001,abs(b-r.published)<.005000001])
 # Fit all selected already reported additive specifications, plus listwise check and direct HC3 contrasts.
 def fit(sub,label,adjust='none',scoring='archived'):
  target=sub[y].copy()
  if scoring=='reverse':target+=(8-2*sub.wm11)/11
  if scoring=='omit':target=(11*target-(sub.wm11 if j==3 else sub.wm11r))/10
  a=pd.DataFrame({'Q':sub[q],'V':sub[v],'Y':target})
  cov=['age'] if adjust=='age' else ['age','work','educ','lang'] if adjust=='demographics' else []
  a=a.join(sub[cov]).dropna();z=(a[['Q','V','Y']]-a[['Q','V','Y']].mean())/a[['Q','V','Y']].std();X=z[['Q','V']]
  if adjust=='age': X=X.assign(age=(a.age-a.age.mean())/a.age.std())
  if adjust=='demographics':X=pd.concat([X,a[['age','work']],pd.get_dummies(a[['educ','lang']].astype(str),drop_first=True,dtype=float)],axis=1)
  m=sm.OLS(z.Y,sm.add_constant(X)).fit(cov_type='HC3'); c=np.zeros(len(m.params));c[1]=-1;c[2]=1;t=m.t_test(c);ci=m.conf_int()
  rows.append([j,label,len(a),m.params.Q,ci.loc['Q',0],ci.loc['Q',1],m.params.V,ci.loc['V',0],ci.loc['V',1],float(np.asarray(t.effect).item()),*t.conf_int()[0]])
 fit(d,'Archived');fit(d,'Age adjusted','age');fit(d[d.totaltime>=4],'Exclude under 4 min')
 if j==1:fit(d.loc[cc.index],'Listwise (no covariates)')
 else:
  fit(d.dropna(subset=['age','work','educ','lang']),'Matched demographic cases');fit(d,'Demographic adjustment','demographics');fit(d,'Omit WM11',scoring='omit')
  if j==3:fit(d,'Reverse WM11',scoring='reverse')
 # coarse bins aggregate only; 6.5 included in final bin
 bins=[1,3,4,4.5,5,5.5,6,6.5,7.000001];counts=np.histogram(d[v],bins=bins)[0];assert counts.sum()==len(d)
 for lo,hi,c in zip(bins[:-1],bins[1:],counts):hist.append([j,len(d),lo,min(hi,7),c,c/len(d)])
 dist.append([j,len(d),skew(d[v],bias=False),(d[v]>=6.5).mean(),(d[v]==7).mean()])
D=pd.DataFrame(corr,columns=['x','y','published','pairwise_n','pairwise_r','listwise_r','listwise_n','pairwise_matches','listwise_matches']);assert len(D)==28 and D.listwise_matches.all() and D.pairwise_matches.sum()==17
D.to_csv(out/'military_correlations.tsv',sep='\t',index=False,float_format='%.10g')
R=pd.DataFrame(rows,columns=['study','specification','n','beta_q','q_low','q_high','beta_v','v_low','v_high','contrast','contrast_low','contrast_high']);R.to_csv(out/'robustness.tsv',sep='\t',index=False,float_format='%.10g')
pd.DataFrame(hist,columns=['study','n','lower','upper','count','fraction']).to_csv(out/'quality_bins.tsv',sep='\t',index=False,float_format='%.10g')
pd.DataFrame(dist,columns=['study','n','skew','fraction_ge_6_5','fraction_eq_7']).to_csv(out/'quality_summary.tsv',sep='\t',index=False,float_format='%.10g')
# Confirm against archived regressions, including every coefficient/CI for matched specifications.
checks=[]
for r in R.itertuples():
 if r.specification=='Listwise (no covariates)':continue
 if r.specification in ['Archived','Age adjusted']:
  a=read('contact_nicol/joint_regressions.tsv');a=a[(a.study==r.study)&(a.age_adjusted==(r.specification=='Age adjusted'))];cols=('term','beta','low','high');keys=['Q','V']
 elif r.specification in ['Omit WM11','Reverse WM11']:
  a=read('contact_nicol_psychometrics/regression_sensitivity.tsv');a=a[(a.study.astype(str)==str(r.study))&(a.scoring==('omit_WM11' if r.specification=='Omit WM11' else 'harmonized'))];cols=('term','beta','low','high');keys=['Q','V']
 else:
  a=read('contact_revision/nicol_added_regressions.tsv');a=a[(a.study==r.study)&(a.specification=={'Exclude under 4 min':'exclude_under_4_minutes','Matched demographic cases':'same_complete_cases_unadjusted','Demographic adjustment':'demographic_complete_case'}[r.specification])];cols=('predictor','beta','lower','upper');keys=['quan_tot','qual_tot']
 for k,vals in zip(keys,[(r.beta_q,r.q_low,r.q_high),(r.beta_v,r.v_low,r.v_high)]):
  actual=a.loc[a[cols[0]]==k,list(cols[1:])].iloc[0].to_numpy(float);err=float(np.max(np.abs(actual-vals)));assert err<1e-7,(r,k,err);checks.append([r.study,r.specification,k,err])
pd.DataFrame(checks,columns=['study','specification','term','max_absolute_error']).to_csv(out/'prior_slope_checks.tsv',sep='\t',index=False,float_format='%.10g')
print('Military:',D.pairwise_matches.sum(),D.listwise_matches.sum(),(D.pairwise_r-D.published).abs().max(),(D.listwise_r-D.published).abs().max());print(R.to_string(index=False));print('Previous slope/interval checks:',len(checks))
# Contrasting equal-loading scenarios at the same illustrative 10% fraction.
# Full observed correlations recomputed directly, not estimated method variance.
scenarios=[]
for j,(d,_,_) in enumerate(load_archive(args.archive),1):
 d.columns=d.columns.str.lower();d=d[d['filter_$']==1] if j==2 else d;y='womm_tot' if j==2 else 'wm_tot';R=d[['quan_tot','qual_tot',y]].corr().to_numpy()
 for name,loading in [('none',[0,0,0]),('quality_outcome',[0,1,1]),('quantity_outcome',[1,0,1]),('both_exposures_outcome',[1,1,1])]:
  L=np.sqrt(.10)*np.array(loading);A=(R-np.outer(L,L))/np.sqrt(np.outer(1-L**2,1-L**2));mineig=np.linalg.eigvalsh(A).min();assert mineig>0;b=np.linalg.solve(A[:2,:2],A[:2,2]);scenarios.append([j,name,*(L**2),*b,b[1]-b[0],mineig])
pd.DataFrame(scenarios,columns=['study','scenario','m_q','m_v','m_y','beta_q','beta_v','contrast','min_eigen']).to_csv(out/'alternative_shared_factor.tsv',sep='\t',index=False,float_format='%.10g')

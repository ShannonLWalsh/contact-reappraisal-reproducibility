"""Aggregate-only revision diagnostics. Run with project root as argument."""
from pathlib import Path
import sys
import numpy as np,pandas as pd,statsmodels.api as sm
from scipy.stats import norm,skew,t
from statsmodels.stats.power import TTestIndPower
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]; out=Path(__file__).parent
read=lambda p:pd.read_csv(p,sep='\t')
sys.path.insert(0,str(root/'contact_nicol')); from read_sav import load_archive
rows=[]; dist=[]; atten=[]
alpha=read(root/'contact_nicol_psychometrics/scale_summary.tsv')
for j,(d,_,_) in enumerate(load_archive(Path(sys.argv[2]) if len(sys.argv)>2 else root/'z9juc-osfstorage-archive.zip'),1):
 d.columns=d.columns.str.lower(); d=d[d['filter_$']==1] if j==2 else d
 y='womm_tot' if j==2 else 'wm_tot'; q='quan_tot'; v='qual_tot'
 dist.append([j,len(d),skew(d[v],bias=False),(d[v]>=6.5).mean(),(d[v]==7).mean(),d.totaltime.min(),(d.totaltime<4).sum()])
 def fit(sub,label,adjust=False):
  names=[q,v,y]+(['age','work','educ','lang'] if adjust else []); a=sub[names].dropna(); z=a[[q,v,y]].apply(lambda s:(s-s.mean())/s.std()); X=z[[q,v]]
  if adjust: X=pd.concat([X,a[['age','work']],pd.get_dummies(a[['educ','lang']].astype(str),drop_first=True,dtype=float)],axis=1)
  m=sm.OLS(z[y],sm.add_constant(X)).fit(cov_type='HC3'); ci=m.conf_int()
  for k in [q,v]: rows.append([j,label,len(a),k,m.params[k],ci.loc[k,0],ci.loc[k,1],m.pvalues[k]])
 fit(d,'archived_joint');fit(d[d.totaltime>=4],'exclude_under_4_minutes')
 if j>=2: fit(d,'demographic_complete_case',True); fit(d.dropna(subset=['age','work','educ','lang']),'same_complete_cases_unadjusted')
 for scoring in (['archived','harmonized'] if j==3 else ['archived']):
  yy=d[y] if scoring=='archived' else d[y]+(8-2*d.wm11)/11
  R=pd.concat([d[q],d[v],yy],axis=1).corr().to_numpy(); rel=[float(alpha[(alpha.study==j)&(alpha.scale==k)&(alpha.scoring==(scoring if k=='Y' else 'archived'))].alpha.iloc[0]) for k in ['Q','V','Y']]
  adj=R/np.sqrt(np.outer(rel,rel)); np.fill_diagonal(adj,1); b=np.linalg.solve(R[:2,:2],R[:2,2]); ba=np.linalg.solve(adj[:2,:2],adj[:2,2]); atten.append([j,scoring,*rel,*b,b[1]-b[0],*ba,ba[1]-ba[0],np.linalg.eigvalsh(adj).min()])
pd.DataFrame(rows,columns=['study','specification','n','predictor','beta','lower','upper','p']).to_csv(out/'nicol_added_regressions.tsv',sep='\t',index=False)
pd.DataFrame(dist,columns=['study','n','quality_skew_bias_corrected','fraction_ge_6_5','fraction_eq_7','min_time_minutes','n_under_4']).to_csv(out/'nicol_distribution.tsv',sep='\t',index=False)
pd.DataFrame(atten,columns=['study','scoring','alpha_q','alpha_v','alpha_y','observed_q','observed_v','observed_contrast','corrected_q','corrected_v','corrected_contrast','min_eigen_corrected']).to_csv(out/'nicol_attenuation.tsv',sep='\t',index=False)
# T&W diagnostics from printed matrices, with transformation P_c=P-mu_V Q-mu_Q V+constant.
D=read(root/'contact_taschler/descriptives.tsv'); results=[]; other=[]
for j,n,drop,L in [(1,170,25,1),(2,280,12,0)]:
 R=read(root/f'contact_taschler/correlations_study{j}.tsv').iloc[:,1:].to_numpy(float); dd=D[D.study==j]; sd=dd.sd.to_numpy(); means=dd['mean'].to_numpy(); S=R*np.outer(sd,sd)
 for centered in [False,True]:
  A=np.eye(8)
  if centered: A[3,1]=-means[2]; A[3,2]=-means[1]
  T=A@S@A.T; idx=[1,2,3]; xx=T[np.ix_(idx,idx)]; xy=T[idx,7]; b=np.linalg.solve(xx,xy); r2=xy@b/T[7,7]; base=T[[1,2],7]@np.linalg.solve(T[np.ix_([1,2],[1,2])],T[[1,2],7])/T[7,7]; se=np.sqrt(T[7,7]*(1-r2)/(n-4)*np.linalg.inv(xx)[2,2]); p=2*t.sf(abs(b[2]/se),n-4); bs=b*np.sqrt(np.diag(xx)/T[7,7]); vif=np.linalg.inv(xx)[2,2]*xx[2,2]; results.append([j,centered,b[2],bs[2],bs[1],p,r2-base,vif])
 s=sd[-1]*np.sqrt((n-1)/n); m=means[-1]-L; other.append([j,n,drop,drop/(n+drop),TTestIndPower().power(.5,n,alpha=.05,ratio=drop/n),s/m-m/s])
pd.DataFrame(results,columns=['study','centered','B_product','beta_product','beta_quality','p_product','delta_r2','vif_product']).to_csv(out/'tw_centered_product.tsv',sep='\t',index=False)
pd.DataFrame(other,columns=['study','n_complete','n_dropout','attrition_fraction','power_d_0_5','skew_lower_bound']).to_csv(out/'tw_distribution_attrition.tsv',sep='\t',index=False)

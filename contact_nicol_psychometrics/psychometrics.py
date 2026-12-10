"""Exploratory item-level audit and normal-theory CFA sensitivity. No individual records exported."""
from pathlib import Path
import sys, hashlib, json, platform
import numpy as np,pandas as pd, scipy, statsmodels, statsmodels.api as sm
from scipy.optimize import minimize
from scipy.stats import chi2, skew, kurtosis
from read_sav import load_archive
ROOT=Path(__file__).parent
ZIP=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'z9juc-osfstorage-archive.zip'
rng=np.random.default_rng(20261209)
spec={'Q':('quan',5,[],1,5),'V':('qual',6,[4],1,7),'A':('ia',11,[1,4,5,6],1,10),'P':('pt',9,[5,7,8],1,7),'E':('em',14,[5,6,7,8],1,7),'Y':('wm',11,[2,3,5,8,10,11],1,7)}
items=[]; summaries=[]; fits=[]; loads=[]; contrasts=[]; regress=[]; checks=[]; raw_audit=[]; pa=[]; mats={}; samples={}; hashes=[]
def alpha(x):return x.shape[1]/(x.shape[1]-1)*(1-x.var(0,ddof=1).sum()/x.sum(1).var(ddof=1))
def fit(xs,metric=False):
 # Marker loading fixed to 1, factor variances and uniquenesses log-parameterized.
 G=len(xs); p=xs[0].shape[1]; Ss=[np.cov(x,rowvar=False,bias=True) for x in xs]; ns=[len(x) for x in xs]; lds=[np.linalg.slogdet(s)[1] for s in Ss]; nL=1 if metric else G
 def unpack(t,g):
  l=np.r_[1.,t[(0 if metric else g)*(p-1):(1 if metric else g+1)*(p-1)]]; start=nL*(p-1)+g*(p+1); var=np.exp(t[start]); u=np.exp(t[start+1:start+p+1]); return l,var,u,start
 def obj(t):
  f=0; grad=np.zeros_like(t)
  for g,(S,n,ld) in enumerate(zip(Ss,ns,lds)):
   l,v,u,start=unpack(t,g); C=v*np.outer(l,l)+np.diag(u); inv=np.linalg.inv(C); f+=n*(np.linalg.slogdet(C)[1]+np.trace(S@inv)-ld-p); D=n*(inv-inv@S@inv); a=0 if metric else g; grad[a*(p-1):(a+1)*(p-1)]+=2*v*(D@l)[1:]; grad[start]=v*l@D@l; grad[start+1:start+p+1]=u*np.diag(D)
  return f,grad
 inits=[]
 for S in Ss:
  vals,vec=np.linalg.eigh(S); a=vec[:,-1]*np.sqrt(vals[-1]); a*=np.sign(a[0]) or 1; marker=max(abs(a[0]),.15); l=a/marker; u=np.maximum(np.diag(S)-a*a,.15); inits.append((l[1:],np.r_[np.log(marker**2),np.log(u)]))
 t=np.r_[np.mean([a for a,b in inits],axis=0) if metric else np.concatenate([a for a,b in inits]),np.concatenate([b for a,b in inits])]; bounds=[(-20,20)]*(nL*(p-1))+[(-15,8)]*(G*(p+1)); opt=minimize(obj,t,jac=True,method='L-BFGS-B',bounds=bounds,options={'maxiter':2000,'ftol':1e-13,'gtol':1e-6,'maxls':50}); f=float(opt.fun); df=G*p*(p+1)//2-len(t); base=sum(n*(np.log(np.diag(s)).sum()-ld) for n,s,ld in zip(ns,Ss,lds)); bdf=G*p*(p-1)//2; rm=np.sqrt(max(G*(f-df)/(df*sum(ns)),0)); cfi=1-max(f-df,0)/max(base-bdf,f-df,1e-12); tli=(base/bdf-f/df)/(base/bdf-1); sr=[]; params=[]
 for g,S in enumerate(Ss):
  l,v,u,_=unpack(opt.x,g); C=v*np.outer(l,l)+np.diag(u); r=(S-C)/np.sqrt(np.outer(np.diag(S),np.diag(S))); sr.append(np.sqrt(np.mean(r[np.tril_indices(p)]**2))); std=l*np.sqrt(v/np.diag(C)); omega=v*l.sum()**2/(v*l.sum()**2+u.sum()); params.append((l,std,u,v,omega))
 return dict(chi2=f,df=df,p=chi2.sf(f,df),CFI=cfi,TLI=tli,RMSEA=rm,SRMR=max(sr),converged=bool(opt.success),gradient_max=float(np.max(np.abs(opt.jac))),boundary=any(np.isclose(opt.x[i],b[0],atol=1e-5) or np.isclose(opt.x[i],b[1],atol=1e-5) for i,b in enumerate(bounds))),params
for j,(d,v,h) in enumerate(load_archive(ZIP),1):
 d.columns=d.columns.str.lower(); hashes.append(h)
 if j==2:d=d[d['filter_$']==1].copy()
 samples[j]=d
 for s,(prefix,k,reverse,lo,hi) in spec.items():
  raw=d[[prefix+str(i) for i in range(1,k+1)]].to_numpy(); revs=[i for i in reverse if not(j==3 and s=='Y' and i==11)]; x=d[[prefix+str(i)+('r' if i in revs else '') for i in range(1,k+1)]].to_numpy(); assert np.isfinite(x).all()
  raw_audit.append(dict(study=j,scale=s,raw_missing_cells=int(np.isnan(raw).sum()),raw_outside_range=int(((raw<lo)|(raw>hi)).sum()),participants_with_outside_range=int((((raw<lo)|(raw>hi)).any(axis=1)).sum()),raw_min=np.nanmin(raw),raw_max=np.nanmax(raw)))
  for i in revs:
   sums=raw[:,i-1]+x[:,i-1]; expected=12 if s=='A' else 8; checks.append(dict(study=j,scale=s,item=i,expected_sum=expected,n_different=int((np.abs(sums-expected)>1e-6).sum()),n_missing_pairs=int(np.isnan(sums).sum()),min_sum=np.nanmin(sums),max_sum=np.nanmax(sums)))
  variants={'archived':x}
  if s=='Y':
   z=x.copy()
   if j==3:z[:,-1]=8-z[:,-1]
   variants['harmonized']=z; variants['omit_WM11']=z[:,:-1]
  for name,z in variants.items():
   mats[j,s,name]=z; p=z.shape[1]; r=np.corrcoef(z.T); eig=np.linalg.eigvalsh(r)[::-1]; simulations=[]
   for _ in range(500):
    zz=np.column_stack([rng.permutation(z[:,i]) for i in range(p)]); simulations.append(np.linalg.eigvalsh(np.corrcoef(zz.T))[::-1])
   q=np.quantile(simulations,.95,axis=0); retained=int(np.sum(np.cumprod(eig>q))); f,pars=fit([z]); fits.append(dict(study=j,scale=s,scoring=name,model='single',**f)); l,st,u,var,om=pars[0]
   summaries.append(dict(study=j,scale=s,scoring=name,n=len(z),k=p,alpha=alpha(z),omega_model=om,first_eigen=eig[0],second_eigen=eig[1],parallel_retained=retained,score_min=z.mean(1).min(),score_max=z.mean(1).max(),score_skew=skew(z.mean(1)),score_excess_kurtosis=kurtosis(z.mean(1)),at_observed_scale_max=np.mean(z.mean(1)==hi),at_observed_scale_min=np.mean(z.mean(1)==lo)))
   for i in range(p):
    zz=z[:,i]; rest=z.sum(1)-zz; items.append(dict(study=j,scale=s,scoring=name,item=i+1,mean=zz.mean(),sd=zz.std(ddof=1),min=zz.min(),max=zz.max(),n_outside_published_range=int(((zz<lo)|(zz>hi)).sum()),n_fractional=int((np.abs(zz-np.round(zz))>1e-6).sum()),prop_min=np.mean(zz==lo),prop_max=np.mean(zz==hi),corrected_item_total=np.corrcoef(zz,rest)[0,1],alpha_if_deleted=alpha(np.delete(z,i,axis=1)),std_loading=st[i]));pa.append(dict(study=j,scale=s,scoring=name,rank=i+1,eigenvalue=eig[i],permuted_p95=q[i]))
# configural and metric covariance models, no scalar or mean tests; IA excluded because wording differs.
for s in ['Q','V','P','E','Y']:
 for name in (['archived','harmonized','omit_WM11'] if s=='Y' else ['archived']):
  xs=[mats[j,s,name] for j in [2,3]]; a,par=fit(xs); b,parm=fit(xs,True)
  for model,f,params in [('configural',a,par),('metric',b,parm)]:
   fits.append(dict(study='civilian groups',scale=s,scoring=name,model=model,**f))
   for j,(l,st,u,v,om) in zip([2,3],params):
    for i in range(len(l)):loads.append(dict(study=j,scale=s,scoring=name,model=model,item=i+1,loading=l[i],std_loading=st[i],residual_variance=u[i],factor_variance=v))
  diff=b['chi2']-a['chi2']; df=b['df']-a['df']; contrasts.append(dict(scale=s,scoring=name,configural_CFI=a['CFI'],configural_RMSEA=a['RMSEA'],configural_SRMR=a['SRMR'],metric_CFI=b['CFI'],metric_RMSEA=b['RMSEA'],metric_SRMR=b['SRMR'],delta_CFI=b['CFI']-a['CFI'],delta_RMSEA=b['RMSEA']-a['RMSEA'],delta_chi2=diff,delta_df=df,p=chi2.sf(max(diff,0),df)))
# score sensitivity, identical treatment of both civilian groups; no causal claims.
for name in ['archived','harmonized','omit_WM11']:
 groups=[]
 for j in [2,3]:
  z=pd.DataFrame({s:mats[j,s,name if s=='Y' else 'archived'].mean(1) for s in ['Q','V','Y']}); z=(z-z.mean())/z.std(); m=sm.OLS(z.Y,sm.add_constant(z[['Q','V']])).fit(cov_type='HC3'); inf=m.get_influence(); cooks=inf.cooks_distance[0]; idx=np.argmax(cooks); m2=sm.OLS(z.Y.drop(idx),sm.add_constant(z[['Q','V']].drop(idx))).fit(cov_type='HC3');
  for t in ['Q','V']:regress.append(dict(scoring=name,study=j,term=t,beta=m.params[t],low=m.conf_int().loc[t,0],high=m.conf_int().loc[t,1],p=m.pvalues[t],r2=m.rsquared,max_cooks=cooks.max(),beta_drop_largest_cook=m2.params[t]))
  z['female']=j==3; groups.append(z)
 z=pd.concat(groups,ignore_index=True); z['female']=z.female.astype(float); z['Q_female']=z.Q*z.female; z['V_female']=z.V*z.female; m=sm.OLS(z.Y,sm.add_constant(z[['Q','V','female','Q_female','V_female']])).fit(cov_type='HC3')
 for t in ['Q_female','V_female']:regress.append(dict(scoring=name,study='women minus men',term=t,beta=m.params[t],low=m.conf_int().loc[t,0],high=m.conf_int().loc[t,1],p=m.pvalues[t],r2=m.rsquared))
for name,data in [('items',items),('scale_summary',summaries),('fit',fits),('loadings',loads),('invariance',contrasts),('regression_sensitivity',regress),('reverse_checks',checks),('raw_range_audit',raw_audit),('parallel_analysis',pa)]:pd.DataFrame(data).to_csv(ROOT/(name+'.tsv'),sep='\t',index=False,float_format='%.9g')
(ROOT/'environment.json').write_text(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,seed=20261209,parallel_permutations=500,zip_sha256=hashlib.sha256(ZIP.read_bytes()).hexdigest(),sav_sha256=hashes),indent=2))
print(pd.DataFrame(summaries).round(3).to_string(index=False));print(pd.DataFrame(contrasts).round(3).to_string(index=False));print(pd.DataFrame(regress).round(3).to_string(index=False));print(pd.DataFrame(fits).query('converged == False or boundary == True').to_string(index=False))

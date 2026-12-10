"""Phase B1 and initial B2; frozen protocol v0.2. Aggregate outputs only."""
from pathlib import Path
import sys, json, hashlib, platform
import numpy as np,pandas as pd, scipy, statsmodels, statsmodels.api as sm
from scipy.stats import pearsonr, spearmanr, norm
from statsmodels.stats.multitest import multipletests
from read_sav import load_archive
ROOT=Path(__file__).parent
ZIP=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'z9juc-osfstorage-archive.zip'
seed=20261209; rng=np.random.default_rng(seed); B=5000
names=['Q','V','A','P','E','Y','age','years']
# Tables 1-3 lower triangles in published order, including age and years at college.
pub={1:[[.10],[-.26,-.21],[.11,.04,.02],[.14,.24,-.19,.41],[.05,.20,-.13,.04,.25],[.13,-.07,-.03,.29,.11,.05],[.25,-.09,.06,.34,.13,.08,.71]],2:[[.28],[-.12,-.27],[.10,.31,-.19],[.12,.35,-.15,.58],[.18,.35,-.19,.29,.24],[-.09,-.04,-.11,.04,.04,-.03]],3:[[.31],[-.23,-.43],[.15,.25,-.15],[.08,.20,-.15,.46],[.07,.24,-.12,.10,.14],[-.12,-.08,.17,-.01,.04,.10]]}
means={1:[2.28,5.39,6.15,4.72,4.83,5.58,20,2.46],2:[2.29,5.46,5.60,4.90,3.15,4.89,35.70],3:[2.41,5.48,4.69,5.03,5.53,5.47,34.05]}
sds={1:[.63,1.01,1.01,.79,.65,.93,1.91,1.34],2:[.70,.89,1.10,.78,.50,1.14,11.77],3:[.71,1.01,1.51,.75,.79,.78,11.82]}
alphas={1:[.73,.86,.80,.76,.74,.83],2:[.79,.86,.83,.78,.89,.88],3:[.76,.90,.90,.77,.88,.74]}
# Figures 2/3: order a_IA, a_PT, a_E, b_IA, b_PT, b_E, direct, indirect IA/PT/E
fig={(2,'Q'):[-.23,.14,.18,-.13,.29,.12,.26,.03,.04,.02],(2,'V'):[-.34,.27,.35,-.09,.25,.05,.32,.03,.07,.02],(3,'Q'):[-1.10,.29,.26,-.04,.03,.10,.08,.05,.01,.02],(3,'V'):[-1.19,.29,.38,-.00,-.01,.08,.31,.01,-.00,.03]}
ledger=[]; med=[]; joint=[]; contrasts=[]; sensitivity=[]; audits=[]; samples={}
def audit(j,stat,key,p,r):
 ledger.append(dict(study=j,stat=stat,variable=key,published=p,reproduced=r,difference=r-p,status='matches rounding' if abs(r-p)<.005000001 else 'differs beyond rounding'))
def ols(x,y):return np.linalg.lstsq(np.c_[np.ones(len(x)),x],y,rcond=None)[0]
def paths(data,k):
 x=data[:,:k]; m=data[:,k:k+3]; y=data[:,-1]; a=ols(x,m)[1:]; b=ols(np.c_[x,m],y)[1:]; direct=b[:k]; ind=a*b[k:]; total=ols(x,y)[1:]; return np.r_[a.ravel(),b[k:],direct,ind.ravel(),total]
def boot_paths(data,k):
 out=[]; fail=0
 for _ in range(B):
  b=data[rng.integers(len(data),size=len(data))]
  if np.linalg.matrix_rank(np.c_[np.ones(len(b)),b[:,:-1]])<b.shape[1]:fail+=1;continue
  out.append(paths(b,k))
 return np.array(out),fail
for j,(d,v,h) in enumerate(load_archive(ZIP),1):
 raw=len(d); d.columns=d.columns.str.lower()
 if j==2:d=d[d['filter_$']==1].copy(); assert len(d)==367 and (d.military==1).all()
 w='womm_tot' if j==2 else 'wm_tot'
 s=pd.DataFrame({'Q':d.quan_tot*6/5,'V':d.qual_tot,'A':d.ia_tot,'P':d.pt_tot,'E':d.em_tot,'Y':d[w],'age':d.age})
 if j==1:s['years']=d.yrscol
 samples[j]=s.copy(); assert s.iloc[:,:6].notna().all().all()
 audits.append(dict(study=j,records=raw,analysed=len(s),sha256=h,numeric_fields=len(d.columns),age_missing=int(s.age.isna().sum())))
 for i,c in enumerate(s):
  audit(j,'mean',c,means[j][i],s[c].mean());audit(j,'SD',c,sds[j][i],s[c].std())
 for i,row in enumerate(pub[j],1):
  for k,r in enumerate(row):
   x,y=names[i],names[k]; pair=s[[x,y]].dropna(); rr,p2=pearsonr(pair[x],pair[y]); audit(j,'r',x+'~'+y,r,rr)
   # Fisher CI and one-tailed directional magnitude p; direction must be pre-specified, so descriptive only.
   ledger[-1].update(n=len(pair),p_two=p2,p_one_observed_direction=p2/2,ci_low=np.tanh(np.arctanh(rr)-1.96/np.sqrt(len(pair)-3)),ci_high=np.tanh(np.arctanh(rr)+1.96/np.sqrt(len(pair)-3)))
   z=pair.to_numpy(); z=z[rng.integers(len(z),size=(1000,len(z)))]; z=z-z.mean(axis=1,keepdims=True); br=(z[:,:,0]*z[:,:,1]).sum(1)/np.sqrt((z[:,:,0]**2).sum(1)*(z[:,:,1]**2).sum(1)); ledger[-1].update(boot_low=np.quantile(br,.025),boot_high=np.quantile(br,.975))
 for i,(pref,k,rev,stored) in enumerate([('quan',5,[], 'Q'),('qual',6,[4],'V'),('ia',11,[1,4,5,6],'A'),('pt',9,[5,7,8],'P'),('em',14,[5,6,7,8],'E'),('wm',11,[2,3,5,8,10]+([11] if j!=3 else []),'Y')]):
  x=d[[pref+str(a)+('r' if a in rev else '') for a in range(1,k+1)]]; assert x.notna().all().all(); a=k/(k-1)*(1-x.var().sum()/x.sum(axis=1).var());audit(j,'alpha',stored,alphas[j][i],a); assert np.allclose(x.mean(axis=1),s[stored]);
 if j>=2:
  for x in ['Q','V']:
   # Reconstruct printed units: male Q=stored sum/6; female all summed scores.
   z=s[[x,'A','P','E','Y']].copy()
   if j==2 and x=='Q':z[x]*=5/6
   if j==3:z*=np.array([5 if x=='Q' else 6,11,9,14,11])
   point=paths(z.to_numpy(),1);bs,fail=boot_paths(z.to_numpy(),1)
   labs=['a_A','a_P','a_E','b_A','b_P','b_E','direct','ind_A','ind_P','ind_E','total']
   for i,label in enumerate(labs):
    p=fig[j,x][i] if i<10 else np.nan
    med.append(dict(study=j,exposure=x,path=label,published=p,estimate=point[i],low=np.quantile(bs[:,i],.025),high=np.quantile(bs[:,i],.975),bootstrap_failures=fail))
    if i<10:audit(j,'figure',x+' '+label,p,point[i])
   print('med',j,x,np.round(point,4), 'indCI',np.quantile(bs[:,7:10],[.025,.975],axis=0).round(4))
 # standardized joint regressions, raw and age-adjusted; HC3
 for adj in [False,True]:
  z=s[['Q','V','Y']+(['age'] if adj else [])].dropna(); z=(z-z.mean())/z.std(); predictors=['Q','V']+(['age'] if adj else []); model=sm.OLS(z.Y,sm.add_constant(z[predictors])).fit(cov_type='HC3')
  for x in predictors:
   joint.append(dict(study=j,age_adjusted=adj,term=x,n=len(z),beta=model.params[x],low=model.conf_int().loc[x,0],high=model.conf_int().loc[x,1],p=model.pvalues[x],r2=model.rsquared))
 # Bootstrap correlation and joint beta differences, V minus Q.
 z=s[['Q','V','Y']].to_numpy(); val=[]
 for _ in range(B):
  b=z[rng.integers(len(z),size=len(z))]; b=(b-b.mean(0))/b.std(0,ddof=1); r=np.corrcoef(b.T); bet=ols(b[:,:2],b[:,2])[1:]; val.append([r[1,2]-r[0,2],bet[1]-bet[0]])
 r=s[['Q','V','Y']].corr(); beta=np.linalg.solve(r.iloc[:2,:2],r.iloc[:2,2]);
 for i,(k,p) in enumerate([('r_V-r_Q',r.iloc[1,2]-r.iloc[0,2]),('beta_V-beta_Q',beta[1]-beta[0])]):
  contrasts.append(dict(study=j,contrast=k,estimate=p,low=np.quantile(np.array(val)[:,i],.025),high=np.quantile(np.array(val)[:,i],.975)))
 # WM11 sensitivity, explicitly exploratory; preserve original scoring in main estimates.
 if j==3:
  for label,y in [('archived',s.Y),('reverse_WM11',s.Y+(8-2*d.wm11)/11)]:
   z=s[['Q','V']].assign(Y=y); z=(z-z.mean())/z.std(); m=sm.OLS(z.Y,sm.add_constant(z[['Q','V']])).fit(cov_type='HC3');
   for x in ['Q','V']:sensitivity.append(dict(study=j,scoring=label,term=x,r=z[x].corr(z.Y),beta=m.params[x],low=m.conf_int().loc[x,0],high=m.conf_int().loc[x,1],p=m.pvalues[x]))
 # Joint mediation (standardized variables, descriptive only)
 if j>=2:
  z=s[['Q','V','A','P','E','Y']]; z=(z-z.mean())/z.std(); z=z.to_numpy(); point=paths(z,2); bs,fail=boot_paths(z,2)
  for i,k in enumerate(['a_QA','a_QP','a_QE','a_VA','a_VP','a_VE','b_A','b_P','b_E','direct_Q','direct_V','ind_QA','ind_QP','ind_QE','ind_VA','ind_VP','ind_VE','total_Q','total_V']):
   med.append(dict(study=j,exposure='joint_standardized',path=k,estimate=point[i],low=np.quantile(bs[:,i],.025),high=np.quantile(bs[:,i],.975),bootstrap_failures=fail))
 # Secondary quantity*quality and Spearman sensitivity
 z=s[['Q','V','Y']].copy(); z=(z-z.mean())/z.std(); z['interaction']=z.Q*z.V; m=sm.OLS(z.Y,sm.add_constant(z[['Q','V','interaction']])).fit(cov_type='HC3'); sensitivity.append(dict(study=j,scoring='interaction',term='QxV',beta=m.params.interaction,low=m.conf_int().loc['interaction',0],high=m.conf_int().loc['interaction',1],p=m.pvalues.interaction));
 for x in ['Q','V']: sensitivity.append(dict(study=j,scoring='Spearman',term=x,r=spearmanr(s[x],s.Y).statistic))
jdf=pd.DataFrame(joint); mask=(~jdf.age_adjusted)&jdf.term.isin(['Q','V']);jdf.loc[mask,'p_holm']=multipletests(jdf.loc[mask,'p'],method='holm')[1]
# Standardized within group slopes interaction; provisional because invariance not established.
zz=[]
for j in [2,3]:
 z=samples[j][['Q','V','Y']];z=(z-z.mean())/z.std();z['female']=j==3;zz.append(z)
z=pd.concat(zz);z['female']=z.female.astype(float); z['Q_female']=z.Q*z.female; z['V_female']=z.V*z.female; m=sm.OLS(z.Y,sm.add_constant(z[['Q','V','female','Q_female','V_female']])).fit(cov_type='HC3')
gender=pd.DataFrame({'term':m.params.index,'estimate':m.params.values,'low':m.conf_int()[0].values,'high':m.conf_int()[1].values,'p':m.pvalues.values})
for name,df in [('reproduction_ledger',pd.DataFrame(ledger)),('mediation',pd.DataFrame(med)),('joint_regressions',jdf),('contrasts',pd.DataFrame(contrasts)),('sensitivity',pd.DataFrame(sensitivity)),('sample_audit',pd.DataFrame(audits)),('gender_interactions',gender)]:df.to_csv(ROOT/(name+'.tsv'),sep='\t',index=False,float_format='%.8g')
print(jdf.round(4).to_string(index=False)); print(pd.DataFrame(contrasts).round(4));print(gender.round(4));print(pd.DataFrame(sensitivity).round(4));print(pd.DataFrame(ledger).groupby(['study','stat','status']).size())
(ROOT/'environment.json').write_text(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,seed=seed,bootstrap=B,zip_sha256=hashlib.sha256(ZIP.read_bytes()).hexdigest()),indent=2))

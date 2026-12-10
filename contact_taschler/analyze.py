"""Reanalyse rounded correlations in Taschler & West (2017), Tables 1/2.
Python 3; numpy, scipy, pandas. No participant-level observations are reconstructed.
Run: python analyze.py (outputs written beside script).
"""
from pathlib import Path
import numpy as np, pandas as pd, scipy, sys, json
from scipy.stats import chi2, t, norm, wishart
from itertools import combinations
P=Path(__file__).resolve().parent
V=['age','quantity','quality','contact','HS','BS','RMA','Y']
# Strings preserve printed precision. p.477 Table 1, p.479 Table 2.
DATA={1:(170,[25.44,2.71,1.05,3.16,2.70,2.86,2.02,1.63],[8.56,.93,1.09,3.47,.87,.75,.93,1.021],['.11','.06 .33','.06 .56 .91','-.13 -.18 -.27 -.30','-.05 .04 -.03 -.05 .57','-.10 -.18 -.33 -.37 .59 .41','.20 .03 -.09 -.13 .28 .07 .35']),2:(280,[23.59,2.66,1.07,3.25,2.31,2.67,1.66,4.35],[8.11,.89,1.17,3.66,.82,.74,.82,8.55],['.08','.04 .38','.10 .60 .92','.03 -.07 -.21 -.21','-.004 .009 -.03 -.06 .63','.02 -.01 -.17 -.18 .57 .41','-.008 .08 -.10 -.09 .03 .05 .25'])}
MODELS={
 'A1_inferred':(['contact','HS','BS','RMA','Y'],{'HS':['contact'],'BS':['contact'],'RMA':['contact','HS','BS'],'Y':['HS','BS','RMA']},False),
 'A2_free_cov':(['contact','HS','BS','RMA','Y'],{'HS':['contact'],'BS':['contact'],'RMA':['contact','HS','BS'],'Y':['HS','BS','RMA']},True),
 'A1_direct':(['contact','HS','BS','RMA','Y'],{'HS':['contact'],'BS':['contact'],'RMA':['contact','HS','BS'],'Y':['contact','HS','BS','RMA']},False),
 'A3_free_cov_direct':(['contact','HS','BS','RMA','Y'],{'HS':['contact'],'BS':['contact'],'RMA':['contact','HS','BS'],'Y':['contact','HS','BS','RMA']},True),
 'same_df_alternative':(['contact','HS','BS','RMA','Y'],{'HS':['contact'],'BS':['contact'],'RMA':['HS','BS'],'Y':['HS','BS','RMA']},True),
 'reduced':(['contact','HS','RMA','Y'],{'HS':['contact'],'RMA':['contact','HS'],'Y':['HS','RMA']},False),
 'reduced_direct':(['contact','HS','RMA','Y'],{'HS':['contact'],'RMA':['contact','HS'],'Y':['contact','HS','RMA']},False),
 'reversed':(['Y','RMA','HS','contact'],{'RMA':['Y'],'HS':['Y','RMA'],'contact':['RMA','HS']},False),
}

def mat(rows):
 R=np.eye(8); half=np.zeros_like(R)
 for i,row in enumerate(rows,1):
  for j,s in enumerate(row.split()):
   R[i,j]=R[j,i]=float(s); half[i,j]=half[j,i]=.5*10**(-len(s.split('.')[1]))
 return R,half

def cor(S):
 sd=np.sqrt(np.diagonal(S,axis1=-2,axis2=-1));return S/sd[..., :,None]/sd[...,None,:]

def subset(S,ix): return S[...,ix,:][..., :,ix]

def regress(S,y,x):
 return np.linalg.solve(subset(S,x),S[...,x,y][...,None])[...,0]

def fit(R,model,n):
 names,parents,cov=model; ix=[V.index(k) for k in names]; S=subset(R,ix); k=len(ix)
 B=np.zeros(S.shape); D=np.zeros(S.shape)
 for i,name in enumerate(names):
  p=[names.index(a) for a in parents.get(name,[])]
  if p:
   b=regress(S,i,p); B[...,i,p]=b; D[...,i,i]=S[...,i,i]-np.sum(b*S[...,p,i],axis=-1)
  else: D[...,i,i]=S[...,i,i]
 if cov:
  # Joint Gaussian regression of HS and BS on contact; shared predictors make OLS exact ML.
  h,b,c=map(names.index,['HS','BS','contact']); D[...,h,b]=D[...,b,h]=S[...,h,b]-S[...,h,c]*S[...,b,c]/S[...,c,c]
 A=np.linalg.inv(np.eye(k)-B); implied=A@D@np.swapaxes(A,-1,-2)
 f=np.linalg.slogdet(implied)[1]-np.linalg.slogdet(S)[1]+np.trace(np.linalg.solve(implied,S),axis1=-2,axis2=-1)-k
 chisq=np.maximum(0,(n-1)*f); df=k*(k+1)//2-k-sum(map(len,parents.values()))-int(cov)
 return names,B,D,implied,chisq,df

def effects(names,B):
 out={}; y=names.index('Y'); c=names.index('contact'); direct=B[...,y,c]; paths=[]
 def walk(path):
  if path[-1]==y:
   if len(path)>2: paths.append(path)
   return
  for j in range(len(names)):
   if j not in path and np.any(B[...,j,path[-1]]!=0): walk(path+[j])
 walk([c]);
 for path in paths:
  z=np.ones(B.shape[:-2]);
  for a,b in zip(path,path[1:]): z=z*B[...,b,a]
  out['>'.join(names[i] for i in path)]=z
 total=sum(out.values()); out['indirect_total']=total;out['direct']=direct;out['total']=direct+total
 return out

def interval(a): return np.quantile(a,[.025,.975])
def row_ci(base,draw):
 lo,hi=interval(draw);return [float(base),float(lo),float(hi)]
def write(name,rows,cols): pd.DataFrame(rows,columns=cols).to_csv(P/(name+'.tsv'),sep='\t',index=False,float_format='%.8g')

fits=[]; paths=[]; eff=[]; regressions=[]; bivariate=[]; contrasts=[]; roundout=[]; residual=[]; nested=[]; equivalents=[]; checks=[]; desc=[]
for study,(n,means,sds,rows) in DATA.items():
 R,h=mat(rows);sd=np.array(sds); assert np.min(np.linalg.eigvalsh(R))>0
 pd.DataFrame(R,index=V,columns=V).to_csv(P/f'correlations_study{study}.tsv',sep='\t')
 pd.DataFrame(R*sd[:,None]*sd[None,:],index=V,columns=V).to_csv(P/f'covariance_study{study}.tsv',sep='\t')
 desc.extend([[study,k,n,m,s] for k,m,s in zip(V,means,sds)])
 rng=np.random.default_rng(20261209+study)
 # Plug-in saturated Gaussian sampling distribution of sample covariance. Normality is NOT established.
 raw=wishart.rvs(df=n-1,scale=R/(n-1),size=20000,random_state=rng); sim=cor(raw)
 # Rounding sensitivity: uniform jitter within each printed cell's rounding interval, not a probability model for true correlations.
 Z=rng.uniform(-1,1,(10000,8,8)); Z=np.tril(Z,-1); Z=Z+Z.transpose(0,2,1); jitter=R+Z*h; jitter=jitter[np.linalg.eigvalsh(jitter).min(axis=1)>0]
 checks.append([study,n,np.linalg.eigvalsh(R).min(),len(jitter),len(sim)])
 F={}; J={}
 for key,model in MODELS.items():
  names,B,D,imp,x,df=fit(R,model,n); _,bs,ds,_,_,_=fit(sim,model,n); _,bj,dj,_,xj,_=fit(jitter,model,n);F[key]=(x,df,names,imp); J[key]=xj
  k=len(names); null=(n-1)*(-np.linalg.slogdet(subset(R,[V.index(v) for v in names]))[1]); nulldf=k*(k-1)//2
  cfi=1-max(x-df,0)/max(null-nulldf,x-df,1e-12); rmsea=np.sqrt(max(x-df,0)/(df*(n-1))) if df else np.nan
  srmr=np.sqrt(np.mean((imp-subset(R,[V.index(v) for v in names]))[np.tril_indices(k)]**2))
  fits.append([study,key,df,x,chi2.sf(x,df) if df else np.nan,cfi if df else np.nan,rmsea,srmr])
  roundout.append([study,key,'chi_square',float(x),float(xj.min()),float(xj.max())])
  for target,parents in model[1].items():
   i=names.index(target)
   for source in parents:
    j=names.index(source); paths.append([study,key,source,target,*row_ci(B[i,j],bs[:,i,j]),B[i,j]*sd[V.index(target)]/sd[V.index(source)]])
  if model[2]:
   i,j=map(names.index,['HS','BS']); z=D[i,j]/np.sqrt(D[i,i]*D[j,j]); zs=ds[:,i,j]/np.sqrt(ds[:,i,i]*ds[:,j,j]);residual.append([study,key,D[i,j],*row_ci(z,zs)])
  if key!='reversed':
   e=effects(names,B); es=effects(names,bs); ej=effects(names,bj)
   for name,value in e.items():
    eff.append([study,key,name,*row_ci(value,es[name]),value*sd[7]/sd[3]])
    if name in ['indirect_total','direct','total']:roundout.append([study,key,name,float(value),float(ej[name].min()),float(ej[name].max())])
 for a,b in [('A1_inferred','A2_free_cov'),('A1_inferred','A1_direct'),('A2_free_cov','A3_free_cov_direct'),('reduced','reduced_direct')]:
  x,d,*_=F[a]; y,e,*_=F[b]; delta=x-y; nested.append([study,a,b,delta,d-e,chi2.sf(delta,d-e),float((J[a]-J[b]).min()),float((J[a]-J[b]).max())])
 x,_,names,imp=F['reduced'];y,_,nr,ir=F['reversed'];p=[nr.index(v) for v in names];equivalents.append([study,x,y,np.max(np.abs(imp-subset(ir,p)))])
 for yi in [4,5,6,7]:
  for xi in [1,2,3]:
   r=R[xi,yi]; zz=np.arctanh(r); zc=norm.ppf(.975)/np.sqrt(n-3);lo,hi=np.tanh([zz-zc,zz+zc]);p=2*t.sf(abs(r*np.sqrt((n-2)/(1-r*r))),n-2); bivariate.append([study,V[xi],V[yi],r,lo,hi,p])
  for preds in [[1,2],[1,2,0],[3,0],[1,2,3],[1,2,3,0]]:
   base=regress(R,yi,preds); draw=regress(sim,yi,preds); jit=regress(jitter,yi,preds)
   for j,xi in enumerate(preds):regressions.append([study,V[yi],'+'.join(V[i] for i in preds),V[xi],*row_ci(base[j],draw[:,j]),jit[:,j].min(),jit[:,j].max()])
   if preds[:2]==[1,2]:contrasts.append([study,V[yi],'+'.join(V[i] for i in preds),'quality_minus_quantity_beta',*row_ci(base[1]-base[0],draw[:,1]-draw[:,0])])
  contrasts.append([study,V[yi],'bivariate','quality_minus_quantity_r',*row_ci(R[2,yi]-R[1,yi],sim[:,2,yi]-sim[:,1,yi])])
 for xi in [1,2,3]:contrasts.append([study,'HS_minus_BS',V[xi],'dependent_r_difference',*row_ci(R[xi,4]-R[xi,5],sim[:,xi,4]-sim[:,xi,5])])
write('descriptives',desc,['study','variable','assumed_n','mean','sd'])
write('matrix_checks',checks,['study','n','min_eigenvalue','valid_rounding_draws','wishart_draws'])
write('model_fit',fits,['study','model','df','chi_square','p','CFI','RMSEA','SRMR'])
write('nested_comparisons',nested,['study','restricted','expanded','delta_chi_square','delta_df','p','rounding_min','rounding_max'])
write('paths',paths,['study','model','from','to','beta','lo','hi','b_observed_units'])
write('indirect_effects',eff,['study','model','effect','beta','lo','hi','b_observed_units'])
write('residual_covariance',residual,['study','model','standardised_residual_cov','partial_r','lo','hi'])
write('equivalence',equivalents,['study','forward_chi_square','reverse_chi_square','max_absolute_implied_correlation_difference'])
write('bivariate',bivariate,['study','predictor','outcome','r','lo','hi','p'])
write('joint_regressions',regressions,['study','outcome','predictors','predictor','beta','lo','hi','rounding_min','rounding_max'])
write('contrasts',contrasts,['study','outcome','predictors','contrast','estimate','lo','hi'])
write('rounding_sensitivity',roundout,['study','model','statistic','estimate','simulated_min','simulated_max'])
(P/'environment.json').write_text(json.dumps({'python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__,'pandas':pd.__version__,'seeds':'20261209 + study','wishart_draws':20000,'rounding_draws':10000},indent=2))
# Deterministic independent checks of algebraic reconstruction.
assert max(r[-1] for r in equivalents)<1e-12
assert all(r[3]>0 for r in nested)
print(pd.read_csv(P/'model_fit.tsv',sep='\t').to_string(index=False))
print(pd.read_csv(P/'nested_comparisons.tsv',sep='\t').to_string(index=False))
print(pd.read_csv(P/'indirect_effects.tsv',sep='\t').query("effect == 'indirect_total' or effect == 'direct' or effect == 'total'").to_string(index=False))
# Exploratory product-term analysis: covariance moments suffice for OLS with product index included.
# Conditional homoskedastic OLS t intervals (not robust, not Wishart-based).
def ols_summary(R,y,x,n):
 b=regress(R,y,x); inv=np.linalg.inv(subset(R,x)); r2=np.sum(b*R[...,x,y],axis=-1)
 df=n-len(x)-1; se=np.sqrt((1-r2)[...,None]*np.diagonal(inv,axis1=-2,axis2=-1)/df)
 p=2*t.sf(np.abs(b/se),df); c=t.ppf(.975,df)
 return b,se,b-c*se,b+c*se,p,r2,inv
product=[]; product_jitter=[]; model_contrasts=[]; eqcheck=[]; original_arithmetic=[]
for study,(n,means,sds,rows) in DATA.items():
 R,h=mat(rows);sd=np.array(sds);rng=np.random.default_rng(20261209+study)
 raw=wishart.rvs(df=n-1,scale=R/(n-1),size=20000,random_state=rng);sim=cor(raw)
 Z=np.tril(rng.uniform(-1,1,(10000,8,8)),-1);Z=Z+Z.transpose(0,2,1);jitter=R+Z*h;jitter=jitter[np.linalg.eigvalsh(jitter).min(axis=1)>0]
 for yi in [4,5,6,7]:
  for adj in [False,True]:
   x=[1,2,3]+([0] if adj else []); base=[i for i in x if i!=3];i=x.index(3)
   b,se,lo,hi,p,r2,inv=ols_summary(R,yi,x,n); _,_,_,_,_,r2base,_=ols_summary(R,yi,base,n)
   bj,_,_,_,pj,rj,ij=ols_summary(jitter,yi,x,n)
   ratio=sd[yi]/sd[3]
   product.append([study,V[yi],adj,b[i],lo[i],hi[i],p[i],b[i]*ratio,lo[i]*ratio,hi[i]*ratio,r2,r2-r2base,inv[i,i],bj[:,i].min(),bj[:,i].max(),pj[:,i].min(),pj[:,i].max()])
 # same bootstrap draws for contrasts between models; do not infer original latent parameters
 na,a,_,_,_,_=fit(R,MODELS['A2_free_cov'],n); nb,b,_,_,_,_=fit(R,MODELS['reduced'],n)
 _,aa,_,_,_,_=fit(sim,MODELS['A2_free_cov'],n); _,bb,_,_,_,_=fit(sim,MODELS['reduced'],n)
 for source,target in [('HS','RMA'),('HS','Y'),('RMA','Y'),('contact','RMA')]:
  i,j=na.index(target),na.index(source);u,v=nb.index(target),nb.index(source)
  model_contrasts.append([study,source+'>'+target,a[i,j],b[u,v],*row_ci(a[i,j]-b[u,v],aa[:,i,j]-bb[:,u,v])])
 # conditional independence decomposition of chi-square is independent of fitted covariance formula
 for name,i,j,cond,model1,model2 in [('HS_BS_given_contact',4,5,[3],'A1_inferred','A2_free_cov'),('contact_Y_given_HS_BS_RMA',3,7,[4,5,6],'A2_free_cov','A3_free_cov_direct'),('contact_Y_given_HS_RMA',3,7,[4,6],'reduced','reduced_direct')]:
  s=subset(R,[i,j]); q=R[np.ix_([i,j],cond)];r=cor(s-q@np.linalg.solve(subset(R,cond),q.T))[0,1];analytic=-(n-1)*np.log1p(-r*r)
  f1=fit(R,MODELS[model1],n)[4];f2=fit(R,MODELS[model2],n)[4];assert abs(analytic-(f1-f2))<1e-10
  eqcheck.append([study,name,r,analytic,f1-f2])
 # arithmetic for reported latent point estimates only, not inferential statistics
 for label,a,d,e,f,g,reported in ([('text',-.09,-.04,.62,.12,.22,-.03),('figure1',-.09,-.04,.62,.12,.62,-.03)] if study==1 else [('figure2_and_text',-.05,-.01,.62,-4.29,8.82,-.18)]):
  vals=np.array([a,d,e,f,g]); vals_set=vals+np.array(list(__import__('itertools').product([-.005,.005],repeat=5))); A,D,E,F,G=vals_set.T;all_eff=A*F+D*G+A*E*G
  original_arithmetic.append([study,label,a*f,d*g,a*e*g,a*f+d*g+a*e*g,all_eff.min(),all_eff.max(),reported])
pdprod=pd.DataFrame(product,columns=['study','outcome','age_adjusted','beta_product','lo_ols','hi_ols','p_ols','b_product','b_lo_ols','b_hi_ols','r2','delta_r2','VIF_product','rounding_beta_min','rounding_beta_max','rounding_p_min','rounding_p_max'])
for adj in [False,True]:
 ix=pdprod.index[pdprod.age_adjusted==adj];order=ix[np.argsort(pdprod.loc[ix,'p_ols'])];pdprod.loc[order,'holm_p_within_eight']=np.minimum(1,np.maximum.accumulate(pdprod.loc[order,'p_ols'].to_numpy()*np.arange(8,0,-1)))
pdprod.to_csv(P/'product_term_exploratory.tsv',sep='\t',index=False,float_format='%.8g')
write('retention_contrasts',model_contrasts,['study','path','full_beta','reduced_beta','difference_full_minus_reduced','lo','hi'])
write('conditional_independence_checks',eqcheck,['study','restriction','partial_r','chi_square_analytic','chi_square_model_difference'])
write('published_path_arithmetic',original_arithmetic,['study','source','via_HS','via_RMA','via_HS_RMA','total_from_printed','rounding_min','rounding_max','reported_indirect'])
print(pdprod.round(4).to_string(index=False))

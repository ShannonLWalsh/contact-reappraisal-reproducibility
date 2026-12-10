"""Exploratory reviewer checks; aggregate output only; uses prior decoder, not independent SPSS validation."""
from pathlib import Path
import sys
import numpy as np,pandas as pd
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'contact_nicol'))
from read_sav import load_archive
rng=np.random.default_rng(20261210)
B=20000
rows=[]; draws={}; sens=[]
for j,(d,_,_) in enumerate(load_archive(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'z9juc-osfstorage-archive.zip'),1):
 d.columns=d.columns.str.lower()
 if j==2:d=d[d['filter_$']==1]
 x=d[['quan_tot','qual_tot','womm_tot' if j==2 else 'wm_tot']].to_numpy();assert np.isfinite(x).all()
 def estimates(z):
  z=z-z.mean(axis=-2,keepdims=True)
  s=np.sqrt((z*z).sum(axis=-2)); r=(np.swapaxes(z,-1,-2)@z)/(s[...,None]*s[...,None,:])
  q,v,c=r[...,0,2],r[...,1,2],r[...,0,1]
  bq=(q-c*v)/(1-c*c);bv=(v-c*q)/(1-c*c)
  return np.stack([q,v,c,bq,bv,bv-bq,v-q,(v-q)/(1-c)],axis=-1)
 point=estimates(x);bs=np.concatenate([estimates(x[rng.integers(len(x),size=(min(500,B-k),len(x)))]) for k in range(0,B,500)])
 draws[j]=bs
 assert np.allclose(bs[:,5],bs[:,7])
 for i,label in enumerate(['r_QY','r_VY','r_QV','beta_Q','beta_V','beta_V_minus_Q','r_VY_minus_QY','identity']):
  lo,hi=np.quantile(bs[:,i],[.025,.975]);rows.append([j,len(x),label,point[i],lo,hi])
 q,v,c=point[:3]
 # Hypothetical equal shared additive factor variance m in V and Y, orthogonal to Q and all residual constructs.
 def adjusted(m):
  a=q/np.sqrt(1-m); b=(v-m)/(1-m); k=c/np.sqrt(1-m)
  R=np.array([[1,k,a],[k,1,b],[a,b,1]])
  if np.linalg.eigvalsh(R).min()<=0:return None
  bet=np.linalg.solve(R[:2,:2],R[:2,2]); return bet
 for m in [0,.05,.1,.15,.2,.25,.3]:
  bet=adjusted(m)
  if bet is not None:sens.append([j,m,*bet,bet[1]-bet[0]])
 m=brentq(lambda m: (v-m)/(1-m)-q/np.sqrt(1-m),0,.5)
 bet=adjusted(m);sens.append([j,m,*bet,bet[1]-bet[0]])
for i,label in [(3,'beta_Q'),(4,'beta_V'),(5,'contrast')]:
 delta=draws[3][:,i]-draws[2][:,i]
 p=np.array([r[3] for r in rows if r[0]==3 and r[2]==['r_QY','r_VY','r_QV','beta_Q','beta_V','beta_V_minus_Q'][i]])[0]-np.array([r[3] for r in rows if r[0]==2 and r[2]==['r_QY','r_VY','r_QV','beta_Q','beta_V','beta_V_minus_Q'][i]])[0]
 rows.append(['3_minus_2',741,label,p,*np.quantile(delta,[.025,.975])])
for name, data, cols in [('bootstrap_standardised',rows,['sample','n','statistic','estimate','lo','hi']),('hypothetical_shared_factor',sens,['sample','shared_variance_fraction','beta_Q','beta_V','contrast'])]:
 df=pd.DataFrame(data,columns=cols);df.to_csv(ROOT/(name+'.tsv'),sep='\t',index=False,float_format='%.8g');print(df.round(4).to_string(index=False))

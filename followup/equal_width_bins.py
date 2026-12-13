"""Aggregate archived contact quality into equal-width 0.5-point bins; no participant data written."""
from pathlib import Path
import argparse,sys
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'contact_nicol'))
from read_sav import load_archive
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--output-dir',type=Path,default=ROOT/'followup/generated');a=p.parse_args();a.output_dir.mkdir(parents=True,exist_ok=True)
ref=pd.read_csv(ROOT/'expected/contact_nicol/sample_audit.tsv',sep='\t');rows=[]
for j,(d,_,h) in enumerate(load_archive(a.archive),1):
 assert h==ref.loc[ref.study==j,'sha256'].iloc[0]
 d.columns=d.columns.str.lower();d=d[d['filter_$']==1] if j==2 else d
 x=d.qual_tot.to_numpy();edges=np.arange(1,7.01,.5);counts=np.histogram(x,edges)[0]
 assert counts.sum()==len(x) and counts[-1]==(x>=6.5).sum()
 for lo,hi,c in zip(edges[:-1],edges[1:],counts):rows.append([j,len(x),lo,hi,c,c/len(x)])
pd.DataFrame(rows,columns=['study','n','lower','upper','count','fraction']).to_csv(a.output_dir/'quality_bins_equal_width.tsv',sep='\t',index=False,float_format='%.10g')

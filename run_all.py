"""Run archived aggregate-only analysis scripts in a portable layout. No participant-level output."""
from pathlib import Path
import hashlib, subprocess, sys, shutil, tempfile, zipfile, os
import pandas as pd, numpy as np
ROOT=Path(__file__).resolve().parent
ARCHIVE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'z9juc-osfstorage-archive.zip'
if not ARCHIVE.exists(): raise SystemExit('Download the original OSF archive and pass its path as the first argument.')
# Compare member content rather than zip bytes: repackaging the same archive may change ZIP hash.
expected=pd.read_csv(ROOT/'expected/contact_nicol/sample_audit.tsv',sep='\t')
with zipfile.ZipFile(ARCHIVE) as z:
    members=sorted(x for x in z.namelist() if x.endswith('.sav'))
    hashes=[hashlib.sha256(z.read(x)).hexdigest() for x in members]
assert hashes==expected.sha256.tolist(), 'Unexpected source file contents; stop rather than silently analyse a changed archive.'
cmds=[('contact_taschler','analyze.py',[]),('contact_nicol','analyze.py',[str(ARCHIVE)]),('contact_nicol_psychometrics','psychometrics.py',[str(ARCHIVE)]),('contact_revision','revision_checks.py',[str(ROOT),str(ARCHIVE)]),('contact_phase9','diagnostics.py',[str(ARCHIVE)])]
rows=[]
for folder,script,args in cmds:
    print('Running',folder,flush=True)
    log=ROOT/(folder+'.log')
    with log.open('w') as f: subprocess.run([sys.executable,str(ROOT/folder/script),*args],check=True,cwd=ROOT/folder,stdout=f,stderr=subprocess.STDOUT,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
    for exp in sorted((ROOT/'expected'/folder).glob('*.tsv')):
        got=ROOT/folder/exp.name
        status='missing'; detail=''
        if got.exists():
            a=pd.read_csv(exp,sep='\t'); b=pd.read_csv(got,sep='\t')
            if a.shape!=b.shape or list(a)!=list(b):status='schema_mismatch';detail=f'{a.shape} vs {b.shape}'
            else:
                diff=[]
                for c in a:
                    if pd.api.types.is_numeric_dtype(a[c]) and pd.api.types.is_numeric_dtype(b[c]):
                        # tolerances cover normal numerical optimisation/platform differences; not a statistical validation
                        if not np.allclose(a[c],b[c],rtol=1e-4,atol=2e-6,equal_nan=True):diff.append(c)
                    elif not a[c].fillna('').astype(str).equals(b[c].fillna('').astype(str)):diff.append(c)
                status='match' if not diff else 'difference';detail=','.join(diff)
        rows.append((folder,exp.name,status,detail))
pd.DataFrame(rows,columns=['module','file','status','detail']).to_csv(ROOT/'comparison.tsv',sep='\t',index=False)
print(pd.DataFrame(rows,columns=['module','file','status','detail']).status.value_counts().to_string())
if any(x[2]!='match' for x in rows):sys.exit(2)

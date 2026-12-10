"""Optional independent library comparison; reports aggregate counts only. Requires pyreadstat."""
from pathlib import Path
import sys, zipfile, tempfile
import numpy as np,pandas as pd
try: import pyreadstat
except ImportError: raise SystemExit('pyreadstat is required for this independent-reader gate. Install it in a clean environment; no verification claimed until it passes.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'contact_nicol')); from read_sav import load_archive
archive=Path(sys.argv[1]) if len(sys.argv)>1 else root/'z9juc-osfstorage-archive.zip'
rows=[]
with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as td:
    for j,(member,(custom,_,_)) in enumerate(zip(sorted(x for x in z.namelist() if x.endswith('.sav')),load_archive(archive)),1):
        p=Path(td)/f'study{j}.sav'; p.write_bytes(z.read(member)); standard,meta=pyreadstat.read_sav(str(p),apply_value_formats=False,user_missing=False,disable_datetime_conversion=True)
        custom.columns=custom.columns.str.lower(); standard.columns=standard.columns.str.lower()
        for col in custom.columns:
            ok=col in standard and len(standard)==len(custom) and np.allclose(custom[col].to_numpy(float),standard[col].to_numpy(float),rtol=0,atol=1e-10,equal_nan=True)
            rows.append((j,col,len(custom),len(standard),bool(ok)))
        if j==2: rows.append((j,'filter_count',int((custom['filter_$']==1).sum()),int((standard['filter_$']==1).sum()),int((custom['filter_$']==1).sum())==int((standard['filter_$']==1).sum())==367))
report=pd.DataFrame(rows,columns=['study','field','custom_n','standard_n','matches']); report.to_csv(root/'standard_reader_check.tsv',sep='\t',index=False)
print(report.matches.value_counts()); assert report.matches.all(), 'Reader mismatch; investigate before release.'

"""Narrow reader for the three supplied little-endian FL2 bytecode SPSS files.
Format: GNU PSPP developer guide, System File Format (Data Record).
Never exports string or participant data. Raises on unsupported encoding/layout.
"""
import struct, zipfile, hashlib, numpy as np, pandas as pd

def read_sav(b):
    assert b[:4]==b'$FL2'
    layout,width,comp,weight,n,bias=struct.unpack_from('<5id',b,64)
    assert (layout,comp,weight,bias)==(2,1,0,100.)
    p=176; variables=[]; exts={}; labels={}; last=[]
    def ints(k):
        nonlocal p
        a=struct.unpack_from('<'+'i'*k,b,p); p+=4*k; return a
    while True:
        t,=ints(1)
        if t==2:
            typ,haslab,nmiss,pr,wr=ints(5); name=b[p:p+8].decode('ascii').strip(); p+=8
            label=''
            if haslab:
                l,=ints(1); label=b[p:p+l].decode('utf8','replace'); p+=(l+3)//4*4
            missing=[]
            if nmiss:
                missing=list(struct.unpack_from('<'+'d'*abs(nmiss),b,p)); p+=8*abs(nmiss)
            variables.append(dict(name=name,typ=typ,label=label,nmiss=nmiss,missing=missing))
        elif t==3:
            count,=ints(1); last=[]
            for i in range(count):
                val=b[p:p+8]; p+=8; l=b[p]; p+=1; lab=b[p:p+l].decode('utf8','replace'); p+=((l+1+7)//8)*8-1; last.append((val,lab))
        elif t==4:
            count,=ints(1); idx=ints(count)
            for i in idx: labels[i-1]=last
        elif t==6:
            count,=ints(1); p+=count*80
        elif t==7:
            sub,size,count=ints(3); exts[sub]=b[p:p+size*count]; p+=size*count
        elif t==999:
            ints(1); break
        else: raise ValueError((t,p))
    assert len(variables)==width
    names=dict(s.split('=',1) for s in exts.get(13,b'').decode('utf8','replace').split('\t') if '=' in s)
    for i,v in enumerate(variables):
        v['longname']=names.get(v['name'],v['name']); v['values']={struct.unpack('<d',k)[0]:lab for k,lab in labels.get(i,[]) } if v['typ']==0 else {}
    cells=[]; end=False
    while p<len(b) and not end:
        codes=b[p:p+8]; p+=8
        for c in codes:
            if c==0: continue
            if c==252: end=True; break
            if c==253: cells.append(b[p:p+8]); p+=8
            elif c==254: cells.append(b' '*8)
            elif c==255: cells.append(None)
            else: cells.append(struct.pack('<d',c-bias))
    assert len(cells)==width*n,(len(cells),width,n)
    data={}
    for i,v in enumerate(variables):
        if v['typ']!=0: continue
        vals=np.array([struct.unpack('<d',x)[0] if x is not None else np.nan for x in cells[i::width]])
        # SPSS system-missing double and any documented user-missing codes.
        vals[vals<=-1.7976931348623155e308]=np.nan
        m=v['missing']; nm=v['nmiss']
        if nm>0: vals[np.isin(vals,m)]=np.nan
        if nm<0:
            vals[(vals>=m[0])&(vals<=m[1])]=np.nan
            if nm==-3: vals[vals==m[2]]=np.nan
        data[v['longname']]=vals
    return pd.DataFrame(data),variables,hashlib.sha256(b).hexdigest()

def load_archive(path):
    with zipfile.ZipFile(path) as z:
        return [read_sav(z.read(x)) for x in sorted(z.namelist()) if x.endswith('.sav')]

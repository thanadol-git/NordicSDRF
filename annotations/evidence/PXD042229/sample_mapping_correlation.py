"""Correlate per-sample mean log10 abundances of a deposited PD protein table with labelled supplement columns."""
import csv,re,sys,math,statistics as st
import openpyxl
pd_path,xlsx,sheet,mode=sys.argv[1:5]
rows=list(csv.reader(open(pd_path,encoding='utf-8',errors='replace'),delimiter='\t'))
h=rows[0]; acc=h.index('Accession')
pat=r'\[F\d+\] AD_HumBr_20210416_(\d)_R(\d)' if mode=='pm' else r'\[F\d+\] 20210903_AD_MBr_(APP|CTRL)_(\d+)-(\d)_R(\d)'
groups={}
for i,c in enumerate(h):
    m=re.match(pat,c)
    if m:
        key=m.group(1) if mode=='pm' else f'{m.group(1)}_{m.group(2)}-{m.group(3)}'
        groups.setdefault(key,[]).append(i)
print('PD sample groups:',{k:len(v) for k,v in sorted(groups.items())})
wb=openpyxl.load_workbook(xlsx,read_only=True); ws=wb[sheet]
it=ws.iter_rows(values_only=True); sh=list(next(it))
lab=[c for c in sh if isinstance(c,str) and re.match(r'^(AD|Control|APP|CTRL)_\d+(_\d)?$',c)]
li=[sh.index(c) for c in lab]; ai=sh.index('T: Accession')
sup={}
for r in it:
    try: sup[r[ai]]=[float(r[i]) for i in li]
    except (TypeError,ValueError): pass
X={};Y={}
for r in rows[1:]:
    a=r[acc]
    if a not in sup: continue
    try:
        v={k:[float(r[i]) for i in idx] for k,idx in groups.items()}
    except ValueError: continue
    if any(x<=0 for vv in v.values() for x in vv): continue
    m={k:st.mean(math.log10(x) for x in vv) for k,vv in v.items()}
    mu=st.mean(m.values()); X[a]={k:x-mu for k,x in m.items()}
    s=sup[a]; mu2=st.mean(s); Y[a]=[x-mu2 for x in s]
acs=sorted(X); print('shared proteins with complete values:',len(acs))
def pear(a,b):
    ma,mb=st.mean(a),st.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
for k in sorted(groups):
    x=[X[a][k] for a in acs]
    res=sorted(((pear(x,[Y[a][j] for a in acs]),lab[j]) for j in range(len(lab))),reverse=True)
    print(k,'best',res[0][1],round(res[0][0],3),'| runner-up',res[1][1],round(res[1][0],3))

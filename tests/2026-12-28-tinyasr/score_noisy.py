import json,re,glob,os,jiwer
from opencc import OpenCC
cc=OpenCC('t2s')
def norm(s):
    s=cc.convert(s).lower()
    return re.sub(r'[^\u4e00-\u9fffa-z0-9]','',s)
cases={c['file']:c for c in json.load(open('cases.json'))}
res={}
for f in sorted(glob.glob('outn/*.tsv')):
    name=os.path.basename(f)[:-4]; E=N=0; dur=el=0; n=0; bad=[]
    for line in open(f,encoding='utf8'):
        p=line.rstrip('\n').split('\t')
        if len(p)<3: continue
        fn,d,t=p[0],float(p[1]),float(p[2]); hyp=p[3] if len(p)>3 else ''
        r=norm(cases[fn]['ref']); h=norm(hyp)
        o=jiwer.process_characters(r,h) if h else None
        e=(o.substitutions+o.deletions+o.insertions) if o else len(r)
        E+=e;N+=len(r);dur+=d;el+=t;n+=1;bad.append((e/len(r),fn,cases[fn]['ref'],hyp))
    if n==0: continue
    res[name]={'n':n,'CER_pct':round(100*E/N,2),'edits':E,'ref_chars':N,'audio_sec':round(dur,1),'decode_sec':round(el,1),'x_realtime':round(dur/el,1)}
    bad.sort(reverse=True); res[name]['worst3']=[(round(b[0],2),b[2],b[3]) for b in bad[:3]]
json.dump(res,open('outn/summary.json','w'),ensure_ascii=False,indent=1)
for k,v in res.items(): print(k,{x:v[x] for x in v if x!='worst3'})

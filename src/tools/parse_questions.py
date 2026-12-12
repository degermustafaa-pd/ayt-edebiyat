import re, json, subprocess, sys
F='/mnt/project-files/CS_AYT_EA_2018_2026.pdf'
p0,p1,q0,q1=map(int,sys.argv[1:5])
key=dict(l.split() for l in open('/tmp/ext/key_tde.txt'))
txt=''
for p in range(p0,p1+1):
    for x in (0,276):
        t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-x',str(x),'-y','40','-W','277','-H','700',F,'-'],capture_output=True,text=True).stdout
        txt+='\n'+t
lines=[]
skip=re.compile(r'^(EA|AYT|TÜRK DİLİ VE EDEBİYATI|.*YKS Çıkmış Sorular.*|Ortaöğretim Genel Müdürlüğü|\d{1,3}|\f)$')
for l in txt.split('\n'):
    s=l.replace('\t',' ').strip()
    s=s.replace('\f','')
    if not s or skip.match(s): continue
    lines.append(s)
# find question starts
out=[];cur=None;expect=q0
for s in lines:
    m=re.match(r'^(\d{1,3})\.\s*(.*)$',s)
    if m and int(m.group(1))==expect:
        if cur: out.append(cur)
        cur={'n':expect,'lines':[m.group(2)] if m.group(2) else []}; expect+=1
        if expect>q1+1: break
        continue
    if cur: cur['lines'].append(s)
if cur: out.append(cur)
res=[]
for q in out:
    if q['n']>q1: break
    body='\n'.join(q['lines'])
    year=re.findall(r'(20\d\d)-AYT',body); body=re.sub(r'\s*20\d\d-AYT\s*','\n',body)
    # drop trailing section headers (next topic title) 
    body=re.sub(r'\n[^\n]*Dönemi Türk Edebiyatı[^\n]*$','',body.strip())
    parts=re.split(r'(?:^|(?<=\s))([A-E])\)\s*',body)
    stem=parts[0].strip(); opts={}
    for i in range(1,len(parts)-1,2):
        if parts[i] in opts: opts[parts[i]]+='\n'+parts[i+1].strip()
        else: opts[parts[i]]=parts[i+1].strip()
    flag = sorted(opts)!=list('ABCDE')
    res.append({'n':q['n'],'year':year[0] if year else '','stem':stem,'opts':[opts.get(k,'') for k in 'ABCDE'],'ans':key.get(str(q['n'])),'flag':flag})
json.dump(res,sys.stdout,ensure_ascii=False,indent=1)

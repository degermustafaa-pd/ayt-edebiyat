import json,os
B='/mnt/project-files/ayt-app/src'
topics=json.load(open(f'{B}/topics.json'))
for t in topics:
    t.pop('qs',None)
    cp=f"{B}/{t['id']}.json"; qp=f"{B}/questions/{t['id']}.json"
    if os.path.exists(cp):
        c=json.load(open(cp)); t.update({k:v for k,v in c.items() if k not in ('id','cards')})
        t['questions']=json.load(open(qp)) if os.path.exists(qp) else []
tpl=open(f'{B}/template.html').read()
out=tpl.replace('/*TOPICS*/[]',json.dumps(topics,ensure_ascii=False))
open(os.environ.get('OUT','/mnt/project-files/ayt-app/ayt-edebiyat.html'),'w').write(out)
print(len(out))

import json,sys,re
d=json.load(open(sys.argv[1]))
def join(t):
    out=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if out and (re.match(r'^[a-zçğıöşüâîû\-]',l) or re.search(r'[\-]$',out[-1]) and not out[-1].endswith('----')):
            out[-1]+=' '+l
        else: out.append(l)
    return '\n'.join(out)
for q in d:
    q['stem']=join(q['stem']).replace('---tarz','---- tarz')
    q['opts']=[join(o) for o in q['opts']]
    q.pop('flag',None)
    if q['n']==110:
        q['stemHtml']='<table class="qt"><tr><th></th><th>Yazar</th><th>Yüzyıl</th><th>Eser</th></tr><tr><td></td><td>I</td><td>14. yüzyıl</td><td>İskendernâme</td></tr><tr><td></td><td>Nâbî</td><td>II</td><td>Hayrâbâd</td></tr><tr><td></td><td>Şeyh Gâlip</td><td>18. yüzyıl</td><td>III</td></tr></table><p>Bu tabloda numaralanmış yerlere aşağıdakilerden hangisi getirilmelidir? (I – II – III)</p>'
        q['stem']=''
        q['opts']=['Âşık Paşa – 15. yüzyıl – Ferhad u Şîrîn','Zâtî – 16. yüzyıl – Hadîkatü’s-Süedâ','Ahmedî – 17. yüzyıl – Hüsn ü Aşk','Ahmed Paşa – 18. yüzyıl – Hüsn ü Aşk','Hayretî – 17. yüzyıl – Çengnâme']
json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)

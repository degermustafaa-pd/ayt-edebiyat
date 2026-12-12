import json,re
d=json.load(open('/tmp/work/all_q.json'))
F={140:{'opts':['Namık Kemal - İntibah','Recaizade Mahmut Ekrem - Araba Sevdası','Ahmet Mithat Efendi - Felâtun Bey ile Râkım Efendi','Sami Paşazade Sezai - Sergüzeşt','Nabizade Nazım - Zehra']},
141:{'opts':['Recaizade Mahmut Ekrem','Ahmet Mithat Efendi','Namık Kemal','Ahmet Vefik Paşa','Direktör Ali Bey']},
161:{'opts':['Tevfik Fikret','Mehmet Emin Yurdakul','Ziya Gökalp','Mehmet Akif Ersoy','Ahmet Haşim']},
215:{'opts':['Klasisizm','Natüralizm','Parnasizm','Empresyonizm','Romantizm']}}
for q in d:
    if q['n'] in F: q.update(F[q['n']])
    if q['n']==161:
        q['stem']=re.sub(r'\nOR\nULAR\nS Tİ-S Ö Z E L\nMIŞ\nÇIK','',q['stem']).replace('\nS\nSÖZ İ','')
json.dump(d,open('/tmp/work/all_q_fixed.json','w'),ensure_ascii=False)

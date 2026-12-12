import sys, os, re, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
B = os.path.join(H, '..')
topics = json.load(open(os.path.join(B, 'topics.json')))
title = {t['id']: t['title'] for t in topics}

def split_top(s):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(': depth += 1
        if ch == ')': depth = max(0, depth - 1)
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

pairs = {}
SKIP = {'Divan', 'Türkçe Divan', 'Farsça Divan', 'Şiirler', 'Tüm Şiirleri', 'Mektuplar'}
def walk(nodes, tid):
    for n in nodes:
        if n.get('author') and '<p class="wk">Eserleri</p>' in n.get('html', ''):
            name = re.sub(r'\s*\((roman|tiyatro|nesir)\)$', '', n['title'])
            wk = n['html'].split('<p class="wk">Eserleri</p>')[1]
            for li in re.findall(r'<li>(.*?)</li>', wk):
                txt = re.sub(r'<[^>]+>', '', li)
                txt = re.sub(r'^[A-ZÇĞİÖŞÜa-zçğıöşüâîûÂÎÛ /\-]{2,30}:\s*', '', txt)
                txt = re.sub(r':\s*[a-zçğıöşü].*$', '', txt)
                for w in split_top(txt):
                    w = re.sub(r'\([^)]*\)', '', w).strip(' .;')
                    if not w or len(w) > 50 or w[0].islower() or w in SKIP or w.lower().startswith(('ünlü', 'günlük')): continue
                    pairs.setdefault(w, set()).add(name)
        walk(n.get('children', []), tid)

for t in topics:
    p = os.path.join(B, t['id'] + '.json')
    if t['id'] != 'ezber' and os.path.exists(p):
        walk(json.load(open(p)).get('tree', []), t['id'])

def key(s):
    tr = str.maketrans('ÇĞİÖŞÜÂÎÛçğıöşüâîû', 'CGIOSUAIUcgiosuaiu')
    return s.translate(tr).lower().lstrip("'\"“")
groups = {}
for w in sorted(pairs, key=key):
    k = key(w)[:1].upper()
    if not k.isalpha(): k = '#'
    groups.setdefault(k, []).append(w)
order = 'ABCDEFGHIJKLMNOPRSTUVYZ#'
letters = {'C': 'C - Ç', 'G': 'G - Ğ', 'I': 'I - İ', 'O': 'O - Ö', 'S': 'S - Ş', 'U': 'U - Ü'}
dizin = []
for k in sorted(groups, key=lambda x: order.find(x) if x in order else 99):
    rows = ''.join(f'<tr><td>{w}</td><td>{", ".join(sorted(pairs[w]))}</td></tr>' for w in groups[k])
    dizin.append(N(f'{letters.get(k, k)} ({len(groups[k])} eser)', f'<table class="qt"><tr><th>Eser</th><th>Yazar</th></tr>{rows}</table>'))
print('eser', len(pairs))

def T(title, rows, h=('', '')):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return N(title, f'<table class="qt"><tr><th>{h[0]}</th><th>{h[1]}</th></tr>{r}</table>')

ilkler = [
 T('Tanzimat ilkleri', [
  ('İlk özel gazete', '<b>Tercüman-ı Ahval</b> (1860, Şinasi - Agâh Efendi)'), ('İlk resmî gazete', 'Takvim-i Vekayi (1831)'), ('İlk yarı resmî gazete', 'Ceride-i Havadis (1840, William Churchill)'),
  ('İlk makale', 'Tercüman-ı Ahval Mukaddimesi (Şinasi)'), ('İlk yerli tiyatro', '<b>Şair Evlenmesi</b> (Şinasi)'), ('İlk sahnelenen tiyatro', '<b>Vatan yahut Silistre</b> (Namık Kemal)'),
  ('İlk çeviri roman', '<b>Telemak</b> (Yusuf Kâmil Paşa)'), ('İlk yerli roman', '<b>Taaşşuk-ı Talat ve Fitnat</b> (Şemsettin Sami)'), ('İlk edebî roman', '<b>İntibah</b> (Namık Kemal)'),
  ('İlk tarihî roman', '<b>Cezmi</b> (Namık Kemal)'), ('İlk realist roman', '<b>Araba Sevdası</b> (Recaizade Mahmut Ekrem)'), ('İlk natüralist roman', '<b>Zehra</b> (Nabizade Nazım)'),
  ('İlk köy romanı (uzun hikâye)', '<b>Karabibik</b> (Nabizade Nazım)'), ('İlk polisiye roman', '<b>Esrar-ı Cinayat</b> (Ahmet Mithat)'), ('İlk yerli hikâyeler', '<b>Letaif-i Rivayat</b> (Ahmet Mithat)'),
  ('Batılı anlamda ilk hikâye kitabı', '<b>Küçük Şeyler</b> (Sami Paşazade Sezai)'), ('İlk kadın romancı', '<b>Fatma Aliye</b> (Muhadarat)'), ('İlk şiir çevirisi', '<b>Tercüme-i Manzume</b> (Şinasi)'),
  ('İlk metafizik şiir', '<b>Makber</b> (Abdülhak Hamit)'), ('İlk pastoral şiir', '<b>Sahra</b> (Abdülhak Hamit)'), ('İlk köy şiiri', '<b>Köylü Kızların Şarkısı</b> (Muallim Naci)'),
  ('İlk romantik dram', '<b>Afife Anjelik</b> (Recaizade Mahmut Ekrem)'), ('Aruzla ilk manzum tiyatro', '<b>Eşber</b> (Abdülhak Hamit)'), ('Heceyle ilk tiyatro', '<b>Nesteren</b> (Abdülhak Hamit)'),
  ('İlk atasözleri derlemesi', '<b>Durub-ı Emsal-i Osmaniye</b> (Şinasi)'), ('İlk eleştiri', '<b>Tahrib-i Harabat</b> (Namık Kemal)'), ('İlk edebiyat kuramı', '<b>Talim-i Edebiyat</b> (Recaizade Mahmut Ekrem)'),
  ('Köleliği işleyen eserler', '<b>Esaret</b> (Ahmet Mithat, ilk), <b>Sergüzeşt</b> (Sezai)'), ('İlk Türkçe sözlük (Türkçe-Türkçe)', '<b>Kamus-ı Türki</b> (Şemsettin Sami)'),
 ], ('İlk', 'Eser / Sanatçı')),
 T('Servetifünun, Fecriati, Millî Edebiyat ilkleri', [
  ('Batılı anlamda ilk roman', '<b>Mai ve Siyah</b> (Halit Ziya)'), ('İlk psikolojik roman', '<b>Eylül</b> (Mehmet Rauf)'), ('İlk mensur şiir örnekleri', 'Halit Ziya (Mezardan Sesler), Mehmet Rauf (Siyah İnciler)'),
  ('Beyanname yayımlayan ilk topluluk', '<b>Fecriati</b> (1909)'), ('Heceyle ilk millî şiir', '<b>Cenge Giderken</b> (Mehmet Emin Yurdakul)'), ('İlk Kurtuluş Savaşı romanı', '<b>Ateşten Gömlek</b> (Halide Edip)'),
  ('Darülbedayi\'de sahnelenen ilk oyun', '<b>Çürük Temel</b> (Hüseyin Suat, uyarlama)'), ('Darülbedayi\'de ilk yerli oyun', '<b>Baykuş</b> (Halit Fahri Ozansoy)'), ('İlk başarılı manzum piyes', '<b>Binnaz</b> (Yusuf Ziya Ortaç)'),
  ('Anadolu\'yu gerçekçi işleyen ilk hikâyeler', '<b>Memleket Hikâyeleri</b> (Refik Halit)'), ('Memleket edebiyatının bildirisi', '<b>Sanat</b> şiiri (Faruk Nafiz)'), ('Aruzdan heceye geçiş şiiri', '<b>Aruza Veda</b> (Halit Fahri)'),
 ], ('İlk', 'Eser / Sanatçı')),
 T('Cumhuriyet ilkleri', [
  ('Bildiriyle çıkan ilk topluluk', '<b>Yedi Meşaleciler</b> (1928)'), ('Türkiye\'de basılan ilk serbest şiir kitabı', '<b>835 Satır</b> (Nâzım Hikmet)'), ('Toplumcu gerçekçi romanın ilk önemli yapıtı', '<b>Çıkrıklar Durunca</b> (Sadri Ertem)'),
  ('İlk epik tiyatro', '<b>Keşanlı Ali Destanı</b> (Haldun Taner)'), ('Absürt tiyatronun en bilinen örneği', '<b>Canlı Maymun Lokantası</b> (Güngör Dilmen)'), ('İlk çocuk oyunu', '<b>Çocuklara Tiyatro Dersi</b> (M. Kemal Küçük, 1935)'),
  ('Köy edebiyatını başlatan eser', '<b>Bizim Köy</b> (Mahmut Makal)'), ('Durum hikâyesinin öncüleri', 'Memduh Şevket Esendal, Sait Faik'), ('Küçürek hikâyenin öncüsü', 'Ferit Edgü'),
  ('Modern Türk romanının öncüsü', 'Oğuz Atay (Tutunamayanlar)'), ('Nobel ödüllü ilk Türk yazar', 'Orhan Pamuk (2006)'), ('Radyo oyunlarının öncüsü', 'Behçet Necatigil'),
 ], ('İlk', 'Eser / Sanatçı')),
 T('Eski edebiyat ilkleri', [
  ('İlk Türkçe yazılı eser (bilinen)', '<b>Göktürk (Orhun) Yazıtları</b>'), ('İlk İslami eser', '<b>Kutadgu Bilig</b> (Yusuf Has Hacip)'), ('İlk sözlük ve dil bilgisi', '<b>Divanü Lügati\'t-Türk</b> (Kaşgarlı Mahmut)'),
  ('İlk tasavvufi eser', '<b>Divan-ı Hikmet</b> (Ahmet Yesevi)'), ('İlk ahlak kitabı', '<b>Atabetü\'l-Hakayık</b> (Edip Ahmet)'), ('İlk mevlit', '<b>Vesiletü\'n-Necat</b> (Süleyman Çelebi)'),
  ('İlk tezkire (Anadolu)', '<b>Heşt Bihişt</b> (Sehi Bey)'), ('İlk tezkire (Doğu)', '<b>Mecalisü\'n-Nefais</b> (Ali Şir Nevai)'), ('İlk seyahatname', '<b>Mir\'atü\'l-Memalik</b> (Seydi Ali Reis)'),
  ('İlk siyasetname', '<b>Kutadgu Bilig</b>'), ('İlk hamse', '<b>Ali Şir Nevai</b> (Çağatay); Anadolu\'da Hamdullah Hamdi'), ('Türkçenin savunması', '<b>Muhakemetü\'l-Lugateyn</b> (Ali Şir Nevai)'),
 ], ('İlk', 'Eser / Sanatçı')),
]

dergiler = [
 T('Dergi ve topluluklar', [
  ('Tercüman-ı Ahval, Tasvir-i Efkâr', 'Şinasi (Tanzimat)'), ('Hürriyet, İbret', 'Namık Kemal'), ('Servet-i Fünun', 'Ahmet İhsan; Tevfik Fikret yazı işleri (1896-1901)'),
  ('Genç Kalemler', 'Ömer Seyfettin, Ali Canip, Ziya Gökalp (1911, Selanik) - Millî Edebiyat'), ('Türk Yurdu, Halka Doğru, Yeni Mecmua', 'Türkçülük - Ziya Gökalp çevresi'), ('Dergâh', 'Yahya Kemal ve Bergsoncular (1921)'),
  ('Meşale', 'Yedi Meşaleciler (1928)'), ('Resimli Ay, Aydınlık', 'Toplumcu şairler (Nâzım Hikmet)'), ('Kadro', 'Yakup Kadri, Vedat Nedim Tör'),
  ('Varlık', 'Yaşar Nabi (1933); Garip şairleri burada yazdı'), ('Yaprak', 'Orhan Veli (1949)'), ('Hisar', 'Hisarcılar (1950) - Mehmet Çınarlı, Munis Faik'),
  ('Mavi', 'Maviciler (1952) - Attilâ İlhan'), ('Pazar Postası', 'İkinci Yeni şairleri (adı Muzaffer Erdost)'), ('Papirüs', 'Cemal Süreya'),
  ('Büyük Doğu', 'Necip Fazıl'), ('Diriliş', 'Sezai Karakoç'), ('Edebiyat', 'Nuri Pakdil'),
  ('Akbaba', 'Yusuf Ziya Ortaç (mizah)'), ('Ant', '1960 sonrası toplumcu şairler: “Devrimci Şairler Savaş Açıyor”'), ('Yeni Dergi, Soyut', 'Modernist 1960 kuşağı'),
 ], ('Dergi', 'Kimin / hangi topluluğun')),
]

unvan = [
 T('Unvan ve lakaplar', [
  ('Vatan şairi', 'Namık Kemal'), ('Şair-i Azam', 'Abdülhak Hamit'), ('Yazı makinesi, hâce-i evvel', 'Ahmet Mithat'), ('Ustad-ı Ekrem', 'Recaizade Mahmut Ekrem'),
  ('Millî şair', 'Mehmet Emin Yurdakul'), ('İstiklal Marşı şairi', 'Mehmet Akif'), ('Bayrak şairi', 'Arif Nihat Asya'), ('Gurbet şairi', 'Kemalettin Kamu'),
  ('Kaldırımlar şairi', 'Necip Fazıl'), ('Evler şairi', 'Behçet Necatigil'), ('Sezgi şairi', 'Asaf Halet Çelebi'), ('Eşyanın şairi', 'Sedat Umran'),
  ('Bozkırın Tezenesi', 'Neşet Ertaş'), ('Kirpi', 'Refik Halit (mizahi yazılar)'), ('Server Bedi', 'Peyami Safa (Cingöz Recai)'), ('Ümmül muharrirat', 'Halide Nusret Zorlutuna'),
  ('Sultanü\'ş-şuara', 'Baki'), ('Hikemi tarzın öncüsü', 'Nabi'), ('Mahallileşme akımı', 'Nedim'),
  ('Sebk-i Hindi\'nin büyük şairi', 'Şeyh Galip, Naili, Fehim-i Kadim, Neşati'), ('Türkî-i Basit', 'Aydınlı Visali, Edirneli Nazmi, Tatavlalı Mahremi'),
 ], ('Unvan', 'Sanatçı')),
]

ez = [
 N('Eser - yazar dizini (tüm konulardan)', '<p>Uygulamadaki bütün yazarların eser listelerinden otomatik çıkarıldı. Aramak için en üstteki arama kutusunu da kullanabilirsin.</p>', dizin),
 N('İlkler', children=ilkler),
 N('Dergiler ve topluluklar', children=dergiler),
 N('Unvanlar ve lakaplar', children=unvan),
]
save('ezber', 'Yapıt-yazar eşleştirmesi, ilkler, dergiler ve lakaplar: sınavın en çok ezber isteyen kısmı tek yerde.', ez)

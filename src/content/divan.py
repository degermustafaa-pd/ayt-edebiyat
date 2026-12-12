# Divan edebiyatı içerik ağacı -> ../divan.json
import json, os
H = os.path.dirname(os.path.abspath(__file__))
old = json.load(open(os.path.join(H, '..', 'divan.json')))
CARDS = old['cards']
SEC = {s['title']: s for s in old.get('sections', [])} if 'sections' in old else {}

def N(title, html=None, children=None, tag=None):
    d = {'title': title}
    if html: d['html'] = html
    if children: d['children'] = children
    if tag: d['tag'] = tag
    return d

def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

def A(name, life, about, works=None, extra=False):
    h = f'<p class="life">{life}</p>' if life else ''
    h += ul(about)
    if works:
        h += '<p class="wk">Eserleri</p>' + ul(works)
    d = N(name, h, tag='ek' if extra else None); d['author'] = True; return d

genel = N('Genel özellikler', ul([
 'Türklerin İslamiyet\'i kabulüyle başlayan, Arap-Fars geleneğine dayanan, Anadolu\'da yaklaşık 600 yıl süren edebiyat.',
 'Şiirler <b>divan</b> adı verilen defterlerde toplandığı için bu adı alır. Adı ilk kez <b>Ömer Seyfettin ve Ali Canip</b> kullandı.',
 'Diğer adları: klasik Türk edebiyatı, saray / yüksek zümre / havas / Enderun edebiyatı, eski edebiyat, Osmanlı edebiyatı.',
 'Şiir ön plandadır, nesir ikinci plandadır (eskiden “şiir ve inşa” denirdi).',
 'Nazım birimi çoğunlukla <b>beyit</b>, ölçü <b>aruz</b>.',
 'Tam ve zengin kafiye, redif; <b>göz için kafiye</b> anlayışı.',
 'Şair mahlasını son beyitte söyler.',
 '<b>Konu değil, konunun işlenişi</b> önemlidir; <b>parça güzelliği</b> esastır.',
 'Şiirlere başlık konmaz; redif, kafiye, tür ya da nazım biçimine göre adlandırılır.',
 'Genelde <b>sanat için sanat</b>; aşk, doğa, din, tasavvuf, ölüm, şarap işlenir. Nabi ve Bağdatlı Ruhi toplumsal konulara da girer.',
 'Dil: Arapça-Farsça sözcük ve tamlamalarla yüklü <b>Osmanlı Türkçesi</b>.',
 'Duygular <b>mazmun</b>larla anlatılır; sevgili tipi ortaktır.',
 'Üstatlar örnek alınır: <b>nazirecilik</b> geleneği.',
]) + '<p><b>Kaynakları:</b> Kur\'an, hadisler, kısas-ı enbiya, evliya menkıbeleri, tasavvuf, Firdevsi\'nin <i>Şehnâme</i>\'si, İslam tarihi, Hint-İran efsaneleri, çağın bilimleri, gelenekler, deyim ve atasözleri.</p><p><b>Bir divanın iç düzeni:</b> dibace (ön söz) → kasideler → tarihler → mesneviler → musammatlar → gazeller → mukattaat (kıta, rubai, tuyuğ).</p>')

kavram = N('Kavramlar ve mazmunlar', ul([
 '<b>Âşık:</b> seven; derdinden hoşnuttur, vuslatı (kavuşmayı) bilmez.',
 '<b>Maşuk:</b> sevilen; vefasız, eziyet eden, merhametsiz. Sanem, peri, canan, saki gibi adları vardır.',
 '<b>Rakip:</b> âşıkla yarışan, sevgiliye ortak olan kişi.',
 '<b>Nazire:</b> bir şiire aynı ölçü, uyak ve redifle yazılan benzer şiir. Alay amaçlısına <b>tehzil</b> denir.',
 '<b>Mısra-ı azade:</b> bir şiire bağlı olmayan tek dize.',
 '<b>Mısra-ı berceste (şah mısra):</b> vecize gibi dillere düşmüş dize. “Hâlini bilmez perişanın perişan olmayan” (Ahmet Paşa), “O mâhîler ki derya içredir deryayı bilmezler” (Hayali).',
 '<b>Mazmun:</b> belli bir kavramı çağrıştıran kalıplaşmış söz; modern şiirdeki imgenin karşılığı.',
]) + '<p><b>Sık görülen mazmunlar:</b></p>' + ul([
 'servi, elif, tûbâ → boy', 'yay, keman, hilal → kaş', 'ok, mızrak, nâvek → kirpik', 'kılıç, hançer → gamze, yan bakış',
 'gonca, nokta, mim → ağız', 'lâl, şeker, yakut → dudak', 'inci, dür → diş', 'gül → yüz', 'sümbül, yılan, halka → saç',
 'nergis → göz', 'mum (şem) → sevgili, pervane → âşık', 'gül → sevgili, bülbül → âşık']))

bicimler = N('Nazım biçimleri', children=[
 N('Beyitle yazılanlar', children=[
  N('Gazel', ul([
   '5-15 beyit; kafiye <b>aa ba ca da</b>. En yaygın nazım biçimi.',
   'Aşk, şarap, güzellik başta olmak üzere felsefi, dinî konular da işlenir. Kaynağı Arap şiiri.',
   'Beyitler arasında genelde konu bütünlüğü yoktur.',
   'İlk beyit <b>matla</b>, ikinci <b>hüsn-i matla</b>, son beyit <b>makta</b>, sondan bir önceki <b>hüsn-i makta</b>; en güzel beyit <b>beytü\'l-gazel / şah beyit</b>. Mahlas makta ya da hüsn-i maktada.',
   'Bütün beyitlerde aynı konu → <b>yek-ahenk</b>; bütün beyitler aynı güzellikte → <b>yek-avaz</b>; iç uyaklı → <b>musammat gazel</b>.',
   'Konusuna göre: âşıkane, rindane, şuhane, hakîmane (hikemî).',
   'Gazel şairleri: Fuzuli, Baki, Nedim, Necati, Şeyhülislam Yahya, Naili, Şeyh Galip.'])),
  N('Kaside', ul([
   '33-99 beyit; kafiye gazel gibi: aa ba ca.',
   'Birini övmek ya da yermek için yazılır.',
   'Redifine göre (Su Kasidesi, Kerem Kasidesi) ya da konusuna göre (tevhit, münacat, naat, methiye) adlandırılır.',
   'En güzel beyit <b>beytü\'l-kasîd</b>, mahlas beyti <b>taç beyit</b>.',
   'Kaside şairleri: Ahmet Paşa, Baki, Fuzuli, <b>Nef\'i</b> (en büyüğü), Nedim.']) +
   '<p><b>Bölümleri:</b></p><ol><li><b>Nesib / teşbib:</b> giriş; doğa ya da olay tasviri. Kaside adını buradan alır: bahariye, şitaiye, ıydiye, ramazaniye...</li><li><b>Girizgâh:</b> asıl konuya geçilen tek beyit</li><li><b>Methiye:</b> asıl bölüm, övgü</li><li><b>Tegazzül:</b> kaside içindeki gazel (her kasidede yok)</li><li><b>Fahriye:</b> şairin kendini övdüğü bölüm</li><li><b>Dua:</b> övülen kişiye dua</li></ol>'),
  N('Mesnevi', ul([
   'Kafiye <b>aa bb cc</b>; her beyit kendi içinde kafiyeli, yazması kolay.',
   'Beyit sayısı sınırsız; divan edebiyatının <b>en uzun</b> biçimi. İran edebiyatından alındı.',
   'Aşk, savaş, din, tasavvuf, öğüt konularını işler; roman ve hikâyenin işlevini görür.',
   '<b>Hamse:</b> beş mesneviden oluşan eser grubu. İlk hamse <b>Ali Şir Nevai</b>, Anadolu\'da ilk <b>Hamdullah Hamdi</b>. Diğer hamse sahipleri: Taşlıcalı Yahya, Nevizade Atai, Lamii Çelebi.']) +
   '<p><b>Bölümleri:</b> dibace → tevhit → münacat → naat → miraciye → medh-i çihâr-yâr (dört halife) → methiye → sebeb-i telif → âğâz-ı dâstan (asıl hikâye) → hatime.</p><p><b>Konularına göre örnekler:</b></p>' + ul([
   'Aşk: Leyla vü Mecnun, Hüsrev ü Şirin, Yusuf u Züleyha', 'Din-tasavvuf: Mesnevi (Mevlana), Vesiletü\'n-Necat (Süleyman Çelebi), Hüsn ü Aşk',
   'Öğretici: Kutadgu Bilig (ilk mesnevi), Hayriyye (Nabi)', 'Tören: Surname (Vehbi)', 'Destan: Şehnâme (Firdevsi)', 'Eleştiri: Harnâme (Şeyhi)'])),
  N('Kıt\'a', ul(['Genelde 2 beyit (12 beyte kadar çıkabilir); kafiye <b>xa xa</b>.', 'Matla beyti yoktur, genelde mahlas kullanılmaz.', 'Beyitler arasında anlam bütünlüğü vardır.', 'Hikmet, nükte, eleştiri gibi konularda yazılır.'])),
  N('Müstezat', ul(['Gazelin özel biçimidir; konu bakımından gazelden farkı yoktur.', 'Uzun dizelere kısa bir dize eklenir; kısa dizelere <b>ziyade</b> denir.', 'Sözcük anlamı “artmış, çoğalmış”.'])),
 ]),
 N('Dörtlükle yazılanlar', children=[
  N('Rubai', ul(['Tek dörtlük, kafiye <b>aaxa</b>; kendine özgü 24 aruz kalıbıyla yazılır.', 'İran edebiyatından alındı. Felsefi, tasavvufi konular; az sözle çok şey söylemek.', 'Genelde mahlassızdır, divanların sonunda “rubaiyat” başlığıyla yer alır.', 'Usta: <b>Ömer Hayyam</b>; Mevlana, Azmizade Haleti, Nabi, Nedim; Cumhuriyet\'te Yahya Kemal ve Arif Nihat Asya.'])),
  N('Tuyuğ', ul(['<b>Türklerin divan şiirine kazandırdığı</b> biçim; tek dörtlük, aaxa.', 'Maniye benzer, <b>cinaslı kafiye</b> kullanılır. Aruzun özel bir kalıbıyla yazılır.', '16. yüzyıldan sonra neredeyse hiç yazılmadı.', 'Usta: <b>Kadı Burhaneddin</b>; Nesimi, Ali Şir Nevai.'])),
  N('Şarkı', ul(['<b>Türklerin bulduğu</b> biçim; bestelenmek için yazılır, 3-5 bent.', 'Tekrarlanan dizeye <b>nakarat</b>, her bendin 3. dizesine <b>miyan</b> denir.', 'Kafiye: aAaA, bbbA, cccA... Koşmaya benzer.', 'Usta: <b>Nedim</b>; Enderunlu Vasıf, Yahya Kemal.'])),
  N('Murabba', ul(['Dörder dizelik <b>3-7 bent</b>; kafiye aaaa, bbba, ccca.', 'Her konuda yazılır; bazen 4. dizeler nakarat olur.', 'Murabba bir nazım <b>biçimidir</b>, tür değildir (2026 sorusu).', 'Şairleri: Nedim, Fuzuli, Namık Kemal.'])),
 ]),
 N('Bentle yazılanlar', children=[
  N('Terkibibent', ul(['5-10 bent, her bent 5-10 beyit.', 'Bentlerin sonundaki <b>vasıta beyitleri her bentte değişir</b>.', 'Dinî, felsefi, sosyal eleştiri ve mersiye konuları.', 'Ünlü örnekler: <b>Baki\'nin Kanuni Mersiyesi</b>, <b>Bağdatlı Ruhi\'nin Terkib-i Bendi</b>, Ziya Paşa\'nın Terkib-i Bendi, Taşlıcalı Yahya\'nın Şehzade Mustafa Mersiyesi.'])),
  N('Terciibent', ul(['Biçimce terkibibente benzer; farkı <b>vasıta beytinin aynen tekrarlanmasıdır</b>.', 'Allah\'ın kudreti, evrenin sonsuzluğu gibi dinî-tasavvufi konular.', 'En güzel örnek: <b>Ziya Paşa\'nın Terci-i Bendi</b>.'])),
  N('Diğer musammatlar', ul(['3 dizelik bent: müselles', '4: terbi, tastir', '5: muhammes, tahmis, tardiyye', '6: müseddes', '7: müsebba', '8: müsemmen', '9: mütessa', '10: muaşşer'])),
 ]),
])

turler = N('Nazım türleri', ul([
 '<b>Tevhit:</b> Allah\'ın birliğini anlatır.',
 '<b>Münacat:</b> Allah\'a yalvarış, yakarış.',
 '<b>Naat:</b> Hz. Muhammed\'i över (Fuzuli\'nin Su Kasidesi).',
 '<b>Methiye:</b> devlet büyüklerini över.',
 '<b>Hicviye:</b> bir kişiyi ya da kurumu yerer (Nef\'i).',
 '<b>Mersiye:</b> ölüm üzerine ağıt (Baki\'nin Kanuni Mersiyesi).',
 'Diğerleri: bahariye, ıydiye, şitaiye, ramazaniye.',
]) + '<p>Tevhit, münacat ve naat divanların başında yer alır, genellikle kaside biçimiyle yazılır. Mersiyeler genelde terkibibenttir.</p><p><b>İpucu:</b> Allah\'ın sıfatları anlatılıyorsa tevhit, “beni bağışla, yardım et” diye yalvarılıyorsa münacat.</p><p><b>Divana özgü diğer eserler:</b></p>' + ul([
 '<b>Şehrengiz:</b> bir şehrin güzellerini anlatır; ilk örnek Mesihi (Edirne).', '<b>Surname:</b> düğün, sünnet şenlikleri (Vehbi, Nabi).',
 '<b>Sakiname:</b> içki meclisi.', '<b>Hilye:</b> Peygamber\'in dış görünüşü (Hakani Mehmet Bey).', '<b>Mevlit:</b> Peygamber\'in doğumu (Süleyman Çelebi).', '<b>Siyer:</b> Peygamber\'in hayatı.']))

akimlar = N('Akımlar ve tarzlar', children=[
 N('Türkî-i Basit', ul(['15-16. yy. Arapça-Farsçadan kaçınıp sade Türkçe kullanma.', 'Mazmunlar yerine halk şiirinin deyim ve benzetmeleri; aruz ve divan biçimleri korunur.', 'Öncü <b>Aydınlı Visali</b>; en güçlü temsilciler <b>Edirneli Nazmi, Tatavlalı Mahremi</b>.', 'Büyük şairlerden ilgi görmedi, güçlü eser veremedi.'])),
 N('Sebk-i Hindi', ul(['17-18. yy. Hint üslubu; Hindistan\'a giden İranlı şairlerin açtığı çığır.', 'Kısa ve özlü ama <b>kapalı, girift</b> anlam; geniş hayal, <b>yeni mazmunlar</b>, mantığı zorlayan abartı.', 'Temsilciler: <b>Neşati, Naili, Fehim, Şeyh Galip</b>. Nef\'i ve Nedim kısmen etkilendi.'])),
 N('Hikemî tarz', ul(['17. yy. Nabi ekolü de denir. Düşünce, öğüt ve hikmet ön planda; okuru aydınlatmak amaç.', 'Kurucusu ve en güçlüsü <b>Nabi</b>; sonra <b>Koca Ragıp Paşa</b>.', 'Tanzimat\'ta Ziya Paşa ve Namık Kemal\'i etkiledi.'])),
 N('Mahallîleşme', ul(['16. yy sonrası, 18. yy\'da zirve. Divan şiirinin soyut dünyasına tepki.', 'Yerli hayat, halk deyimleri, İstanbul\'un semtleri, eğlenceleri; sade Türkçe.', 'Habercisi <b>Baki</b>, zirvesi <b>Nedim</b>, sonra <b>Enderunlu Vasıf</b>.', 'Âşık tarzı ile divan şiirinin birleşimi gibidir.'])),
 N('Üçünü ayırt etme (2026 sorusu)', ul(['Anlamı, düşünceyi önceleyen → <b>hikemî</b>', 'Anlam ön planda ama kapalı, yeni mazmunlu → <b>sebk-i hindi</b>', 'Konuşma diline yaslanan, açık → <b>mahallîleşme</b>'])),
])

sairler = N('Şairler', children=[
 N('13. yüzyıl', children=[
  A('Hoca Dehhani', '13. yy · Horasan\'dan Anadolu\'ya geldi', ['<b>Bilinen ilk divan şairi.</b>', 'İran etkisiyle din dışı, lirik şiirler yazdı; ana teması aşk.'], ['Divan', 'Selçuk Şehnamesi (Farsça, III. Alaattin Keykubat için)']),
  A('Mevlana Celaleddin Rumi', '1207-1273 · Belh\'te doğdu, Konya\'da yaşadı', ['Tasavvuf edebiyatının en etkili isimlerinden; Mevlevilik onun anlayışına dayanır.', 'Şems-i Tebrizi\'nin etkisiyle tasavvufa yöneldi.', 'Allah aşkını ve engin hoşgörüyü işledi. Eserlerini birkaç Türkçe beyit dışında <b>Farsça</b> yazdı.'], ['<b>Mesnevi</b> (26.000 beyit, Farsça)', 'Divan-ı Kebir (Farsça)']),
  A('Sultan Veled', '1224-1312', ['Mevlana\'nın oğlu, <b>Mevlevi tarikatının kurucusu</b>.', 'Farsça yazdı ama tasavvufu yaymak için sade Türkçe şiirler de söyledi.'], ['Divan (gazellerin çoğu Mevlana\'ya nazire)', '<b>Velednâme</b> (İbtidânâme)', 'Rebâbnâme', 'İntihânâme']),
 ]),
 N('14. yüzyıl', children=[
  A('Şeyyad Hamza', '13-14. yy', ['Dinî-tasavvufi ve lirik şiirler; Yunus tarzının habercisi.', 'Hem aruz hem hece kullandı.'], ['<b>Yusuf u Züleyha</b> (divan edebiyatının ilk Yusuf u Züleyha mesnevisi)']),
  A('Gülşehri', '1250-1335', ['Farsça ve Arapça bildiği hâlde <b>Türkçe</b> yazdı; Türkçenin üstünlüğünü savundu.', 'Ahi Evran\'dan sonra Ahilik postuna oturdu.'], ['<b>Mantıku\'t-Tayr</b>: Feridüddin Attar\'dan serbest çeviri mesnevi; otuz kuşun Hüdhüd rehberliğinde Simurg\'u (Allah\'ı) arayışı. Kelile ve Dimne ile Mesnevi\'den eklemeler yaptı.', 'Feleknâme (Farsça mesnevi)']),
  A('Kadı Burhaneddin', '1344-1398 · Sivas hükümdarı', ['Kadı, vezir, sonra Sivas\'ta sultan oldu.', 'Azerbaycan Türkçesiyle yazdı; aruz ve hece kullandı.', '<b>Tuyuğun en önemli şairi.</b>'], ['Türkçe Divan']),
  A('Ahmedi', '1334?-1413', ['Bilim insanı olarak yetişti (tıp, astronomi...).', 'Devrinin en çok eser veren şairi; <b>divan şiirinin ilk başarılı şairi</b>.'], ['Divan', '<b>İskendernâme</b> (din, tıp, siyaset, astronomi içeren mesnevi)', '<b>Cemşid ü Hurşid</b>']),
  A('Seyyid Nesimi', '?-1404?', ['Azerbaycan sahası; dili sade.', '<b>Hurufi</b>; bu inancı yüzünden Halep\'te derisi yüzülerek öldürüldü.', 'Tuyuğlarıyla da ünlü; Bektaşi şairlerini etkiledi.'], ['Türkçe Divan', 'Farsça Divan']),
  A('Âşık Paşa', '1272-1333', ['Yunus Emre etkisi; hem hece hem aruz.', 'Edebî dilin Türkçe olması için bilinçli çaba gösterdi.'], ['<b>Garipnâme</b>: Türklere tasavvufu öğretmek için yazılmış mesnevi']),
 ]),
 N('15. yüzyıl', children=[
  A('Ali Şir Nevai', '1441-1501 · Çağatay sahası', ['<b>Çağatay edebiyatının en büyük şairi</b>; Hüseyin Baykara\'nın veziri.', 'Bilinçli dil milliyetçisi; 30\'a yakın eser.', '<b>Türk edebiyatında ilk hamse sahibi.</b>'], ['<b>Muhakemetü\'l-Lugateyn</b>: Türkçeyi Farsçayla karşılaştırıp üstün tutar', '<b>Mecalisü\'n-Nefais</b>: ilk şairler tezkiresi', 'Dört divan (3 Türkçe, 1 Farsça)', 'Hamse']),
  A('Şeyhi', '?-1431? · asıl adı Sinan, hekim', ['İran\'da tasavvuf ve tıp okudu; Hacı Bayram Veli\'ye bağlanıp Şeyhi mahlasını aldı.', 'Anadolu\'da divan edebiyatının kurucularından.', 'Çelebi Sultan Mehmet\'i tedavi edince Tokuzlu köyü tımar verildi; yolda soyulunca <b>Harnâme</b>\'yi yazdı.'], ['<b>Hüsrev ü Şirin</b> (mesnevi)', '<b>Harnâme</b> (126 beyitlik hiciv mesnevisi; olmayacak umutlara kapılıp elindekini yitirenleri yerer)', 'Divan']),
  A('Ahmet Paşa', '?-1497', ['Fatih\'in hocası, veziri, sohbet arkadaşı.', 'Fatih\'in öfkesinden <b>“Kerem” redifli kasidesiyle</b> kurtuldu.', 'Nazireleriyle ünlü; şiirleri Herat\'ta bile okundu. Ebced ile tarih düşürmede usta.'], ['Divan (tek eseri)']),
  A('Necati', '?-1509', ['Kastamonu\'da nakkaşken şiirleriyle tanınıp saraya alındı.', 'Sade halk Türkçesi, <b>deyim ve atasözleri</b>; “döne döne” redifli gazeli ünlü.', '“Hüsrev-i Rum” (Anadolu şairlerinin sultanı) denir; Fuzuli ve Baki\'yi etkiledi.'], ['Divan (tek eseri)']),
  A('Süleyman Çelebi', '1351-1422', ['Bursa Ulu Camii imamı.', 'İranlı bir vaizin Hz. Muhammed ile Hz. İsa arasında fark olmadığını söylemesine karşılık eserini yazdı.'], ['<b>Vesiletü\'n-Necat</b> (Mevlit); mevlit geleneğini başlattı']),
  A('Ahmed-i Dai', '15. yy', ['Çelebi Mehmet ve II. Murat döneminde yaşadı.'], ['<b>Çengnâme</b> (tasavvufi mesnevi)'], extra=True),
  A('Hamdullah Hamdi', '15. yy · Akşemseddin\'in oğlu', ['<b>Anadolu sahasının ilk hamse sahibi.</b>', 'Molla Cami\'den etkilenip millî ve mahallî ögelerle yeniden kurguladı.'], ['<b>Yusuf u Züleyha</b> (en tanınmış eseri)'], extra=True),
  A('Mesihi', '15-16. yy', ['Lirik, zarif şiirleriyle tanınır.'], ['İlk <b>şehrengiz</b> (Edirne)', 'Bahariye kasidesi'], extra=True),
 ]),
 N('16. yüzyıl', children=[
  A('Fuzuli', '1495-1556 · Kerbela/Bağdat', ['Azerbaycan Türkçesiyle yazdı; Arapça ve Farsça da biliyordu.', '<b>Divan şiirinin en lirik şairi.</b> “İlimsiz şiir temelsiz duvar gibidir.”', 'Aşk acısından hoşnuttur, vuslatı istemez; mecazi aşktan hakiki aşka.', 'Halk şairlerini de etkiledi. Leyla vü Mecnun\'u Taşlıcalı Yahya\'nın teşvikiyle yazdı.'], ['<b>Leyla vü Mecnun</b> (en ünlü mesnevi)', '<b>Su Kasidesi</b> (naat)', '<b>Beng ü Bade</b> (afyon ile şarabın münazarası)', '<b>Hadikatü\'s-Süeda</b> (mensur, Kerbela olayı)', '<b>Şikâyetname</b> (mensur mektup)', 'Rind ü Zahid, Sıhhat ü Maraz (Farsça)', 'Türkçe, Farsça ve Arapça divanlar']),
  A('Baki', '1526-1600', ['Kanuni döneminde kadılık, kazaskerlik yaptı; şeyhülislam olamadı.', '<b>Sultanü\'ş-şuara</b> (şairler sultanı).', 'Tasavvufa yer vermez; aşk, doğa, eğlence, devrin ihtişamı. Söyleyiş güzelliği ve ahenk.', 'Mahallîleşmenin habercisi.'], ['Divan (rindane gazeller)', '<b>Kanuni Mersiyesi</b> (terkibibent)']),
  A('Bağdatlı Ruhi', '?-1605', ['Fuzuli etkisinde; sade dil, rindane ve âşıkane hava.', 'Sosyal aksaklıkları eleştirdi; Ziya Paşa ve Muallim Naci ona nazire yazdı.'], ['Divan', '<b>Terkib-i Bent</b> (en önemli eseri)']),
  A('Taşlıcalı Yahya', '?-1582', ['Mesnevileriyle tanınır; <b>hamse sahibi</b>.', 'Fuzuli\'yi Leyla vü Mecnun\'u yazmaya teşvik etti.', 'Şehzade Mustafa\'nın idamı üzerine padişahı ve Rüstem Paşa\'yı eleştirdi.'], ['<b>Şehzade Mustafa Mersiyesi</b> (terkibibent)', '<b>Şah u Geda</b> (özgün konu)', 'Yusuf u Züleyha', 'Gencine-i Raz, Gülşen-i Envar']),
  A('Hayali', '?-1557', ['Tasavvufi, lirik gazeller.', 'Mısra-ı berceste: “O mâhîler ki derya içredir deryayı bilmezler.”'], ['Divan'], extra=True),
  A('Zati', '1471-1546', ['Kanuni dönemi; kelime oyunları ve nükteleriyle tanınır.'], ['Divan', 'Şem ü Pervane'], extra=True),
  A('Lamii Çelebi', '?-1532', ['Bursalı; çok eser veren şair, hamse sahibi sayılır.'], ['Bursa şehrengizi', 'Vamık u Azra, Vis ü Ramin'], extra=True),
 ]),
 N('17. yüzyıl', children=[
  A('Nef\'i', '1575-1633', ['<b>Kasidenin ve hicvin en büyük şairi.</b>', 'Överken göklere çıkaran, yererken yerin dibine batıran abartılı üslup; ağır dil, ses unsuruna önem.', 'Hicivleri yüzünden IV. Murat döneminde öldürüldü.'], ['Türkçe Divan', 'Farsça Divan', '<b>Siham-ı Kaza</b> (Kaza Okları; hicivleri)']),
  A('Nabi', '1642-1712', ['<b>Hikemî tarzın kurucusu.</b> Atasözü ve hikmetli sözler; sade ve öğretici.', 'Altı padişah dönemi gördü, toplumsal aksaklıkları eleştirdi.', 'Güzelden çok doğrunun peşinde.'], ['Divan', '<b>Hayriyye</b> (oğlu Ebulhayr\'a öğütler)', '<b>Hayrabad</b> (mesnevi)', '<b>Tuhfetü\'l-Harameyn</b> (hac yolculuğu)', 'Surname']),
  A('Şeyhülislam Yahya', '1561-1644', ['Rindane gazelleriyle tanınır; Baki\'nin yolunu sürdürdü.'], ['Divan'], extra=True),
  A('Naili', '?-1666', ['<b>Sebk-i hindi</b>nin önemli temsilcisi; kapalı, derin anlamlı gazeller.'], ['Divan'], extra=True),
  A('Neşati', '?-1674', ['Mevlevi şair; <b>sebk-i hindi</b> temsilcisi.'], ['Divan'], extra=True),
 ]),
 N('18. yüzyıl', children=[
  A('Nedim', '1680-1730 · İstanbul', ['<b>Lale Devri</b>nin şairi; III. Ahmet ve Damat İbrahim Paşa\'nın gözdesi, Patrona Halil İsyanı sırasında öldü.', 'Dinî konulara yer vermez; İstanbul, eğlence, Sadabad.', '<b>Mahallîleşme</b>nin zirvesi; İstanbul Türkçesi, halk deyimleri.', 'Gazel ve <b>şarkının</b> ustası; hece ölçüsüyle bir türkü yazdı.'], ['Divan', 'Sahaifü\'l-Ahbar ve Ayni Tarihi (çeviri)']),
  A('Şeyh Galip', '1757-1799 · Galata Mevlevihanesi şeyhi', ['24 yaşında divan sahibi, 26 yaşında Hüsn ü Aşk\'ı tamamladı.', '<b>Sebk-i hindi</b> temsilcisi; özgün ve zengin hayaller.', '<b>Divan şiirinin son büyük üstadı.</b>'], ['Divan', '<b>Hüsn ü Aşk</b>: alegorik, tasavvufi mesnevi. Sevgioğulları kabilesinden Hüsn ile Aşk; Aşk, Kalp ülkesinden kimyayı getirmek için yola çıkar, kuyuya düşer, cadılarla karşılaşır, Sühan (söz) ona yardım eder; sonunda aradığının kendi içinde olduğunu anlar. Nabi\'nin Hayrabad\'ını övenlere cevap olarak yazıldı.']),
  A('Koca Ragıp Paşa', '1699-1763 · sadrazam', ['<b>Hikemî tarz</b>ın Nabi\'den sonraki en önemli temsilcisi.'], ['Divan', 'Sefinetü\'r-Ragıb'], extra=True),
  A('Sünbülzade Vehbi', '1719-1809', ['Öğretici ve mizahi eserler.'], ['<b>Lütfiyye</b> (oğluna öğütler)', 'Surname', 'Tuhfe-i Vehbi (Farsça-Türkçe sözlük)'], extra=True),
 ]),
 N('19. yüzyıl', children=[
  A('Keçecizade İzzet Molla', '1785-1829', ['Divan şiirinin Tanzimat\'tan önceki son üstadı.', 'Nef\'i, Nedim, Şeyh Galip ve Fuzuli etkisi; hece ile türküler de yazdı.'], ['<b>Mihnet-i Keşan</b> (Keşan\'a sürgününü anlatan mesnevi)', 'Gülşen-i Aşk']),
  A('Enderunlu Vasıf', '1759-1824', ['Halk ağzı, hatta kadınlara özgü söyleyiş kullandı.', '<b>Mahallîleşme</b>yi genişletti; çok sevilen şarkıları var. Tekniği kusurlu sayılır.'], ['Divan']),
 ]),
])

nesir = N('Divan Nesri', children=[
 N('Özellikler', ul([
  'Konudan çok söyleyiş güzelliği önemlidir.', 'Cümleler uzun; noktalama ve paragraf yok.', 'Arapça-Farsça sözcük ve tamlamalar, söz sanatları yoğun.', '<b>Seci</b> (düzyazıda iç uyak) sık kullanılır.'])),
 N('Nesir çeşitleri', children=[
  N('Sade nesir', ul(['Halkın konuşma diline yakın, süssüz.', 'Dinî eserler, menkıbeler, halk hikâyeleri, anonim tarihler.', 'Örnek: Mercimek Ahmet <i>Kabusname</i> çevirisi, Âşıkpaşazade Tarihi, Dede Korkut.'])),
  N('Orta nesir', ul(['Hem halk diline hem süslü dile yakın; bilgi vermek amaçlı.', 'Tarih, coğrafya, biyografi, ahlak eserleri.', 'Örnek: Evliya Çelebi, Kâtip Çelebi, Naima.'])),
  N('Süslü nesir (inşa)', ul(['Sanat amaçlı; Arapça-Farsça yoğun, seci ve sanatlarla dolu.', 'Kurucusu <b>Sinan Paşa</b> (Tazarruname); diğer temsilciler <b>Nergisi ve Veysi</b>.'])),
 ]),
 N('Nesir türleri', ul([
  '<b>Tezkire:</b> şairlerin biyografileri. İlk: Nevai <i>Mecalisü\'n-Nefais</i>; Anadolu\'da ilk: Sehi Bey <i>Heşt Bihişt</i>; Latifi, Âşık Çelebi.',
  '<b>Siyasetname:</b> devlet yönetimi öğütleri. İlk örnek <i>Kutadgu Bilig</i> (manzum).',
  '<b>Seyahatname:</b> gezi yazısı (Evliya Çelebi, Seydi Ali Reis <i>Mir\'atü\'l-Memalik</i>).',
  '<b>Sefaretname:</b> elçilik raporu (Yirmisekiz Çelebi Mehmet, <i>Paris Sefaretnamesi</i>).',
  '<b>Münşeat:</b> mektup örnekleri.', '<b>Tarih ve vakayiname:</b> Naima, Âşıkpaşazade.', '<b>Menakıpname:</b> din büyüklerinin hayatları.'])),
 N('Yazarlar', children=[
  A('Sinan Paşa', '15. yy', ['<b>Süslü nesrin kurucusu.</b>'], ['<b>Tazarruname</b> (Allah\'a yakarış)', 'Maarifname']),
  A('Mercimek Ahmet', '15. yy', ['Sade nesrin örneği.'], ['<b>Kabusname</b> (Farsçadan çeviri, öğüt kitabı)']),
  A('Sehi Bey', '16. yy', ['Anadolu\'da ilk tezkireyi yazdı.'], ['<b>Heşt Bihişt</b>']),
  A('Latifi', '16. yy', ['Tezkire yazarı.'], ['Tezkiretü\'ş-Şuara']),
  A('Âşık Çelebi', '16. yy', ['Tezkire yazarı.'], ['Meşairü\'ş-Şuara']),
  A('Fuzuli (nesir)', '16. yy', ['Mensur eserleri de önemlidir.'], ['<b>Hadikatü\'s-Süeda</b> (Kerbela olayı)', '<b>Şikâyetname</b> (Kanuni\'nin bağladığı maaşı alamayışını anlatan mektup)']),
  A('Evliya Çelebi', '17. yy', ['Orta-sade nesir; konuşma diline yakın, renkli anlatım.'], ['<b>Seyahatname</b> (10 cilt)']),
  A('Kâtip Çelebi', '17. yy', ['Orta nesir; bilim insanı.'], ['<b>Keşfü\'z-Zünun</b> (kitaplar bibliyografyası)', '<b>Cihannüma</b> (coğrafya)', '<b>Mizanü\'l-Hak</b>', 'Takvimü\'t-Tevarih']),
  A('Naima', '17-18. yy', ['İlk resmî vakanüvis; orta nesir.'], ['<b>Naima Tarihi</b>']),
  A('Veysi', '17. yy', ['Süslü nesir temsilcisi.'], ['<b>Habname</b>', 'Siyer-i Nebi']),
  A('Nergisi', '17. yy', ['Süslü nesir temsilcisi; ağır dil.'], ['<b>Hamse-i Nergisi</b>']),
  A('Yirmisekiz Çelebi Mehmet', '18. yy', ['Lale Devri\'nde Paris elçisi.'], ['<b>Paris Sefaretnamesi</b>']),
 ]),
])

tree = [genel, N('Divan Şiiri', children=[kavram, bicimler, turler, akimlar, sairler]), nesir]
out = {'id': 'divan', 'intro': 'Türklerin İslamiyet\'i kabulüyle başlayan, Arap-Fars geleneğine dayanan ve Anadolu\'da yaklaşık 600 yıl süren saray ve aydın zümre edebiyatı. AYT\'de her yıl ortalama 3-4 soru çıkıyor.', 'tree': tree, 'cards': CARDS}
json.dump(out, open(os.path.join(H, '..', 'divan.json'), 'w'), ensure_ascii=False, indent=1)
def count(ns): return sum(1 + count(n.get('children', [])) for n in ns)
print('nodes', count(tree))

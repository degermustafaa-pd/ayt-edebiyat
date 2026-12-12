import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

# ---------------- İSLAMİYET ÖNCESİ VE GEÇİŞ ----------------
io = [
 N('İslamiyet öncesi Türk edebiyatı', children=[
  L('Genel özellikler', 'Şiirler <b>şölen</b> (kurban), <b>sığır</b> (av) ve <b>yuğ</b> (ölüm) törenlerinde söylendi.', 'Şairlere <b>kam, baksı, şaman, ozan</b> denir; şiirler <b>kopuz</b> eşliğinde söylenir.', 'Nazım birimi <b>dörtlük</b>, ölçü <b>hece</b>, genelde <b>yarım kafiye</b>; düz kafiye (aaab cccb).', 'Yabancı etkiden uzak arı dil; aşk, kahramanlık, doğa, ölüm temaları.', 'Sözlü dönem ürünlerinin ilk yazılı örnekleri Kaşgarlı Mahmut\'un <b>Divanü Lügati\'t-Türk</b>\'ünde yer alır.'),
  N('Sözlü dönem ürünleri', children=[
   L('Koşuk', 'Edebiyatımızın en eski nazım biçimi; sığır, şölen ve zafer eğlencelerinde söylenir.', 'Aşk, doğa, yiğitlik; 3-5 dörtlük, 7\'li ya da 8\'li hece, aaab cccb.', 'Halk şiirinde <b>koşmaya</b>, divan şiirinde <b>gazele</b> karşılık gelir.'),
   L('Sagu', 'Yuğ (ölüm) törenlerinde ölenin ardından söylenen ağıt.', 'En ünlü örnek: <b>Alp Er Tunga Sagusu</b> (Divanü Lügati\'t-Türk).', 'Halk şiirinde <b>ağıt</b>, divan şiirinde <b>mersiye</b> karşılığıdır.'),
   L('Sav', 'Bugünkü atasözünün karşılığı; kısa ve öğretici sözler.'),
   L('Destan', 'Yiğitlik, savaş, göç gibi millî olayları anlatır.', '<b>Altay-Yakut:</b> Yaratılış Destanı', '<b>Saka:</b> Alp Er Tunga, Şu Destanı', '<b>Hun:</b> Oğuz Kağan Destanı', '<b>Göktürk:</b> Bozkurt, Ergenekon', '<b>Uygur:</b> Türeyiş, Göç Destanı', 'Ayrıntılar “Masal, fabl, destan, halk hikâyesi” konusunda.'),
  ]),
  N('Yazılı dönem', children=[
   L('Göktürk (Orhun) Yazıtları', '<b>Türk edebiyatının ilk yazılı eseri</b>; 8. yy. <b>Türk adının geçtiği ilk eser</b>, ilk <b>söylev (hitabet)</b> örneği.', 'Üç yazıt: <b>Tonyukuk</b>, <b>Kül Tigin</b>, <b>Bilge Kağan</b>. Bugün Moğolistan\'da.', 'Göktürk alfabesiyle yazıldı; yazıtları taşa kazıyan <b>Yolluğ Tigin</b>.', 'İlk kez <b>V. Thomsen</b> okudu, <b>W. Radloff</b> yayımladı.', 'Konu: Türklerin Çin\'e tutsaklığı ve kurtuluşu, Kül Tigin\'in kahramanlıkları, öğütler.'),
   L('Uygur dönemi', 'Eserler dinî içerikli: Maniheizm ve Budizm.', 'Uygur alfabesi kullanıldı; yerleşik hayata geçişle Arapça-Farsça değil Sanskritçe-Çince etkisi.', 'Eserler: <b>Altun Yaruk, Sekiz Yükmek, Kalyanamkara ve Papamkara</b> (masal özellikli ilk eser), <b>Irk Bitig</b> (fal kitabı).', '<b>Bilinen ilk Türk şairi: Aprınçur Tigin.</b>'),
  ]),
 ]),
 N('Geçiş dönemi (10-13. yy)', children=[
  L('Genel özellikler', 'Türklerin İslamiyet\'i kabulünden İslami geleneğin oluşmasına kadarki eserler.', 'Uygur ve Arap alfabesi birlikte; İslam öncesi ve İslami kültür iç içe.', 'Hece ve aruz, dörtlük ve beyit birlikte kullanılır; Arap-Fars nazım biçimleri ilk kez görülür.', 'Dinî, ahlaki, didaktik konular; <b>Karahanlı (Hakaniye) Türkçesi</b>.'),
  L('Kutadgu Bilig (1069)', 'Yazarı <b>Yusuf Has Hacip</b>; “mutluluk veren bilgi”. Karahanlı hükümdarı Tabgaç Buğra Han\'a sunuldu.', 'Alegorik; dört sembolik kişi: <b>Kün Togdı</b> (hükümdar, adalet), <b>Ay Toldı</b> (vezir, saadet/kut), <b>Ögdülmiş</b> (vezirin oğlu, akıl), <b>Odgurmış</b> (derviş, akıbet/kanaat).', 'İlkleri: İslami etkili ilk eser, <b>ilk mesnevi</b>, <b>aruzla yazılan ilk eser</b>, <b>ilk siyasetname</b>, edebî nitelikli ilk eser. Didaktik.'),
  L('Divanü Lügati\'t-Türk (1074)', 'Yazarı <b>Kaşgarlı Mahmut</b>; Araplara Türkçeyi öğretmek için yazıldı (Arapça açıklamalı).', '<b>Türkçenin ilk sözlüğü, ilk dil bilgisi kitabı, ilk antolojisi.</b>', 'Koşuk, sagu ve savların ilk yazılı örnekleri burada; ilk Türk dünya haritası da içindedir.'),
  L('Atabetü\'l-Hakayık', 'Yazarı <b>Edip Ahmet Yükneki</b>; “hakikatlerin eşiği”. 12. yy.', 'Ahlak ve öğüt kitabı; aruzla, didaktik. Giriş bölümleri beyitle, asıl bölümler dörtlükle.', 'Bilginin faydası, dilin korunması, cömertlik, alçakgönüllülük gibi konular.'),
  L('Divan-ı Hikmet', '<b>Hoca Ahmet Yesevi</b>\'nin “hikmet” adlı dinî-tasavvufi şiirleri; öğrencileri topladı.', 'Çoğu dörtlük ve <b>hece</b> ölçüsüyle (7\'li, 12\'li); bir kısmı aruzla.', 'Sade dil, atasözleri. <b>Dinî-tasavvufi halk şiirinin öncü eseri.</b>'),
  L('Diğer', '<b>Dede Korkut Hikâyeleri</b>, <b>Oğuz Kağan Destanı</b> ve <b>Manas</b> da bu geçiş sürecinin sözlü ürünleridir.'),
 ]),
]

# ---------------- HALK EDEBİYATI ----------------
halk = [
 L('Genel özellikler', 'İslamiyet öncesi Türk şiirinin devamıdır; halkın içinden çıkan ozanlarca söylenir.', 'Ölçü <b>hece</b> (7, 8, 11\'li); nazım birimi <b>dörtlük</b>; çoğunlukla <b>yarım kafiye</b> ve redif.', 'Sade halk dili, somut benzetmeler; şiirlere başlık konmaz.', 'Aşk, gurbet, ayrılık, kahramanlık, ölüm, tasavvuf.', 'Üç kola ayrılır: <b>anonim halk şiiri, âşık tarzı halk şiiri, dinî-tasavvufi halk şiiri</b>.'),
 N('Anonim halk şiiri', children=[
  L('Mani', 'Halk edebiyatının <b>en yaygın</b> biçimi; tek dörtlük, <b>7\'li hece</b>, <b>aaxa</b>.', 'İlk iki dize doldurma, asıl anlam son iki dizede.', 'Türleri: <b>düz mani</b>; <b>kesik (cinaslı) mani</b> (ilk dize 7 heceden az, cinaslı kafiye); <b>yedekli (artık) mani</b> (dörtten fazla dize); <b>deyiş mani</b> (karşılıklı).'),
  L('Türkü', 'Kendine özgü ezgisi olan anonim biçim; <b>bent</b> ve her bendin sonunda tekrarlanan <b>kavuştak</b>tan oluşur.', '7, 8, 11\'li hece. Ezgisine göre bozlak, hoyrat, kayabaşı, divan gibi adlar alır.'),
  L('Ninni ve ağıt', '<b>Ninni:</b> çocuğu uyutmak için söylenir.', '<b>Ağıt:</b> ölenin ardından söylenir; İslamiyet öncesindeki karşılığı sagu, divandaki mersiye.'),
 ]),
 N('Âşık tarzı halk şiiri', children=[
  L('Genel özellikler', 'Saz (bağlama) eşliğinde şiir söyleyen âşıkların oluşturduğu gelenek; 16. yy\'da gelişti.', 'Saz çalmadan hazırlıklı yazan: <b>kalem şairi</b>; doğaçlama söyleyen: <b>meydan şairi</b>.', 'Son dörtlükte mahlas: <b>tapşırma</b>. Şiirlerin toplandığı defter: <b>cönk</b>.', 'Usta-çırak ilişkisiyle yetişirler; <b>atışma</b> (karşılıklı doğaçlama), <b>muamma</b>, <b>lebdeğmez</b> gelenekleri.', 'Aruzla da söylediler: <b>divan, selis, semai, vezn-i aher, satranç, kalenderi</b>.'),
  L('Koşma', 'En yaygın âşık biçimi; <b>11\'li hece</b>, 3-5 dörtlük, kafiye abab (ya da xaxa) cccb dddb.', 'Konusuna göre: <b>güzelleme</b> (aşk, doğa; Karacaoğlan), <b>koçaklama</b> (yiğitlik; Köroğlu, Dadaloğlu), <b>taşlama</b> (eleştiri; Seyrani, Dertli), <b>ağıt</b>.', 'İslamiyet öncesindeki karşılığı koşuk, divandaki gazel.'),
  L('Semai', 'Koşmayla aynı kafiye düzeni; farkı <b>8\'li hece</b> ve kendine özgü ezgisi.'),
  L('Varsağı', 'Güneydoğu Anadolu\'daki Varsak boyu ozanlarından; semai gibi 8\'li.', 'Ayırt edici özellik: <b>“bre, hey, behey”</b> gibi seslenmeler, yiğitçe sert eda.'),
  L('Destan (nazım biçimi)', 'Âşık şiirinin <b>en uzun</b> biçimi; dörtlük sayısı sınırsız, genelde 11\'li.', 'Savaş, deprem, yangın, salgın gibi olaylar; mizahi destanlar da vardır. Örnek: Kayıkçı Kul Mustafa\'nın <b>Genç Osman Destanı</b>.'),
 ]),
 N('Dinî-tasavvufi halk şiiri', children=[
  L('Genel özellikler', 'Tekke ve dergâhlarda derviş şairlerce söylendi.', 'İlahi aşk, peygamber sevgisi, tasavvuf, öğüt; didaktik.', 'Çoğunlukla hece, aruz da kullanıldı; divan mazmunlarından yararlanıldı.'),
  L('Türleri', '<b>İlahi:</b> Allah aşkını anlatır, en yaygın tür; tarikat izi taşımaz. Usta: <b>Yunus Emre</b>.', '<b>Nefes:</b> Alevi-Bektaşi inançlarını anlatır. Usta: <b>Pir Sultan Abdal</b>.', '<b>Nutuk:</b> tarikata yeni girenlere yol yordam öğretir.', '<b>Devriye:</b> devir kuramını (ruhun Allah\'tan gelip ona dönüşü) anlatır.', '<b>Şathiye:</b> tasavvufu alaycı, mizahi dille anlatır. Usta: <b>Kaygusuz Abdal</b>.', '<b>Deme:</b> Alevilerin cem ayinlerinde söylenir. <b>Methiye, mersiye, naat</b> de görülür.'),
 ]),
 N('Âşık edebiyatı sanatçıları', children=[
  A('Köroğlu', '16. yy', ['Yiğitlik başta olmak üzere aşk ve doğa; coşkulu, yalın dil.', 'Yalnızca hece; divan şiirinden etkilenmedi.', '<b>Koçaklamalarıyla</b> ünlü; adına Köroğlu destanı/halk hikâyesi oluştu.']),
  A('Karacaoğlan', '17. yy · Toroslar ve Güney Anadolu', ['Âşık edebiyatının <b>en lirik</b> şairi; aşk ve doğa, gurbet, ölüm.', 'Tasavvufa yer vermez; gözleme dayalı somut benzetmeler, sade dil.', 'Divan şiirinden etkilenmedi; <b>güzellemeleriyle</b> ünlü.']),
  A('Âşık Ömer', '17. yy', ['Divan şiirinden etkilenen âşık; çoğu şiiri aruzla ama ünü hece şiirlerinden.', 'Derviş Nihani ve Adli mahlaslarını da kullandı; “üstat” sayıldı.', 'İstanbul destanı ve hayvan destanları ünlü.'], ['<b>Şairname</b> (105 şairden söz eden 58 dörtlük)', 'Divan']),
  A('Kayıkçı Kul Mustafa', '17. yy · yeniçeri şairi', ['Hece ve yalın dil; kahramanlık, koçaklama ve destan.'], ['<b>Genç Osman Destanı</b> (Bağdat kuşatmasında şehit düşen Genç Osman için)']),
  A('Ercişli Emrah', '17. yy', ['Yalnızca hece, sade dil; divan etkisi yok.', 'Aşk, doğa, gurbet; adına <b>Emrah ile Selvihan</b> hikâyesi oluştu.', 'Erzurumlu Emrah ile karıştırılmamalı.']),
  A('Gevheri', '18. yy', ['Medrese eğitimi; divan şiirinden etkilendi, aruz ve hece.', 'Arapça-Farsça sözcükler fazla; adıyla anılan Gevheri makamı var.']),
  A('Dadaloğlu', '19. yy · Avşar boyu', ['Asıl adı Veli; göçebe Avşarların sözcüsü.', '<b>Koçaklamalarıyla</b> ünlü; divan etkisi yok, yalnızca hece.', 'Avşarların zorla iskânına karşı çıktı: “Ferman padişahın dağlar bizimdir.”']),
  A('Dertli', '19. yy · Gerede', ['Asıl adı İbrahim; önce Lütfi, sonra Dertli mahlası.', 'Divan etkisi; aruz ve hece. <b>Taşlamalarıyla</b> tanınır.']),
  A('Erzurumlu Emrah', '19. yy · Erzurum', ['Divan şiirinden etkilendi; aruz şiirleri fazla ama asıl başarısı hece ile koşma ve semailerde.', 'Ercişli\'den farklı olarak daha ağır bir dil.']),
  A('Seyrani', '19. yy · Kayseri Develi', ['Asıl adı Mehmet; medrese eğitimi, divan etkisi; aruz ve hece.', 'Gördüğü haksızlıkları cesaretle eleştiren <b>taşlamalarıyla</b> ünlü; tasavvufi şiirleri de var.']),
  A('Bayburtlu Zihni', '19. yy', ['Asıl adı Mehmet Emin; çoğunlukla aruz ama hece ile koşma ve destanlarıyla ünlendi.', 'Divanını saraya sunan ender halk şairlerinden; hicviyeleri ve sıla hasreti.', 'Rus istilasından sonra harap Bayburt\'u anlatan koşması: “Vardım ki yurdundan ayağ götürmüş...”'], ['Divan', '<b>Sergüzeştname</b>']),
  A('Sümmani', '19. yy · Erzurum Narman', ['Şiirlerinin çoğu koşma; divan biçimleriyle yazdıkları da var.', 'Aşk, gurbet, doğa; adına <b>Sümmani ile Gülperi</b> hikâyesi oluştu.']),
  A('Ruhsati', '19. yy · Sivas Kangal', ['Saz çalamayan ama doğaçlama güzel şiirler söyleyen şair; istediği şöhrete kavuşamadı.', 'Sade dil; aşk, ölüm, yoksulluk, zamandan şikâyet. Hece ile söylediği koşmalarıyla güçlü.']),
 ]),
 N('Dinî-tasavvufi halk sanatçıları', children=[
  A('Hacı Bektaş Veli', '13. yy · Horasan (Nişabur)', ['<b>Bektaşilik</b> tarikatının kurucusu; Ahilik ve yeniçeriler üzerinde etkili.', 'Allah aşkı, nefis terbiyesi, insan sevgisi, hoşgörü.'], ['<b>Makâlât</b> (Arapça)']),
  A('Yunus Emre', '13-14. yy', ['Dinî-tasavvufi halk şiirinin <b>en büyük</b> temsilcisi; <b>ilahinin</b> en güzel örnekleri.', 'Allah aşkı ve insan sevgisini sade, lirik bir dille anlattı; Türkçenin edebî dil olmasında büyük rolü var.', '<b>Sehl-i mümteni</b> (kolay görünen ama benzeri yazılamayan) söyleyiş.', 'Hem hece hem aruz kullandı.'], ['Divan', '<b>Risaletü\'n-Nushiyye</b> (600 beyitlik öğüt mesnevisi)']),
  A('Kaygusuz Abdal', '14-15. yy · Alanya', ['Asıl adı Alaaddin Gaybi, Alanya Beyi\'nin oğlu.', '<b>Alevi-Bektaşi edebiyatının kurucusu</b> sayılır; <b>şathiyeleriyle</b> ünlü.', 'Atasözü ve deyimlerle dolu sade dil; şiir ve düzyazı.'], ['Budalaname', 'Kitab-ı Miglate', 'Vücudname', 'Dilgüşa', 'Saraynâme', 'Gülistan']),
  A('Hacı Bayram Veli', '15. yy · Ankara', ['Asıl adı Numan; müderris iken tasavvufa yöneldi.', 'Kurduğu <b>Bayramiyye</b>, Anadolu\'da Türk bir mutasavvıfın kurduğu ilk tarikat.', 'Şeyhi\'ye mahlasını o verdi; günümüze 5 şiiri ulaştı.']),
  A('Eşrefoğlu Rumi', '15. yy', ['Hacı Bayram Veli\'nin öğrencisi, <b>Eşrefiyye</b> tarikatının kurucusu.', 'Yunus Emre etkisi; hece ve aruz, lirik ve didaktik.'], ['Divan', '<b>Müzekki\'n-Nüfus</b> (düzyazı)', 'Tarikatname']),
  A('Pir Sultan Abdal', '16. yy · Sivas Banaz', ['Asıl adı Haydar; Alevi-Bektaşi inançlarını işledi.', 'Coşkulu dil, haksızlıklara karşı duruş; tüm şiirleri hece.', '<b>Nefesleriyle</b> ünlü.']),
  A('Aziz Mahmut Hüdai', '16-17. yy · Koçhisar', ['Medrese eğitimi; İstanbul\'da tekke açtı.', 'Sade dille hikemî tarzda ilahiler; hece ve aruz. Eserlerinin çoğu Arapça.']),
  A('Niyazi-i Mısri', '17. yy · Malatya', ['Asıl adı Mehmet; didaktik tasavvufi şiirler.', 'Aruzda Nesimi ve Fuzuli, hecede Yunus Emre etkisi.']),
  A('Erzurumlu İbrahim Hakkı', '18. yy · Erzurum', ['Mutasavvıf, şair ve bilim insanı.', '“Mevlam görelim neyler / Neylerse güzel eyler” nakaratlı şiiri ünlü.'], ['Divan (İlahiname)', '<b>Marifetname</b> (astronomiden tıbba ansiklopedik eser)']),
 ]),
]

# ---------------- MASAL, FABL, DESTAN, HALK HİKÂYESİ ----------------
anlati = [
 N('Destan', children=[
  L('Özellikler', 'Bir milleti derinden etkileyen savaş, göç, kıtlık gibi olayları olağanüstü ögelerle anlatan, nazım ya da nazım-nesir karışık eserler.', 'Millîdir; kahramanlar olağanüstü güçlüdür; yer az çok bellidir, zaman belirsizdir.', 'Destan âşık şiirinde bir <b>nazım biçimi</b>nin de adıdır; ikisini karıştırma.'),
  L('Doğal ve yapma destan', '<b>Doğal destan</b> üç aşamada oluşur: <b>çekirdek (doğuş)</b> → <b>yayılma</b> → <b>derleme (yazıya geçirme)</b>.', '<b>Yapma destan:</b> yakın zamandaki bir olayın bir şairce yazılması. Örnek: Nazım Hikmet <i>Kuvayı Milliye Destanı</i>, Fazıl Hüsnü Dağlarca <i>Çanakkale Destanı</i>, Mehmet Akif <i>Çanakkale Şehitlerine</i>; dünyada Vergilius <i>Aeneis</i>, Milton <i>Kaybolmuş Cennet</i>.'),
  L('Türk destanları', '<b>İslamiyet öncesi:</b> Yaratılış (Altay-Yakut), Alp Er Tunga ve Şu (Saka), Oğuz Kağan (Hun), Bozkurt ve Ergenekon (Göktürk), Türeyiş ve Göç (Uygur).', '<b>İslami dönem:</b> Satuk Buğra Han, Manas (Kırgız; dünyanın en uzun destanlarından), Battal Gazi, Danişmend Gazi, Köroğlu, Cengiz Han destanı.'),
  L('Dünya destanları', 'Yunan: <b>İlyada ve Odysseia</b> (Homeros)', 'İran: <b>Şehname</b> (Firdevsi)', 'Hint: <b>Mahabharata, Ramayana</b>', 'Sümer: <b>Gılgamış</b> (en eski destan)', 'Fin: <b>Kalevala</b>', 'Alman: <b>Nibelungen</b>', 'Fransız: <b>Roland Destanı</b>', 'İngiliz: <b>Beowulf</b>', 'İspanyol: <b>Cid</b>', 'Rus: <b>İgor Destanı</b>', 'Japon: <b>Şinto</b>'),
 ]),
 L('Efsane', 'Olağanüstü olayları gerçekmiş gibi anlatan, inanç ve yer adlarıyla ilgili kısa anlatı.', 'Destandan farkı: millî değil, yerel ve kısa; kahramanlar sıradan insanlar olabilir.', 'Örnek: Kız Kulesi, Ağrı Dağı, Ağlayan Kaya efsaneleri.'),
 N('Masal', ul([
  'Olağanüstü kişi ve varlıkların, belirsiz yer ve zamanda başından geçenleri anlatan anonim anlatı.',
  'Tekerlemeyle başlar; dil yalın; evrensel değerler, dinî ve millî öge yok.',
  'Bölümleri: <b>döşeme</b> (tekerleme) → serim → düğüm → çözüm → <b>dilek</b> (“Onlar ermiş muradına...”).',
  'İyilik sembolleri: Hızır, derviş, Keloğlan; kötülük: dev, cadı, vezir.',
  'Türk edebiyatında masal özellikli ilk eser: <b>Kalyanamkara ve Papamkara</b> (Uygur). İlk derleme: <b>Billur Köşk</b>.',
  'Cumhuriyet\'te masal derleyenler: Pertev Naili Boratav, Eflatun Cem Güney, Naki Tezel.']) +
  '<p><b>Dünya masalları:</b> Ezop (en eski), Pançatantra / Kelile ve Dimne (Hint), Binbir Gece (Arap), Binbir Gündüz (İran), Grimm (Alman), Perrault (Fransız), Andersen (Danimarka).</p>'),
 N('Fabl', ul([
  'Kahramanları çoğunlukla hayvan olan, insanı anlatan ve <b>ders veren</b> kısa anlatı.',
  'Teşhis ve intak kullanılır; yer ve zaman belirsiz; sonunda <b>öğüt</b> bölümü (atasözü/özdeyiş).',
  'Plan: serim → düğüm → çözüm → öğüt.',
  'Dünyada: <b>Ezop</b>, <b>Beydeba</b> (Kelile ve Dimne), <b>La Fontaine</b> (17. yy).',
  'Türk edebiyatında <b>ilk fabl örneği: Şeyhi\'nin Harnâme\'si</b>. Mevlana\'nın Mesnevi\'si, Gülşehri\'nin Mantıku\'t-Tayr\'ı ve Sadi\'nin Gülistan\'ı fabl özellikli bölümler içerir.',
  'La Fontaine\'i Türkçeye çevirenler: <b>Şinasi</b>, <b>Orhan Veli</b>.']) +
  '<p><b>Masal ile farkı:</b> masal ders vermeyi amaçlamaz, anonimdir, uzundur, tekerleme ve dilek bölümü vardır; fabl ders verir, yazarı bellidir, kısadır, sonunda öğüt vardır.</p>'),
 N('Halk hikâyesi', children=[
  L('Özellikler', 'Âşık, meddah ve kıssahanlarca anlatılan, <b>nazım-nesir karışık</b> anonim hikâyeler.', 'Nesir kısımlarında olaylar ve tasvirler, nazım kısımlarında duygular.', 'Kalıplaşmış ifadeler; anlatıcılar ekleme yaptığı için varyantları oluşur.', 'İki türü: <b>destan tipi</b> (kahramanlık: Köroğlu, Battal Gazi) ve <b>aşk hikâyeleri</b>.', 'Modern hikâyeden önce hikâye işlevini gördü.'),
  L('Önemli halk hikâyeleri', '<b>Kerem ile Aslı</b> (Ahmet Mirza/Kerem ile Keşiş\'in kızı Kara Sultan/Aslı)', 'Arzu ile Kamber, Tahir ile Zühre, Ferhat ile Şirin, Leyla ile Mecnun (Arap-İran kökenli)', 'Âşık Garip (Garip ile Şahsenem), Emrah ile Selvihan, Asuman ile Zeycan, Sümmani ile Gülperi', 'Köroğlu, Battal Gazi, Danişmend Gazi (destan tipi)'),
  L('Dede Korkut Hikâyeleri', 'Destandan halk hikâyesine <b>geçiş</b> örneği.', '9-11. yy\'da oluştu, 15. yy sonunda yazıya geçirildi.', 'Bir mukaddime ve <b>13 hikâye</b> (Dresden nüshasında 12; 13. hikâye Türkistan nüshasında bulundu).', 'Beş nüshası var: Dresden, Vatikan, Türkistan, Kazan, Bursa (Günbed).', 'Oğuzların iç çekişmeleri ve düşmanlarla mücadelesi.'),
  L('Cenkname ve mesnevi', '<b>Cenkname:</b> Müslüman kahramanların savaşlarını olağanüstü ögelerle anlatan eser (Hz. Ali, Hz. Hamza, Battal Gazi; <i>Hayber Kalesi</i>, <i>Kan Kalesi</i>).', '<b>Mesnevi:</b> divan edebiyatında hikâye işlevi gören biçim. Ayrıntılar Divan edebiyatı konusunda.'),
 ]),
]

# ---------------- GELENEKSEL TÜRK TİYATROSU ----------------
tiyatro = [
 N('Karagöz', ul([
  'Deriden kesilen <b>tasvir</b>lerin ışıklı beyaz perdeye yansıtıldığı <b>gölge oyunu</b>.',
  'Oynatan kişi <b>hayalî (hayalbaz)</b>; yardımcısı tef çalıp şarkı okuyan <b>yardak</b>. Perdenin adı <b>küşteri meydanı</b>.',
  'Doğaçlamaya dayanır, yazılı metni yoktur, halkın ortak malıdır.',
  '<b>Karagöz</b> okumamış halkı, <b>Hacivat</b> aydın ya da yarı aydını temsil eder.',
  'Diğer tipler: Çelebi (züppe mirasyedi), Beberuhi (cüce), Tuzsuz Deli Bekir (zorba), Tiryaki, Zenne (kadın), Kastamonulu; çeşitli yöre ve ulustan kişiler ağızlarıyla konuşur.']) +
  '<p><b>Bölümleri:</b> <b>mukaddime</b> (giriş; Hacivat\'ın perde gazeli) → <b>muhavere</b> (Karagöz-Hacivat söyleşmesi) → <b>fasıl</b> (asıl oyun) → <b>bitiş</b> (“Her ne kadar sürç-i lisan ettikse affola”).</p>'),
 N('Orta oyunu', ul([
  'Seyircilerle çevrili <b>palanga</b> denen açık alanda oynanır.',
  'Doğaçlamaya (<b>tuluat</b>) dayanır; çalgı, şarkı, dans, taklit ve konuşmalardan oluşur.',
  'Dekor: <b>yenidünya</b> (ev olarak kullanılan paravan) ve <b>dükkân</b> (iş yeri olarak tezgâh).',
  'Baş kişiler <b>Pişekâr</b> (Hacivat\'ın karşılığı) ve <b>Kavuklu</b> (Karagöz\'ün karşılığı).',
  'Pişekâr ile Kavuklu\'nun birbirini ters anlamasından doğan gülmeceye <b>arzbar</b>, Kavuklu\'nun olağanüstü bir olayı kendi başından geçmiş gibi anlatmasına <b>tekerleme</b> denir.']) +
  '<p><b>Bölümleri:</b> mukaddime → muhavere → fasıl → bitiş.</p>'),
 L('Meddah', 'Tek kişilik hikâye anlatma ve taklit sanatı; aksesuarı <b>mendil ve baston</b>.', 'Sandalyede oturup anlatır; kişileri kendi ağızlarıyla konuşturur.', 'Kalıp bitiş sözü: “Bu kıssadır, bir mecmua kenarında kaydolunmuş...”', 'Karagöz ve orta oyunu yalnız güldürürken meddahın repertuvarı daha çeşitlidir.'),
 L('Köy seyirlik oyunları ve kukla', 'Düğün, bayram ve kış gecelerinde köylülerin oynadığı dram nitelikli anonim temsiller.', 'Güldürücü, acıklı, sessiz ve bebek (kukla) oyunları olarak gruplanır.', '<b>Kukla</b> da geleneksel tiyatronun bir koludur; Karagöz ve orta oyununa benzer konular.'),
 L('Karşılaştırma', 'Hepsi doğaçlamadır, yazılı metni yoktur, anonimdir.', 'Karagöz = gölge oyunu (perde), orta oyunu = açık alan (palanga), meddah = tek kişi.', 'Karagöz ↔ Kavuklu, Hacivat ↔ Pişekâr.'),
]

save('islam-oncesi', 'Sözlü dönem (koşuk, sagu, sav, destan), Göktürk ve Uygur yazılı dönemi ile Kutadgu Bilig, Divanü Lügati\'t-Türk, Atabetü\'l-Hakayık, Divan-ı Hikmet.', io)
save('halk', 'Anonim, âşık tarzı ve dinî-tasavvufi halk şiiri; nazım biçimleri ve tüm MEB sanatçıları.', halk)
save('anlati', 'Destan, efsane, masal, fabl ve halk hikâyesi. Her yıl 1-2 soru.', anlati)
save('tiyatro', 'Karagöz, orta oyunu, meddah ve köy seyirlik oyunları.', tiyatro)

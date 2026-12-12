import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

# ---------------- ŞİİR BİLGİSİ ----------------
siir = [
 L('Temel kavramlar',
   '<b>Şiir (nazım):</b> imge, ritim ve ahenge dayanan, düş gücüyle oluşturulan edebî anlatım.',
   '<b>Şiir geleneği:</b> ortak zevk ve dil anlayışındaki şairlerin ortak biçim, ahenk ve imge kullanımı.',
   '<b>Söyleyici (şiir öznesi):</b> şiirde konuşan kişi ya da varlık; şairle aynı olmak zorunda değil.',
   '<b>Mahlas:</b> divan şairinin takma adı. Halk şiirinde mahlasın son dörtlükte söylenmesine <b>tapşırma</b> denir.',
   '<b>Tema (izlek):</b> şiirin ana duygu ya da düşüncesi. <b>Konu:</b> şiirde anlatılan şey.',
   '<b>İmge:</b> şairin zihninde canlandırdığı, duyulara seslenen yeni ve özgün hayal.',
   '<b>Manzume:</b> ölçülü, uyaklı ama sanat değeri zayıf metin; şiirden farkı sanat değeridir.'),
 N('Nazım birimi', ul([
   'Şiirde anlam bütünlüğü taşıyan en küçük dize topluluğu.',
   '<b>Dize (mısra):</b> şiirin her bir satırı. Tek başına anlamlı bağımsız dize <b>mısra-ı azade</b>, öz ve güzel dize <b>mısra-ı berceste</b>.',
   '<b>Beyit:</b> iki dize; divan şiirinde yaygın.',
   '<b>Dörtlük:</b> dört dize; halk şiirinde yaygın.',
   '<b>Bent:</b> üç ya da daha fazla dizeden oluşan bölüm.'])),
 N('Ahenk unsurları', children=[
  L('Ölçü (vezin)',
    '<b>Hece ölçüsü:</b> dizelerdeki hece sayısının eşitliği. Millî ölçümüz. En çok 7, 8, 11, 14\'lü kullanılır. İslamiyet öncesi, halk şiiri, Millî Edebiyat ve Beş Hececiler.',
    '<b>Durak:</b> hece ölçüsünde okurken durulan yer; sözcük bölünmez. 4+3 (7), 4+4 / 5+3 (8), 6+5 / 4+4+3 (11), 7+7 (14).',
    '<b>Aruz ölçüsü:</b> hecelerin açık (.) ya da kapalı (–) oluşuna dayanır. Divan, Tanzimat, Servetifünun, Fecriati. Aruzla yazılan ilk eser <b>Kutadgu Bilig</b>.',
    '<b>Serbest ölçü:</b> hece sayısı ve uzunluk kuralı yok; ahenk vurgu, tonlama, aliterasyon, asonansla sağlanır. Garip\'ten sonra yaygınlaştı.'),
  L('Kafiye (uyak) ve redif',
    '<b>Redif:</b> dize sonlarında görevi ve anlamı aynı olan ek, sözcük ya da söz grubu. Önce redif ayrılır, kalan ses benzerliği kafiyedir.',
    '<b>Yarım kafiye:</b> tek ses benzerliği.',
    '<b>Tam kafiye:</b> iki ses benzerliği.',
    '<b>Zengin kafiye:</b> ikiden fazla ses benzerliği.',
    '<b>Cinaslı kafiye:</b> yazılışı aynı, anlamı farklı (sesteş) sözcüklerle; mani ve tuyuğda.'),
  N('Kafiye düzeni', ul([
    '<b>Düz:</b> aaaa / bbba (koşma, divan)', '<b>Mani tipi:</b> aaxa (mani, rubai, tuyuğ)',
    '<b>Örüşük:</b> abab', '<b>Çapraz:</b> abba', '<b>Sarmal:</b> aba bcb cdc (terza rima)'])),
  L('Diğer ahenk unsurları',
    '<b>Asonans:</b> aynı ünlülerin tekrarı.', '<b>Aliterasyon:</b> aynı ünsüzlerin tekrarı.',
    '<b>Nakarat:</b> her bölümün sonunda aynen tekrarlanan dize(ler).', 'Sözcük ve söz gruplarının tekrarı da ahenk sağlar.'),
 ]),
 N('Nazım biçimleri (genel tablo)', ul([
   '<b>İslamiyet öncesi:</b> koşuk, sagu, destan (dörtlük, hece).',
   '<b>Anonim halk şiiri:</b> mani, türkü, ninni, ağıt.',
   '<b>Âşık tarzı:</b> koşma, semai, varsağı, destan.',
   '<b>Aruzla halk şiiri:</b> divan, kalenderi, selis, semai, vezn-i aher.',
   '<b>Divan şiiri:</b> gazel, kaside, mesnevi, kıta, müstezat (beyit); rubai, tuyuğ, şarkı, murabba (dörtlük); terkibibent, terciibent, muhammes (bent).',
   '<b>Batı etkisinde:</b> sone, terza rima, triyole, balad, serbest nazım.']) +
   '<p>Ayrıntılar ilgili konuların içinde (Halk edebiyatı, Divan edebiyatı, Edebî akımlar).</p>'),
 N('Konularına göre şiir türleri', children=[
  L('Lirik şiir', 'Aşk, doğa, özlem, ölüm gibi duyguları coşkulu bir dille anlatır. Adı “lir” çalgısından gelir.', 'Örnek biçim ve türler: koşma, semai, gazel, ağıt, mersiye, ilahi, münacat.', 'Fuzuli, Baki, Nedim, Yunus Emre, Yahya Kemal, Cahit Sıtkı.'),
  L('Epik şiir', 'Savaş ve kahramanlık konularını coşkuyla anlatır; destani, hamasi şiir de denir (Batı\'da <b>epope</b>).', 'Koçaklama, destan, varsağı epik özelliktedir.', 'Dadaloğlu, Köroğlu, Mehmet Akif (Çanakkale Şehitlerine), Fazıl Hüsnü Dağlarca.'),
  L('Didaktik şiir', 'Bilgi, öğüt, düşünce vermek için yazılır.', 'Manzum hikâyeler ve fabllar didaktiktir. İlk örnek <b>Kutadgu Bilig</b>.', 'Yunus Emre, Ziya Paşa, Tevfik Fikret, Ziya Gökalp.'),
  L('Pastoral şiir', 'Doğa güzelliklerini, kır ve çoban hayatını sade bir dille anlatır.', 'Monolog biçimindekine <b>idil</b>, karşılıklı konuşma biçimindekine <b>eglog</b> denir.', 'Faruk Nafiz, Kemalettin Kamu, Ömer Bedrettin Uşaklı, Cahit Külebi.'),
  L('Satirik şiir', 'Kişi ya da toplumun aksaklıklarını alaylı, iğneleyici dille eleştirir.', 'Halk şiirinde <b>taşlama</b>, divan şiirinde <b>hicviye</b>, günümüzde <b>yergi</b>.', 'Şeyhi, Nef\'i, Bağdatlı Ruhi, Pir Sultan Abdal, Ruhsati, Neyzen Tevfik.'),
  L('Dramatik şiir', 'Eski tiyatroda kullanılan, sahnede söylenmek üzere yazılmış manzum oyunlar.', 'Namık Kemal, Abdülhak Hamit, Faruk Nafiz.'),
 ]),
 L('Şiir çözümleme ipuçları',
   'Ölçüyü bulmak için hece say; dizeler eşitse hece, hece sayısı farklıysa serbest ya da aruz.',
   'Kafiye bulurken önce rediften başla: dizelerin sonundaki aynı görevli ek ve sözcükleri ayır.',
   'Dörtlük + hece + aaab / cccb → koşma; beyit + aruz + aa ba ca → gazel.',
   'Son dörtlükte şair adı → tapşırma, halk şiiri; son beyitte mahlas → divan şiiri.'),
]

# ---------------- SÖZ SANATLARI ----------------
sanat = [
 N('Anlamla ilgili temel sanatlar', children=[
  L('Teşbih (benzetme)', 'Aralarında ortak yön bulunan iki şeyden zayıfı güçlüye benzetmek.', 'Öğeler: <b>benzeyen</b>, <b>kendisine benzetilen</b> (asıl öğeler), <b>benzetme yönü</b>, <b>benzetme edatı</b> (gibi, kadar, sanki...).', 'Dört öğe de varsa ayrıntılı teşbih; yalnız asıl öğeler varsa <b>teşbih-i beliğ</b> (güzel benzetme): “aslan asker”.', '“Kar gibi beyaz eller” → eller (benzeyen), kar (benzetilen), beyaz (yön), gibi (edat).'),
  L('İstiare (eğretileme)', 'Benzetmenin asıl öğelerinden yalnızca biriyle yapılan benzetme.', '<b>Açık istiare:</b> yalnızca kendisine benzetilen söylenir. “Ağlıyor <i>yıldızlar</i> (gözler)”.', '<b>Kapalı istiare:</b> yalnızca benzeyen söylenir, benzetilenin bir özelliği verilir. “Rüzgâr <i>öfkeyle</i> kükredi” (rüzgâr aslana benzetilmiş).', 'Kişileştirme çoğu zaman kapalı istiare içerir.'),
  L('Mecaz-ı mürsel (ad aktarması)', 'Benzetme amacı olmadan bir sözü başka bir söz yerine kullanmak.', 'Parça-bütün, iç-dış, yer-insan, sanatçı-eser ilgisi: “Sobayı yaktık” (odunu), “Fuzuli\'yi okudum” (eserini), “Ankara açıklama yaptı” (hükûmet).'),
  L('Teşhis ve intak', '<b>Teşhis (kişileştirme):</b> insan dışındaki varlıklara insan özelliği vermek.', '<b>İntak (konuşturma):</b> insan dışındaki varlıkları konuşturmak. İntak varsa teşhis de vardır.', 'Fabllarda ikisi birlikte görülür.'),
  L('Kinaye (değinmece)', 'Bir sözü hem gerçek hem mecaz anlamı düşünülecek şekilde kullanmak; asıl kastedilen mecaz anlamdır.', '“Kapısı herkese açıktır” (konuksever).'),
  L('Tariz (iğneleme)', 'Bir sözü tam tersini kastederek, alaylı biçimde söylemek.', '“Ne kadar çalışkansın, bütün gün yattın!”'),
 ]),
 N('Diğer söz sanatları', children=[
  L('Mübalağa (abartma)', 'Bir şeyi olduğundan çok büyük ya da küçük göstermek.', '“Bir ah çeksem dağı taşı eritir.”'),
  L('Hüsn-i talil (güzel nedene bağlama)', 'Bir olayı gerçek nedeninin dışında, güzel ve hayalî bir nedene bağlamak.', '“Güneş, senin yüzünü görünce utancından bulutlara saklandı.”'),
  L('Tezat (karşıtlık)', 'Karşıt kavram ya da durumları bir arada kullanmak.', '“Ağlarım hatıra geldikçe gülüştüklerimiz.”'),
  L('Tenasüp (uygunluk)', 'Anlamca birbiriyle ilgili sözcükleri bir arada kullanmak (benzetme amacı olmadan).', 'gül-bülbül-bahçe, yay-ok-kirpik.'),
  L('Telmih (hatırlatma)', 'Herkesçe bilinen bir olaya, kişiye, hikâyeye, ayete ya da atasözüne gönderme yapmak.', 'Leyla ile Mecnun, Ferhat ile Şirin, Hz. Yusuf, Çanakkale...'),
  L('İrsal-i mesel', 'Bir düşünceyi atasözü ya da özdeyişle kanıtlamak; genelde ikinci dizede atasözü olur.'),
  L('Tecahül-i arif (bilmezden gelme)', 'Bilinen bir şeyi bilmiyormuş gibi soru sorarak anlatmak.', '“Bu kız mı, yoksa bir peri mi?”'),
  L('Tevriye', 'Birden fazla anlamı olan bir sözcüğü, uzak anlamı kastedecek şekilde kullanmak.'),
  L('Cinas', 'Yazılışı aynı, anlamı farklı sözcükleri bir arada kullanmak (sesteşlik). Cinaslı kafiye mani ve tuyuğda.'),
  L('Seci', 'Düzyazıda (nesirde) iç kafiye. Divan nesrinde ve dinî metinlerde sık görülür.'),
  L('Aliterasyon ve asonans', 'Aliterasyon: ünsüz tekrarı. Asonans: ünlü tekrarı. Ahenk sağlar.'),
  L('Nida, istifham, rücu', '<b>Nida:</b> coşkuyla seslenme (Ey, ah). <b>İstifham:</b> cevap beklemeden soru sorma. <b>Rücu:</b> söylenen sözden vazgeçip daha güçlüsünü söyleme.'),
 ]),
 L('Ayırt etme ipuçları',
   'Benzetme edatı (gibi) varsa önce teşbihe bak; benzetilen tek başına kaldıysa açık istiare.',
   'Benzetme yoksa ama sözcük başka bir şeyin yerine kullanılmışsa mecaz-ı mürsel.',
   'Gerçek anlamı da mümkünse kinaye; yalnızca alay varsa tariz.',
   'Gerçek nedeni bilinen bir olaya hayalî neden veriliyorsa hüsn-i talil.'),
]

# ---------------- NESİR BİLGİSİ ----------------
nesir = [
 N('Olay çevresinde gelişen metinler', children=[
  L('Anlatma ve gösterme', '<b>Anlatmaya bağlı:</b> hikâye, roman, masal, fabl, destan, halk hikâyesi, mesnevi.', '<b>Göstermeye bağlı:</b> tiyatro (trajedi, komedi, dram) ve geleneksel tiyatro.'),
  N('Hikâye (öykü)', ul([
   'Yaşanmış ya da yaşanabilir olayları kısa olarak anlatan türdür; tek bir olay, az kişi.',
   'Yapı unsurları: <b>olay örgüsü, kişiler, zaman, mekân, anlatıcı ve bakış açısı</b>.',
   'Olay örgüsü: <b>serim</b> (giriş), <b>düğüm</b> (gelişme), <b>çözüm</b> (sonuç).',
   '<b>Olay hikâyesi (Maupassant tarzı):</b> serim-düğüm-çözüm planlı, merak unsuru. Ömer Seyfettin, Refik Halit, Sabahattin Ali.',
   '<b>Durum hikâyesi (Çehov tarzı):</b> kesin bir olay örgüsü yok, bir kesit ya da durum anlatılır. Sait Faik, Memduh Şevket Esendal.',
   '<b>Modern hikâye:</b> bilinç akışı, iç monolog, parçalı anlatım. Haldun Taner, Bilge Karasu, Sevim Burak.',
   'Türk edebiyatında ilk hikâye örneği: Ahmet Mithat <i>Letaif-i Rivayat</i>; ilk modern hikâye: Sami Paşazade Sezai <i>Küçük Şeyler</i>.'])),
  N('Roman', ul([
   'Uzun, ayrıntılı, çok kişili ve çok olaylı anlatı.',
   'Konularına göre: tarihî, macera, psikolojik, aile, toplumsal, köy, polisiye, bilimkurgu.',
   'Akımlarına göre: romantik, realist, natüralist, modernist, postmodernist.',
   'İlk çeviri roman: <i>Telemak</i> (Yusuf Kâmil Paşa). İlk yerli roman: <i>Taaşşuk-ı Talat ve Fitnat</i> (Şemsettin Sami). İlk edebî roman: <i>İntibah</i> (Namık Kemal). İlk realist roman: <i>Araba Sevdası</i>. İlk natüralist roman: <i>Zehra</i>. İlk tarihî roman: <i>Cezmi</i>. İlk psikolojik roman: <i>Eylül</i> (Mehmet Rauf).']) +
   '<p><b>Bakış açıları:</b></p>' + ul([
   '<b>İlahi (hâkim / tanrısal):</b> anlatıcı her şeyi bilir, kişilerin iç dünyasını da anlatır; 3. kişi.',
   '<b>Kahraman anlatıcı:</b> olayları yaşayan kişi anlatır; 1. kişi.',
   '<b>Gözlemci (müşahit):</b> anlatıcı yalnızca gördüğünü anlatır, iç dünyaya girmez; 3. kişi.',
   '<b>Çoğul bakış açısı:</b> olaylar farklı kişilerin gözünden anlatılır.']) +
   '<p><b>Anlatım teknikleri:</b> iç monolog, bilinç akışı, geriye dönüş (flashback), leitmotiv, diyalog, montaj.</p>'),
  N('Tiyatro', ul([
   'Sahnede canlandırılmak üzere yazılan, göstermeye dayalı tür.',
   'Yapı: <b>perde, sahne, tablo</b>; diyalog ve monolog; <b>dramatik örgü</b> ve çatışma.',
   '<b>Trajedi:</b> soylu kişilerin acıklı hikâyesi, üç birlik kuralı (zaman, yer, olay), yüksek dil. Sophokles, Racine, Shakespeare.',
   '<b>Komedi:</b> insanların ve toplumun gülünç yönleri; amaç güldürürken düşündürmek. Aristophanes, Molière.',
   '<b>Dram:</b> romantizmle doğdu; trajik ve komik ögeler bir arada, üç birlik kuralı yok. Victor Hugo, Shakespeare.',
   '<b>Epik tiyatro:</b> Brecht; seyirciyi oyuna kaptırmadan düşündürmeyi amaçlar.',
   '<b>Absürt tiyatro:</b> Beckett, Ionesco; anlamsızlık, iletişimsizlik.',
   'İlk yerli tiyatro: Şinasi <i>Şair Evlenmesi</i> (1860). İlk sahnelenen: Namık Kemal <i>Vatan yahut Silistre</i>.'])),
 ]),
 N('Öğretici metinler', children=[
  L('Makale', 'Bir düşünceyi kanıtlarla, bilimsel ve nesnel bir dille savunur; ciddi ve öğretici.', 'İlk makale: Şinasi\'nin <i>Tercüman-ı Ahval</i> mukaddimesi.'),
  L('Deneme', 'Yazarın herhangi bir konudaki kişisel görüşlerini kanıtlama kaygısı olmadan, samimi bir dille anlatması.', 'Batı\'da Montaigne; bizde Nurullah Ataç, Suut Kemal Yetkin, Sabahattin Eyüboğlu, Cemil Meriç.'),
  L('Fıkra (köşe yazısı)', 'Gazete ve dergilerde güncel konuları kısa, sade ve esprili bir dille yorumlar.', 'Ahmet Rasim, Falih Rıfkı Atay, Refik Halit.'),
  L('Sohbet (söyleşi)', 'Bir konuyu okurla karşılıklı konuşuyormuş gibi samimi bir dille anlatır.', 'Ahmet Rasim, Şevket Rado, Ahmet Haşim.'),
  L('Eleştiri', 'Bir eseri olumlu ve olumsuz yönleriyle değerlendirir.', 'Bizde ilk örnekler Namık Kemal <i>Tahrib-i Harabat</i>; Cumhuriyet\'te Nurullah Ataç.'),
  L('Biyografi ve otobiyografi', '<b>Biyografi:</b> bir kişinin hayatını başkası anlatır (eski adı tezkire, menakıpname).', '<b>Otobiyografi:</b> kişi kendi hayatını anlatır.'),
  L('Anı (hatıra)', 'Yazarın yaşadığı ya da tanık olduğu olayları anlatır. Falih Rıfkı <i>Çankaya</i>, Halide Edip <i>Mor Salkımlı Ev</i>.'),
  L('Gezi yazısı', 'Gezilip görülen yerlerin izlenimleri. Evliya Çelebi <i>Seyahatname</i>, Ahmet Haşim <i>Frankfurt Seyahatnamesi</i>, Falih Rıfkı <i>Denizaşırı</i>.'),
  L('Mektup, günlük, röportaj', '<b>Mektup:</b> özel, resmî, edebî mektuplar.', '<b>Günlük:</b> o gün yaşananların tarih atılarak yazılması (Salah Birsel, Nurullah Ataç).', '<b>Röportaj:</b> bir konuyu yerinde araştırıp gözlem ve görüşmelerle aktarma.', '<b>Mülakat:</b> bir kişiyle yapılan soru-cevap.'),
 ]),
 L('Sözlü anlatım türleri', 'Nutuk (söylev), konferans, panel, açık oturum, sempozyum, münazara, forum.', '<b>Münazara:</b> iki grubun bir konuyu jüri önünde tartışması.', '<b>Panel:</b> uzmanların bir konuyu dinleyici önünde tartışması.', '<b>Sempozyum:</b> bilimsel bir konunun birkaç oturumda farklı uzmanlarca sunulması.'),
]

save('siir', 'Şiirin yapısı, ahenk unsurları ve türleri. AYT\'de her yıl 2-3 soru: ölçü, kafiye-redif, nazım biçimi tanıma ve şiir türleri.', siir)
save('sanat', 'Teşbihten hüsn-i talile kadar söz sanatları. Her yıl 1-2 soru; özellikle teşbih-istiare ayrımı ve hüsn-i talil soruluyor.', sanat)
save('nesir', 'Hikâye, roman ve tiyatronun yapısı ile öğretici metinler. Her yıl 1-3 soru.', nesir)

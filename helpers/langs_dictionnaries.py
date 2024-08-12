# Used because some projects have been merged in this one, using different langs identifiers
def changeSomeExtension(ext):
    if ext == "lt":
        ext = "li"
    elif ext == "tr":
        ext = "tk"
    elif ext == "lv":
        ext = "la"
    elif ext == "sk":
        ext = "sl"
    elif ext == "da":
        ext = "dk"
    elif ext == "ca":
        ext = "ct"
    return ext    
    
      
def getLangLonger(lang):
    lang = changeSomeExtension(lang)
    
    if lang == "en":
        lang = "English"
    elif lang == "nl":
        lang = "Dutch"
    elif lang == "de":
        lang = "German"   
    elif lang == "fr":
        lang = "French"  
    elif lang == "es":
        lang = "Spanish"  
    elif lang == "it":
        lang = "Italian"  
    elif lang == "pt":
        lang = "Portuguese"
    elif lang == "ja":
        lang = "Japanese"
    elif lang == "zh":
        lang = "Chinese"
    elif lang == "ar":
        lang = "Arabic"
    elif lang == "hi":
        lang = "Hindi"  
    elif lang == "ma":
        lang = "Marathi"  
    elif lang == "tm":
        lang = "Tamil"  
    elif lang == "gu":
        lang = "Gujarati"
    elif lang == "se":
        lang = "Swedish"    
    elif lang == "sv":
        lang = "Swedish"    
    elif lang == "dk":
        lang = "Danish"   
    elif lang == "no":
        lang = "Norwegian"       
    elif lang == "ir":
        lang = "Irish"       
    elif lang == "fi":
        lang = "Finnish"     
    elif lang == "tk":
        lang = "Turkish"
    elif lang == "pl":
        lang = "Polish"  
    elif lang == "ru":
        lang = "Russian"  
    elif lang == "ro":
        lang = "Romanian"
    elif lang == "hu": 
        lang = "Hungarian"
    elif lang == "cz": 
        lang = "Czech"
    elif lang == "he": 
        lang = "Hebrew"
    elif lang == "sh": 
        lang = "Serbo-Croatian"
    elif lang == "lu": 
        lang = "Luxembourgish"
    elif lang == "la": 
        lang = "Latvian"
    elif lang == "li": 
        lang = "Lithuanian"
    elif lang == "bs": 
        lang = "Bosnian"
    elif lang == "gk": 
        lang = "Greek"
    elif lang == "ua": 
        lang = "Ukrainian"
    elif lang == "bu": 
        lang = "Bulgarian"
    elif lang == "sl": 
        lang = "Slovak"
    elif lang == "hr" :  
        lang = "Croatian"
    elif lang == "ct" :  
        lang = "Catalan"
    elif lang == "is":  
        lang = "Icelandic"
    elif lang == "si":  
        lang = "Slovenian"    
    elif lang == "ko" :  
        lang = "Korean"
    elif lang == "ee" :  
        lang = "Estonian"
    elif lang == "rs" :  
        lang = "Serbian"
    elif lang == "za":  
        lang = "Afrikaans"  
    if lang == "ceb":
        lang = "Cebuano"
    elif lang == "id":
        lang = "Indonesian"
    elif lang == "jv":
        lang = "Javanese"
    elif lang == "km":
        lang = "Khmer"
    elif lang == "th":
        lang = "Thai"
    elif lang == "mr":
        lang = "Marathi"
    elif lang == "ms":
        lang = "Malay"
    elif lang == "my":
        lang = "Burmese"
    elif lang == "tl":
        lang = "Tagalog"
    elif lang == "uk":
        lang = "Ukrainian"
    elif lang == "sr":
        lang = "Serbian"

    return lang

toc_translations = {
    "en": "Table of contents:",
    "nl": "Inhoudstafel:",
    "de": "Inhalt:",
    "fr": "Table des matières :",
    "es": "Tabla de contenido:",
    "it": "Indice:",
    "pt": "Índice:",
    "ja": "目次：",
    "zh": "目录：",
    "ar": "جدول المحتويات:",
    "hi": "सूची:",
    "ma": "विषयसूची:",
    "tm": "பட்டியல்:",
    "gu": "સૂચિ:",
    "sv": "Innehållsförteckning:",
    "dk": "Indholdsfortegnelse:",
    "no": "Innholdsfortegnelse:",
    "ir": "Clár an ábhair:",
    "fi": "Sisällysluettelo:",
    "tk": "İçindekiler:",
    "pl": "Spis treści:",
    "ru": "Содержание:",
    "ro": "Cuprins:",
    "hu": "Tartalomjegyzék:",
    "cz": "Obsah:",
    "he": "תוכן עניינים:",
    "sh": "Садржај:",
    "lu": "Inhaltleechteverzeechnes:",
    "la": "Satursrādītājs:",
    "li": "Turinys:",
    "bs": "Sadržaj:",
    "gk": "Πίνακας περιεχομένων:",
    "ua": "Зміст:",
    "bu": "Съдържание:",
    "sl": "Kazalo:",
    "hr": "Sadržaj:",
    "ct": "Taula de continguts:",
    "is": "Efnisyfirlit:",
    "si": "Kazalo vsebine:",
    "ko": "목차:",
    "ee": "Sisukord:",
    "rs": "Садржај:",
    "za": "Inhoudsopgawe:",
    "ceb": "Taulan sa sulod:",
    "id": "Daftar isi:",
    "jv": "Isi:",
    "km": "មាតិការដើម:",
    "th": "สารบัญ:",
    "mr": "सूची:",
    "ms": "Kandungan:",
    "my": "မူဝါဒ:",
    "tl": "Talaan ng nilalaman:",
    "uk": "Зміст:",
    "sr": "Садржај:",
    "ja": "目次",
    "jp": "目次",
    "se": "Innehållsförteckning"
}



QA_dict = { 
    "en": "Frequently Asked Questions (Q-A)",
    "nl": "Veelgestelde vragen",
    "de": "Häufig gestellte Fragen",
    "fr": "Foire aux questions",
    "es": "Preguntas frecuentes",
    "it": "Domande frequenti",
    "pt": "Perguntas frequentes",
    "ja": "よくある質問（Q-A）",
    "zh": "常见问题",
    "ar": "الأسئلة الشائعة",
    "hi": "सामान्य प्रश्न",
    "ma": "सामयिक प्रश्नहरू",
    "tm": "கேள்விகள்:",
    "gu": "સામાન્ય પ્રશ્નો",
    "sv": "Vanliga frågor",
    "dk": "Ofte stillede spørgsmål",
    "no": "Ofte stilte spørsmål",
    "ir": "پرسش‌های متداول (س-ج)",
    "fi": "Usein kysytyt kysymykset",
    "tk": "Sıkça Sorulan Sorular",
    "pl": "Najczęściej zadawane pytania",
    "ru": "Часто задаваемые вопросы",
    "ro": "Întrebări frecvente",
    "hu": "Gyakran Ismételt Kérdések (G-I-K)",
    "cz": "Často kladené otázky",
    "he": "שאלות נפוצות",
    "sh": "Često postavljana pitanja",
    "lu": "Häufig gestallte Froen",
    "la": "Saepe interrogata",
    "li": "Dažniausiai užduodami klausimai",
    "bs": "Često postavljana pitanja",
    "gk": "Συχνές Ερωτήσεις (Σ-Ε)",
    "ua": "Часті питання",
    "bu": "Често задавани въпроси",
    "sl": "Pogosta vprašanja",
    "hr": "Često postavljana pitanja",
    "ct": "Preguntes més freqüents (Q-F)",
    "is": "Algengar spurningar",
    "si": "Pogosta vprašanja",
    "ko": "자주 묻는 질문 (FAQ)",
    "ee": "Korduma kippuvad küsimused (KKK)",
    "rs": "Честа питања",
    "za": "Gereelde Vrae (GV)",
    "ceb": "Mga Seryosong Pangutana",
    "id": "Pertanyaan yang Sering Diajukan (Q-A)",
    "jv": "Pertanyaan sing Sering Ditanya",
    "km": "សំណួរដែលត្រូវបានសួរដល់មក",
    "th": "คำถามที่พบบ่อย",
    "mr": "अक्सर पूचणारी प्रश्ने (प-प)",
    "ms": "Soalan Lazim",
    "my": "မျိုးစုမျိုးကိုမြှင့်ရန်:",
    "tl": "Madalas Itanong (MI)",
    "uk": "Поширені питання",
    "sr": "Честа питања"
}

Conclusion_dict = {
    "en": "Conclusion",
    "nl": "Conclusie",
    "de": "Fazit",
    "fr": "Conclusion",
    "es": "Conclusión",
    "it": "Conclusioni",
    "pt": "Conclusão",
    "ja": "結論",
    "zh": "结论",
    "ar": "الختام",
    "hi": "निष्कर्ष",
    "ma": "निष्कर्षहरू",
    "tm": "கொடுப்பான்:",
    "gu": "નાંખાર",
    "sv": "Slutsats",
    "dk": "Konklusion",
    "no": "Konklusjon",
    "ir": "نتیجه (ن)",
    "fi": "Johtopäätös",
    "tk": "Sonuç",
    "pl": "Wnioski",
    "ru": "Заключение",
    "ro": "Concluzie",
    "hu": "Következtetés",
    "cz": "Závěr",
    "he": "סיכום",
    "sh": "Zaključak",
    "lu": "Schlussfolgerung",
    "la": "Conclusio",
    "li": "Išvados",
    "bs": "Zaključak",
    "gk": "Συμπέρασμα (Σ)",
    "ua": "Висновок",
    "bu": "Заключение",
    "sl": "Zaključek",
    "hr": "Zaključak",
    "ct": "Conclusió (C)",
    "is": "Niðurstaða",
    "si": "Zaključek",
    "ko": "결론",
    "ee": "Järeldus",
    "rs": "Zaključak",
    "za": "Afsluiting",
    "ceb": "Kahinumdoman",
    "id": "Kesimpulan",
    "jv": "Kesimpulan",
    "km": "សំណើប",
    "th": "สรุป",
    "mr": "निष्कर्ष",
    "ms": "Kesimpulan",
    "my": "အကြောင်းကြားမှု",
    "tl": "Wakas",
    "uk": "Висновок",
    "sr": "Zaključak",
}

show_more_dict = {
    "en": "Show more",
    "nl": "Meer tonen",
    "de": "Mehr anzeigen",
    "fr": "Voir plus",
    "es": "Mostrar más",
    "it": "Mostra di più",
    "pt": "Mostrar mais",
    "ja": "もっと表示",
    "zh": "查看更多",
    "ar": "عرض المزيد",
    "hi": "और दिखाएँ",
    "ma": "थप देखाउ",
    "tm": "கூடுதல் காட்சிகள்",
    "gu": "વધુ બતાવો",
    "sv": "Visa mer",
    "dk": "Vis mere",
    "no": "Vis mer",
    "ir": "نمایش بیشتر (ن-ب)",
    "fi": "Näytä lisää",
    "tk": "Daha fazla göster",
    "pl": "Pokaż więcej",
    "ru": "Показать больше",
    "ro": "Afișează mai mult",
    "hu": "Mutass többet",
    "cz": "Zobrazit více",
    "he": "הצג עוד",
    "sh": "Prikaži više",
    "lu": "Méi weisen",
    "la": "Ostendere plus",
    "li": "Rodyti daugiau",
    "bs": "Prikaži više",
    "gk": "Δείξε περισσότερα",
    "ua": "Показати більше",
    "bu": "Показване на повече",
    "sl": "Pokaži več",
    "hr": "Prikaži više",
    "ct": "Mostra més (MM)",
    "is": "Sýndu meira",
    "si": "Pokaži več",
    "ko": "더 보기",
    "ee": "Näita rohkem (NR)",
    "rs": "Prikaži više",
    "za": "Wise mei",
    "ceb": "Ipakita pa",
    "id": "Tampilkan lebih banyak",
    "jv": "Tampilkan luwih",
    "km": "បង្ហាញច្រើនទៀត",
    "th": "แสดงเพิ่มเติม",
    "mr": "अधिक दाखवा",
    "ms": "Paparkan lebih",
    "my": "ပိုမိုပါပစ္စည်းများ:",
    "tl": "Ipakita pa",
    "uk": "Показати більше",
    "sr": "Prikaži više",
}

featured_product_dict = {
    "en": "Discover the product featured in this post",
    "nl": "Ontdek het product dat in deze post wordt uitgelicht",
    "de": "Entdecken Sie das in diesem Beitrag vorgestellte Produkt",
    "fr": "Découvrez le produit présenté dans cet article",
    "es": "Descubre el producto destacado en esta publicación",
    "it": "Scopri il prodotto in evidenza in questo post",
    "pt": "Descubra o produto em destaque nesta postagem",
    "ja": "この投稿で紹介されている商品を発見する",
    "zh": "发现此帖中推荐的产品",
    "ar": "اكتشف المنتج المعروض في هذا المنشور",
    "hi": "इस पोस्ट में प्रमुख रूप से प्रदर्शित उत्पाद का खोज करें",
    "ma": "या पोस्टमध्ये विशेषत: उपस्थित उत्पाद शोधा",
    "tm": "இந்த பதிவில் காணப்படும் பொருளைக் கண்டறியவும்",
    "gu": "આ પોસ્ટમાં વિશેષાંકિત પ્રોડક્ટ શોધો",
    "sv": "Upptäck produkten som presenteras i detta inlägg",
    "dk": "Opdag produktet vist i dette indlæg",
    "no": "Oppdag produktet som er fremhevet i dette innlegget",
    "ir": "محصولی که در این پست نمایش داده شده را کشف کنید",
    "fi": "Löydä tämän viestin esittämä tuote",
    "tk": "Bu postda tanıtılan ürünü keşfedin",
    "pl": "Odkryj produkt przedstawiony w tym poście",
    "ru": "Откройте продукт, представленный в этом посте",
    "ro": "Descoperiți produsul prezentat în acest articol",
    "hu": "Fedezze fel a bejegyzésben bemutatott terméket",
    "cz": "Objevte produkt prezentovaný v tomto příspěvku",
    "he": "גלה את המוצר שמוצג בפוסט הזה",
    "sh": "Otkrijte proizvod predstavljen u ovom postu",
    "lu": "Entdeckt de Produkt dat an dësem Post markéiert ass",
    "la": "Inveni productum in hoc post",
    "li": "Atraskite šiame įraše paminėtą produktą",
    "bs": "Otkrijte proizvod predstavljen u ovom postu",
    "gk": "Ανακαλύψτε το προϊόν που παρουσιάζεται σε αυτήν τη θέση",
    "ua": "Дізнайтеся про продукт, який представлений у цьому дописі",
    "bu": "Открийте продукта, представен в този пост",
    "sl": "Odkrijte izdelek, predstavljen v tem prispevku",
    "hr": "Otkrijte proizvod predstavljen u ovom postu",
    "ct": "Descobreix el producte destacat en aquesta entrada",
    "is": "Upptæk það vara sem birtist í þessari færslu",
    "si": "Odkrijte izdelek, predstavljen v tem prispevku",
    "ko": "이 게시물에 특집된 제품을 발견하세요",
    "ee": "Avasta selles postituses esiletõstetud toode",
    "rs": "Откријте производ приказан у овом посту",
    "za": "Ontdek die produk wat in hierdie pos uitgelig word",
    "ceb": "Alamin ang produktong itinatampok sa post na ito",
    "id": "Temukan produk yang ditampilkan dalam posting ini",
    "jv": "Discover produk sing ditampilkan ing iki post",
    "km": "រកឃើញផលិតផលដែលបង្ហាញនៅក្នុងការប្រកួតនេះ",
    "th": "ค้นพบผลิตภัณฑ์ที่เด่นในโพสต์นี้",
    "mr": "इस पोस्टमध्ये विशेष: रूपांतरित केलेले उत्पाद शोधा",
    "ms": "Cari produk yang ditampilkan dalam pos ini",
    "my": "ဤပို့တွင် ပရိုဖိုင်ကို ရှာဖွေပါ",
    "tl": "Tuklasin ang produktong itinampok sa post na ito",
    "uk": "Дізнайтеся про продукт, який представлений у цьому дописі",
    "sr": "Откријте производ приказан у овом посту",
}

FeaturedProducts_dict = {
    "en": "Featured Products",
    "nl": "Uitgelichte Producten",
    "de": "Hervorgehobene Produkte",
    "fr": "Produits Vedettes",
    "es": "Productos Destacados",
    "it": "Prodotti in Primo Piano",
    "pt": "Produtos em Destaque",
    "ja": "注目の商品",
    "zh": "推荐产品",
    "ar": "منتجات مميزة",
    "hi": "विशेष रुप से प्रदर्शित उत्पाद",
    "ma": "विशेष रुप से प्रश्नहरू",
    "tm": "சிறந்த கேள்விகள்:",
    "gu": "વિશેષ રીતે પ્રદર્શનાત્મક ઉત્પાદો",
    "sv": "Utvalda produkter",
    "dk": "Fremhævede produkter",
    "no": "Utvalgte produkter",
    "ir": "محصولات برجسته (م-ب)",
    "fi": "Esittelyssä olevat tuotteet",
    "tk": "Öne Çıkan Ürünler",
    "pl": "Polecane produkty",
    "ru": "Рекомендуемые товары",
    "ro": "Produse recomandate",
    "hu": "Kiemelt termékek",
    "cz": "Doporučené produkty",
    "he": "מוצרים מומלצים",
    "sh": "Istaknuti proizvodi",
    "lu": "Erausgehiewen Produkter",
    "la": "Prodūcta destaqueta",
    "li": "Paryškinti produktai",
    "bs": "Istaknuti proizvodi",
    "gk": "Προτεινόμενα προϊόντα (Π-Π)",
    "ua": "Рекомендовані товари",
    "bu": "Препоръчани продукти",
    "sl": "Izpostavljeni izdelki",
    "hr": "Istaknuti proizvodi",
    "ct": "Productes destacats (P-D)",
    "is": "Sérvaldar vörur",
    "si": "Izpostavljeni izdelki",
    "ko": "추천 제품",
    "ee": "Esiletõstetud tooted (ET)",
    "rs": "Preporučeni proizvodi",
    "za": "Uitgeligte Produkte (UP)",
    "ceb": "Gipahinungod nga mga Produkto",
    "id": "Produk Unggulan",
    "jv": "Produk sing Ditampilkan",
    "km": "ផលិតផលពិសេស",
    "th": "สินค้าแนะนำ",
    "mr": "विशेष रूपेण प्रदर्शित केलेले उत्पाद",
    "ms": "Produk Terpilih",
    "my": "ရွေးချယ်ထားသောပစ္စည်းများ:",
    "tl": "Itinatampok na mga Produkto (ITM)",
    "uk": "Рекомендовані товари",
    "sr": "Istaknuti proizvodi",
}

dict_outboundLinksSection = {
    "en": "<h2>To deepen the subject</h2><p>Some sources, resources, and references:</p>",
    "ko": "<h2>주제를 깊이 파고들기</h2><p>일부 소스, 자료 및 참고 자료:</p>",
    "lt": "<h2>Gilinti temą</h2><p>Kai kurie šaltiniai, ištekliai ir nuorodos:</p>",
    "es": "<h2>Para profundizar en el tema</h2><p>Algunas fuentes, recursos y referencias:</p>",
    "ru": "<h2>Для углубления в тему</h2><p>Некоторые источники, ресурсы и ссылки:</p>",
    "lv": "<h2>Padziļināt tēmu</h2><p>Daži avoti, resursi un atsauces:</p>",
    "fr": "<h2>Pour approfondir le sujet</h2><p>Quelques sources, ressources et références:</p>",
    "ua": "<h2>Для заглиблення в тему</h2><p>Деякі джерела, ресурси та посилання:</p>",
    "hu": "<h2>A téma mélyítéséhez</h2><p>Néhány forrás, erőforrás és hivatkozás:</p>",
    "de": "<h2>Um das Thema zu vertiefen</h2><p>Einige Quellen, Ressourcen und Referenzen:</p>",
    "tr": "<h2>Konuyu derinleştirmek için</h2><p>Bazı kaynaklar, kaynaklar ve referanslar:</p>",
    "no": "<h2>For å fordype emnet</h2><p>Noen kilder, ressurser og referanser:</p>",
    "pt": "<h2>Para aprofundar o assunto</h2><p>Algumas fontes, recursos e referências:</p>",
    "za": "<h2>Vir die verdieping van die onderwerp</h2><p>Sommige bronne, hulpbronne en verwysings:</p>",
    "pl": "<h2>Aby pogłębić temat</h2><p>Kilka źródeł, zasobów i odnośników:</p>",
    "it": "<h2>Per approfondire l'argomento</h2><p>Alcune fonti, risorse e riferimenti:</p>",
    "id": "<h2>Untuk memperdalam topik</h2><p>Beberapa sumber, sumber daya, dan referensi:</p>",
    "ro": "<h2>Pentru a adânci subiectul</h2><p>Câteva surse, resurse și referințe:</p>",
    "nl": "<h2>Om het onderwerp te verdiepen</h2><p>Enkele bronnen, middelen en referenties:</p>",
    "ct": "<h2>Per a aprofundir el tema</h2><p>Algunes fonts, recursos i referències:</p>",
    "sk": "<h2>Pre hlbšie preskúmanie témy</h2><p>Niektoré zdroje, prostriedky a odkazy:</p>",
    "zh": "<h2>深入主题</h2><p>一些来源、资源和参考资料：</p>",
    "da": "<h2>For at uddybe emnet</h2><p>Nogle kilder, ressourcer og referencer:</p>",
    "fi": "<h2>Aiheen syventämiseksi</h2><p>Jotkut lähteet, resurssit ja viitteet:</p>",
    "ja": "<h2>テーマを深める</h2><p>いくつかのソース、リソース、および参照：</p>",
    "hr": "<h2>Za produbljivanje teme</h2><p>Neki izvori, resursi i reference:</p>",
    "sv": "<h2>För att fördjupa ämnet</h2><p>Några källor, resurser och referenser:</p>"
}
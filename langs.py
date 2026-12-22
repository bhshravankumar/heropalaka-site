"""langs.py – more languages (owner, 22 Dec 2026: "25 languages; only English and Hindi get words and phonetics, the others: letter tracing,
letter grid and small words to trace"). Letters are drawn with the phone's own font (nothing to download), and the child traces over them freely:
no stroke order is shown for these yet, so nothing wrong is taught. A native speaker should look at each list; mistakes get fixed as they are found.

Each language: key, url slug, name in its own script, English name, colour, dark colour, lang tag, font stack, vowels, consonants, small words.
Urdu, Kashmiri and Sindhi (written right to left) have no vowel/consonant split here: all their letters are one set.
Kashmiri words especially need a native speaker's check.
"""

LANGS = [
    ("ta", "tamil", "தமிழ்", "Tamil", "#D2504B", "#9A2F2B", "ta", '"Noto Sans Tamil","Tamil Sangam MN","Latha",sans-serif',
     "அ ஆ இ ஈ உ ஊ எ ஏ ஐ ஒ ஓ ஔ ஃ",
     "க ங ச ஞ ட ண த ந ப ம ய ர ல வ ழ ள ற ன",
     [("பால்", "🥛"), ("மீன்", "🐟"), ("பூ", "🌸"), ("மரம்", "🌳"), ("நாய்", "🐕"), ("பூனை", "🐈"), ("யானை", "🐘"), ("வீடு", "🏠"), ("மாம்பழம்", "🥭"), ("சூரியன்", "☀️")]),
    ("kn", "kannada", "ಕನ್ನಡ", "Kannada", "#C98A00", "#8A5E00", "kn", '"Noto Sans Kannada","Kannada Sangam MN","Tunga",sans-serif',
     "ಅ ಆ ಇ ಈ ಉ ಊ ಋ ಎ ಏ ಐ ಒ ಓ ಔ ಅಂ ಅಃ",
     "ಕ ಖ ಗ ಘ ಙ ಚ ಛ ಜ ಝ ಞ ಟ ಠ ಡ ಢ ಣ ತ ಥ ದ ಧ ನ ಪ ಫ ಬ ಭ ಮ ಯ ರ ಲ ವ ಶ ಷ ಸ ಹ ಳ",
     [("ಹಾಲು", "🥛"), ("ಮೀನು", "🐟"), ("ಹೂವು", "🌸"), ("ಮರ", "🌳"), ("ನಾಯಿ", "🐕"), ("ಬೆಕ್ಕು", "🐈"), ("ಆನೆ", "🐘"), ("ಮನೆ", "🏠"), ("ಮಾವು", "🥭"), ("ಸೂರ್ಯ", "☀️")]),
    ("ml", "malayalam", "മലയാളം", "Malayalam", "#2E9E6E", "#1D6B4A", "ml", '"Noto Sans Malayalam","Malayalam Sangam MN","Kartika",sans-serif',
     "അ ആ ഇ ഈ ഉ ഊ ഋ എ ഏ ഐ ഒ ഓ ഔ അം അഃ",
     "ക ഖ ഗ ഘ ങ ച ഛ ജ ഝ ഞ ട ഠ ഡ ഢ ണ ത ഥ ദ ധ ന പ ഫ ബ ഭ മ യ ര ല വ ശ ഷ സ ഹ ള ഴ റ",
     [("പാൽ", "🥛"), ("മീൻ", "🐟"), ("പൂവ്", "🌸"), ("മരം", "🌳"), ("നായ", "🐕"), ("പൂച്ച", "🐈"), ("ആന", "🐘"), ("വീട്", "🏠"), ("മാങ്ങ", "🥭"), ("സൂര്യൻ", "☀️")]),
    ("mr", "marathi", "मराठी", "Marathi", "#E5731C", "#A04C0C", "mr", '"Noto Sans Devanagari","Kohinoor Devanagari","Mangal",sans-serif',
     "अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अं अः",
     "क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह ळ क्ष ज्ञ",
     [("दूध", "🥛"), ("मासा", "🐟"), ("फूल", "🌸"), ("झाड", "🌳"), ("कुत्रा", "🐕"), ("मांजर", "🐈"), ("हत्ती", "🐘"), ("घर", "🏠"), ("आंबा", "🥭"), ("सूर्य", "☀️")]),
    ("bn", "bengali", "বাংলা", "Bengali", "#3F7FD0", "#285A9A", "bn", '"Noto Sans Bengali","Bangla Sangam MN","Vrinda",sans-serif',
     "অ আ ই ঈ উ ঊ ঋ এ ঐ ও ঔ",
     "ক খ গ ঘ ঙ চ ছ জ ঝ ঞ ট ঠ ড ঢ ণ ত থ দ ধ ন প ফ ব ভ ম য র ল শ ষ স হ ড় ঢ় য় ৎ ং ঃ ঁ",
     [("দুধ", "🥛"), ("মাছ", "🐟"), ("ফুল", "🌸"), ("গাছ", "🌳"), ("কুকুর", "🐕"), ("বিড়াল", "🐈"), ("হাতি", "🐘"), ("বাড়ি", "🏠"), ("আম", "🥭"), ("সূর্য", "☀️")]),
    ("gu", "gujarati", "ગુજરાતી", "Gujarati", "#7B5CC4", "#533A8F", "gu", '"Noto Sans Gujarati","Gujarati Sangam MN","Shruti",sans-serif',
     "અ આ ઇ ઈ ઉ ઊ ઋ એ ઐ ઓ ઔ અં અઃ",
     "ક ખ ગ ઘ ઙ ચ છ જ ઝ ઞ ટ ઠ ડ ઢ ણ ત થ દ ધ ન પ ફ બ ભ મ ય ર લ વ શ ષ સ હ ળ ક્ષ જ્ઞ",
     [("દૂધ", "🥛"), ("માછલી", "🐟"), ("ફૂલ", "🌸"), ("ઝાડ", "🌳"), ("કૂતરો", "🐕"), ("બિલાડી", "🐈"), ("હાથી", "🐘"), ("ઘર", "🏠"), ("કેરી", "🥭"), ("સૂરજ", "☀️")]),
    ("pa", "punjabi", "ਪੰਜਾਬੀ", "Punjabi", "#D9822B", "#97561A", "pa", '"Noto Sans Gurmukhi","Gurmukhi Sangam MN","Raavi",sans-serif',
     "ਅ ਆ ਇ ਈ ਉ ਊ ਏ ਐ ਓ ਔ",
     "ੳ ਅ ੲ ਸ ਹ ਕ ਖ ਗ ਘ ਙ ਚ ਛ ਜ ਝ ਞ ਟ ਠ ਡ ਢ ਣ ਤ ਥ ਦ ਧ ਨ ਪ ਫ ਬ ਭ ਮ ਯ ਰ ਲ ਵ ੜ",
     [("ਦੁੱਧ", "🥛"), ("ਮੱਛੀ", "🐟"), ("ਫੁੱਲ", "🌸"), ("ਰੁੱਖ", "🌳"), ("ਕੁੱਤਾ", "🐕"), ("ਬਿੱਲੀ", "🐈"), ("ਹਾਥੀ", "🐘"), ("ਘਰ", "🏠"), ("ਅੰਬ", "🥭"), ("ਸੂਰਜ", "☀️")]),
    ("or", "odia", "ଓଡ଼ିଆ", "Odia", "#C2457A", "#8A2A54", "or", '"Noto Sans Oriya","Noto Sans Odia","Oriya Sangam MN","Kalinga",sans-serif',
     "ଅ ଆ ଇ ଈ ଉ ଊ ଋ ଏ ଐ ଓ ଔ",
     "କ ଖ ଗ ଘ ଙ ଚ ଛ ଜ ଝ ଞ ଟ ଠ ଡ ଢ ଣ ତ ଥ ଦ ଧ ନ ପ ଫ ବ ଭ ମ ଯ ର ଲ ଳ ଶ ଷ ସ ହ କ୍ଷ ୟ",
     [("ଦୁଧ", "🥛"), ("ମାଛ", "🐟"), ("ଫୁଲ", "🌸"), ("ଗଛ", "🌳"), ("କୁକୁର", "🐕"), ("ବିରାଡ଼ି", "🐈"), ("ହାତୀ", "🐘"), ("ଘର", "🏠"), ("ଆମ୍ବ", "🥭"), ("ସୂର୍ଯ୍ୟ", "☀️")]),
    ("as", "assamese", "অসমীয়া", "Assamese", "#3A9AA8", "#236873", "as", '"Noto Sans Bengali","Bangla Sangam MN","Vrinda",sans-serif',
     "অ আ ই ঈ উ ঊ ঋ এ ঐ ও ঔ",
     "ক খ গ ঘ ঙ চ ছ জ ঝ ঞ ট ঠ ড ঢ ণ ত থ দ ধ ন প ফ ব ভ ম য ৰ ল ৱ শ ষ স হ ক্ষ ড় ঢ় য় ৎ ং ঃ ঁ",
     [("গাখীৰ", "🥛"), ("মাছ", "🐟"), ("ফুল", "🌸"), ("গছ", "🌳"), ("কুকুৰ", "🐕"), ("মেকুৰী", "🐈"), ("হাতী", "🐘"), ("ঘৰ", "🏠"), ("আম", "🥭"), ("বেলি", "☀️")]),
    ("ur", "urdu", "اردو", "Urdu", "#2F8F5B", "#1E623D", "ur", '"Noto Naskh Arabic","Noto Nastaliq Urdu","Geeza Pro",sans-serif',
     "",
     "ا ب پ ت ٹ ث ج چ ح خ د ڈ ذ ر ڑ ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن و ہ ھ ء ی ے",
     [("دودھ", "🥛"), ("مچھلی", "🐟"), ("پھول", "🌸"), ("درخت", "🌳"), ("کتا", "🐕"), ("بلی", "🐈"), ("ہاتھی", "🐘"), ("گھر", "🏠"), ("آم", "🥭"), ("سورج", "☀️")]),
    ("ne", "nepali", "नेपाली", "Nepali", "#C0392B", "#86261C", "ne", '"Noto Sans Devanagari","Kohinoor Devanagari","Mangal",sans-serif',
     "अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अं अः",
     "क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह क्ष त्र ज्ञ",
     [("दूध", "🥛"), ("माछा", "🐟"), ("फूल", "🌸"), ("रूख", "🌳"), ("कुकुर", "🐕"), ("बिरालो", "🐈"), ("हात्ती", "🐘"), ("घर", "🏠"), ("आँप", "🥭"), ("सूर्य", "☀️")]),
    ("sa", "sanskrit", "संस्कृतम्", "Sanskrit", "#B7791F", "#7E5212", "sa", '"Noto Sans Devanagari","Kohinoor Devanagari","Mangal",sans-serif',
     "अ आ इ ई उ ऊ ऋ ॠ ऌ ए ऐ ओ औ अं अः",
     "क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह क्ष त्र ज्ञ",
     [("दुग्धम्", "🥛"), ("मत्स्यः", "🐟"), ("पुष्पम्", "🌸"), ("वृक्षः", "🌳"), ("कुक्कुरः", "🐕"), ("मार्जारः", "🐈"), ("गजः", "🐘"), ("गृहम्", "🏠"), ("आम्रम्", "🥭"), ("सूर्यः", "☀️")]),
    ("kok", "konkani", "कोंकणी", "Konkani", "#1E88A8", "#125E75", "kok", '"Noto Sans Devanagari","Kohinoor Devanagari","Mangal",sans-serif',
     "अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अं अः",
     "क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह ळ क्ष ज्ञ",
     [("दूद", "🥛"), ("नुस्तें", "🐟"), ("फूल", "🌸"), ("झाड", "🌳"), ("सुणें", "🐕"), ("माजर", "🐈"), ("हत्ती", "🐘"), ("घर", "🏠"), ("आंबो", "🥭"), ("सूर्य", "☀️")]),
    ("si", "sinhala", "සිංහල", "Sinhala", "#8E3B8F", "#5F2560", "si", '"Noto Sans Sinhala","Sinhala Sangam MN","Iskoola Pota",sans-serif',
     "අ ආ ඇ ඈ ඉ ඊ උ ඌ එ ඒ ඓ ඔ ඕ ඖ",
     "ක ග ච ජ ට ඩ ණ ත ද න ප බ ම ය ර ල ව ස හ ළ ෆ",
     [("කිරි", "🥛"), ("මාළුවා", "🐟"), ("මල", "🌸"), ("ගස", "🌳"), ("බල්ලා", "🐕"), ("පූසා", "🐈"), ("අලියා", "🐘"), ("ගෙදර", "🏠"), ("අඹ", "🥭"), ("ඉර", "☀️")]),
    ("ks", "kashmiri", "کٲشُر", "Kashmiri", "#4E7D3A", "#335426", "ks", '"Noto Naskh Arabic","Noto Nastaliq Urdu","Geeza Pro",sans-serif',
     "",
     "ا ب پ ت ٹ ث ج چ ح خ د ڈ ذ ر ڑ ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن ں و ہ ھ ی ے",
     [("دود", "🥛"), ("گاڈ", "🐟"), ("پوش", "🌸"), ("کُل", "🌳"), ("ہوٗن", "🐕"), ("برور", "🐈"), ("ہوست", "🐘"), ("گَرٕ", "🏠"), ("امب", "🥭"), ("سِرٕ", "☀️")]),
    ("sd", "sindhi", "سنڌي", "Sindhi", "#A0522D", "#6E381E", "sd", '"Noto Naskh Arabic","Noto Nastaliq Urdu","Geeza Pro",sans-serif',
     "",
     "ا ب ٻ ڀ ت ٿ ٽ ٺ ث پ ج ڄ ڃ چ ڇ ح خ د ڌ ڏ ڊ ڍ ذ ر ڙ ز س ش ص ض ط ظ ع غ ف ڦ ق ڪ ک ڳ گ ڱ ل م ن ڻ و ه ء ي",
     [("کير", "🥛"), ("مڇي", "🐟"), ("گل", "🌸"), ("وڻ", "🌳"), ("ڪتو", "🐕"), ("ٻلي", "🐈"), ("هاٿي", "🐘"), ("گهر", "🏠"), ("انب", "🥭"), ("سج", "☀️")]),
]

# Hindi first words (owner: Hindi gets words with phonetics): English name in bank.py → Hindi, how to say it in English letters
HI_GROUPS = [
    ("जानवर", "Animals", "🐘", "animals", [
        ("Cow", "गाय", "gaay"), ("Elephant", "हाथी", "haathi"), ("Monkey", "बंदर", "bandar"), ("Horse", "घोड़ा", "ghoda"), ("Lion", "शेर", "sher"), ("Tiger", "बाघ", "baagh"),
        ("Bear", "भालू", "bhaalu"), ("Rabbit", "खरगोश", "khargosh"), ("Dog", "कुत्ता", "kutta"), ("Cat", "बिल्ली", "billi"), ("Goat", "बकरी", "bakri"), ("Sheep", "भेड़", "bhed"),
        ("Camel", "ऊँट", "oont"), ("Deer", "हिरन", "hiran"), ("Mouse", "चूहा", "chooha"), ("Frog", "मेंढक", "mendhak"), ("Turtle", "कछुआ", "kachhua"), ("Fox", "लोमड़ी", "lomdi"),
        ("Squirrel", "गिलहरी", "gilahri"), ("Fish", "मछली", "machhli"), ("Crab", "केकड़ा", "kekda")]),
    ("पक्षी और कीड़े", "Birds and bugs", "🦜", "birds", [
        ("Hen", "मुर्गी", "murgi"), ("Duck", "बत्तख", "battakh"), ("Parrot", "तोता", "tota"), ("Peacock", "मोर", "mor"), ("Owl", "उल्लू", "ullu"), ("Swan", "हंस", "hans"),
        ("Dove", "कबूतर", "kabootar"), ("Bird", "चिड़िया", "chidiya"), ("Butterfly", "तितली", "titli"), ("Bee", "मधुमक्खी", "madhumakkhi"), ("Ant", "चींटी", "cheenti"),
        ("Spider", "मकड़ी", "makdi"), ("Mosquito", "मच्छर", "machchhar")]),
    ("फल", "Fruits", "🍎", "fruits", [
        ("Apple", "सेब", "seb"), ("Banana", "केला", "kela"), ("Mango", "आम", "aam"), ("Grapes", "अंगूर", "angoor"), ("Watermelon", "तरबूज़", "tarbooz"), ("Orange", "संतरा", "santra"),
        ("Pineapple", "अनानास", "ananaas"), ("Lemon", "नींबू", "neembu"), ("Pear", "नाशपाती", "naashpaati"), ("Coconut", "नारियल", "naariyal"), ("Peach", "आड़ू", "aadoo")]),
    ("सब्ज़ियाँ", "Vegetables", "🥕", "veg", [
        ("Carrot", "गाजर", "gaajar"), ("Tomato", "टमाटर", "tamaatar"), ("Potato", "आलू", "aaloo"), ("Onion", "प्याज़", "pyaaz"), ("Brinjal", "बैंगन", "baingan"), ("Corn", "मक्का", "makka"),
        ("Cucumber", "खीरा", "kheera"), ("Chilli", "मिर्च", "mirch"), ("Garlic", "लहसुन", "lahsun"), ("Peanuts", "मूँगफली", "moongphali")]),
    ("खाना", "Food", "🍚", "food", [
        ("Rice", "चावल", "chaawal"), ("Milk", "दूध", "doodh"), ("Egg", "अंडा", "anda"), ("Honey", "शहद", "shahad"), ("Butter", "मक्खन", "makkhan"), ("Tea", "चाय", "chaay"),
        ("Water", "पानी", "paani"), ("Salt", "नमक", "namak"), ("Cake", "केक", "kek"), ("Ice cream", "आइसक्रीम", "aaiskreem")]),
    ("फूल और पेड़", "Flowers and trees", "🌸", "flowers", [
        ("Rose", "गुलाब", "gulaab"), ("Sunflower", "सूरजमुखी", "soorajmukhi"), ("Lotus", "कमल", "kamal"), ("Jasmine", "चमेली", "chameli"), ("Marigold", "गेंदा", "genda"),
        ("Tree", "पेड़", "ped"), ("Leaf", "पत्ता", "patta"), ("Mountain", "पहाड़", "pahaad")]),
    ("घर", "At home", "🏠", "home", [
        ("House", "घर", "ghar"), ("Chair", "कुर्सी", "kursi"), ("Door", "दरवाज़ा", "darwaaza"), ("Fan", "पंखा", "pankha"), ("Clock", "घड़ी", "ghadi"), ("Book", "किताब", "kitaab"),
        ("Key", "चाबी", "chaabi"), ("Lamp", "दीया", "diya"), ("Umbrella", "छाता", "chhaata"), ("Bucket", "बाल्टी", "baalti"), ("Broom", "झाड़ू", "jhaadu"), ("Soap", "साबुन", "saabun"),
        ("Bell", "घंटी", "ghanti"), ("Spoon", "चम्मच", "chammach"), ("Window", "खिड़की", "khidki"), ("Candle", "मोमबत्ती", "mombatti"), ("Basket", "टोकरी", "tokri"),
        ("Scissors", "कैंची", "kainchi")]),
    ("कपड़े और खिलौने", "Clothes and toys", "🧸", "toys", [
        ("Shirt", "कमीज़", "kameez"), ("Saree", "साड़ी", "saadi"), ("Shoe", "जूता", "joota"), ("Cap", "टोपी", "topi"), ("Glasses", "चश्मा", "chashma"), ("Crown", "मुकुट", "mukut"),
        ("Ring", "अंगूठी", "angoothi"), ("Ball", "गेंद", "gend"), ("Balloon", "गुब्बारा", "gubbaara"), ("Kite", "पतंग", "patang"), ("Doll", "गुड़िया", "gudiya")]),
    ("सवारी", "Going places", "🚌", "travel", [
        ("Car", "कार", "kaar"), ("Bus", "बस", "bas"), ("Train", "रेलगाड़ी", "relgaadi"), ("Cycle", "साइकिल", "saaikil"), ("Boat", "नाव", "naav"), ("Aeroplane", "हवाई जहाज़", "havaai jahaaz"),
        ("Ship", "जहाज़", "jahaaz"), ("Tractor", "ट्रैक्टर", "traiktar")]),
    ("आसमान", "Sky", "🌈", "sky", [
        ("Sun", "सूरज", "sooraj"), ("Moon", "चाँद", "chaand"), ("Star", "तारा", "taara"), ("Cloud", "बादल", "baadal"), ("Rain", "बारिश", "baarish"), ("Rainbow", "इंद्रधनुष", "indradhanush"),
        ("Fire", "आग", "aag")]),
]

import streamlit as st

st.set_page_config(
    page_title="Passover Seder — Marco, Toby, Calverley",
    page_icon="🍷",
    layout="wide",
)

# Hide Streamlit chrome so the HTML page fills the viewport
st.markdown(
    """
    <style>
    #MainMenu, header, footer, [data-testid="stToolbar"] { display: none !important; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    [data-testid="stAppViewContainer"] { padding: 0; }
    iframe { border: none !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Passover Seder Guide</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=IM+Fell+English:ital@0;1&family=Noto+Sans+Hebrew:wght@300;400;600&display=swap" rel="stylesheet">
<style>
  :root {
    --gold: #c9922a;
    --deep-gold: #8b5e0a;
    --cream: #fdf6e3;
    --parchment: #f5e6c0;
    --ink: #2c1a0e;
    --red: #8b1a1a;
    --shadow: rgba(44,26,14,0.18);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background: var(--ink);
    font-family: 'Cormorant Garamond', serif;
    color: var(--ink);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 0 0 60px;
  }

  .header {
    width: 100%;
    background: linear-gradient(160deg, #1a0a00 0%, #3a1800 60%, #2c1a0e 100%);
    text-align: center;
    padding: 48px 24px 36px;
    border-bottom: 3px solid var(--gold);
    position: relative;
    overflow: hidden;
  }
  .header::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(ellipse 80% 60% at 50% 30%, rgba(201,146,42,0.13) 0%, transparent 70%);
  }
  .header-star {
    font-size: 2.2rem;
    color: var(--gold);
    display: block;
    margin-bottom: 10px;
    letter-spacing: 0.3em;
  }
  .header h1 {
    font-family: 'IM Fell English', serif;
    font-size: clamp(2.2rem, 6vw, 3.8rem);
    color: var(--parchment);
    letter-spacing: 0.06em;
    line-height: 1.1;
  }
  .header-hebrew {
    font-family: 'Noto Sans Hebrew', sans-serif;
    font-size: clamp(1.3rem, 3vw, 2rem);
    color: var(--gold);
    margin-top: 10px;
    direction: rtl;
  }
  .header-sub {
    font-style: italic;
    color: #c4a96e;
    margin-top: 8px;
    font-size: 1.1rem;
  }
  .header-family {
    font-family: 'IM Fell English', serif;
    font-size: clamp(1.1rem, 3vw, 1.6rem);
    color: var(--parchment);
    letter-spacing: 0.12em;
    margin-top: 18px;
  }
  .header-date {
    color: #c4a96e;
    font-size: 1.05rem;
    margin-top: 4px;
  }
  .birthday-banner {
    display: inline-block;
    background: linear-gradient(135deg, rgba(201,146,42,0.18), rgba(139,94,10,0.28));
    border: 1px solid var(--gold);
    border-radius: 6px;
    padding: 8px 28px;
    margin-top: 14px;
    font-family: 'IM Fell English', serif;
    font-size: 1.3rem;
    color: var(--gold);
    letter-spacing: 0.04em;
  }

  .steps-nav {
    width: 100%;
    max-width: 860px;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 18px 16px 0;
    justify-content: center;
  }
  .step-dot {
    width: 32px; height: 32px;
    border-radius: 50%;
    border: 2px solid var(--gold);
    background: transparent;
    color: var(--gold);
    font-size: 0.75rem;
    font-family: 'Cormorant Garamond', serif;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    display: flex; align-items: center; justify-content: center;
  }
  .step-dot:hover, .step-dot.active {
    background: var(--gold);
    color: var(--ink);
  }
  .step-dot.completed {
    background: var(--deep-gold);
    border-color: var(--deep-gold);
    color: var(--parchment);
  }

  .card-wrap {
    width: 100%;
    max-width: 860px;
    padding: 24px 16px 0;
  }
  .card {
    background: var(--cream);
    border-radius: 3px;
    border: 1px solid #d4b870;
    box-shadow: 0 8px 40px var(--shadow), inset 0 0 60px rgba(245,230,192,0.4);
    overflow: hidden;
    position: relative;
  }
  .card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 5px;
    background: linear-gradient(90deg, var(--deep-gold), var(--gold), var(--deep-gold));
  }

  .card-header {
    background: linear-gradient(135deg, #3a1800 0%, #2c1a0e 100%);
    padding: 22px 28px 18px;
    display: flex;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
  }
  .step-num {
    font-family: 'IM Fell English', serif;
    font-size: 3rem;
    color: var(--gold);
    line-height: 1;
    min-width: 50px;
    text-align: center;
  }
  .step-titles { flex: 1; }
  .step-name-en {
    font-family: 'IM Fell English', serif;
    font-size: 1.7rem;
    color: var(--parchment);
    letter-spacing: 0.04em;
  }
  .step-name-he {
    font-family: 'Noto Sans Hebrew', sans-serif;
    color: var(--gold);
    font-size: 1.2rem;
    direction: rtl;
    margin-top: 2px;
  }
  .step-meaning {
    font-style: italic;
    color: #c4a96e;
    font-size: 0.95rem;
    margin-top: 2px;
  }

  .card-body { padding: 24px 28px 20px; }

  .section-label {
    font-family: 'IM Fell English', serif;
    font-size: 0.8rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--deep-gold);
    margin-bottom: 6px;
    margin-top: 20px;
  }
  .section-label:first-child { margin-top: 0; }

  .description {
    font-size: 1.08rem;
    line-height: 1.75;
    color: #3a200c;
  }

  .prayer-box {
    background: var(--parchment);
    border-left: 4px solid var(--gold);
    border-radius: 0 3px 3px 0;
    padding: 16px 18px;
    margin: 8px 0;
    position: relative;
  }
  .prayer-hebrew {
    font-family: 'Noto Sans Hebrew', sans-serif;
    font-size: 1.25rem;
    direction: rtl;
    line-height: 1.9;
    color: var(--ink);
    margin-bottom: 10px;
  }
  .prayer-transliteration {
    font-style: italic;
    color: #6b3e1a;
    font-size: 0.98rem;
    line-height: 1.7;
    margin-bottom: 8px;
  }
  .prayer-translation {
    font-size: 0.95rem;
    color: #5a3010;
    line-height: 1.65;
    border-top: 1px solid #d4b870;
    padding-top: 8px;
    margin-top: 8px;
  }

  .items-list {
    list-style: none;
    margin-top: 6px;
  }
  .items-list li {
    padding: 5px 0 5px 18px;
    position: relative;
    font-size: 1.02rem;
    color: #3a200c;
    border-bottom: 1px dotted #d4b870;
    line-height: 1.55;
  }
  .items-list li::before {
    content: '\2726';
    position: absolute;
    left: 0;
    color: var(--gold);
    font-size: 0.65rem;
    top: 8px;
  }
  .items-list li:last-child { border-bottom: none; }

  .btn-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    padding: 0 28px 24px;
    align-items: center;
  }
  .btn {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    border-radius: 2px;
    border: none;
    cursor: pointer;
    padding: 10px 22px;
    transition: all 0.18s;
    display: flex; align-items: center; gap: 7px;
  }
  .btn-speak {
    background: var(--gold);
    color: var(--ink);
  }
  .btn-speak:hover { background: var(--deep-gold); color: var(--parchment); }
  .btn-speak.speaking {
    background: var(--red);
    color: #fff;
    animation: pulse 1.2s infinite;
  }
  .btn-nav {
    background: transparent;
    border: 2px solid var(--gold);
    color: var(--gold);
  }
  .btn-nav:hover { background: var(--gold); color: var(--ink); }
  .btn-nav:disabled { opacity: 0.35; cursor: default; }

  .progress-text {
    margin-left: auto;
    font-size: 0.9rem;
    color: var(--deep-gold);
    font-style: italic;
  }

  @keyframes pulse {
    0%,100% { opacity: 1; }
    50% { opacity: 0.75; }
  }

  .plate-note {
    background: linear-gradient(135deg, #3a1800, #2c1a0e);
    border: 1px solid var(--gold);
    border-radius: 3px;
    padding: 14px 18px;
    margin-top: 14px;
    display: flex;
    gap: 12px;
    align-items: flex-start;
  }
  .plate-note .icon { font-size: 1.5rem; }
  .plate-note p { color: var(--parchment); font-size: 0.95rem; line-height: 1.6; }
  .plate-note strong { color: var(--gold); }

  footer {
    text-align: center;
    color: #7a5a2a;
    font-style: italic;
    padding: 30px 16px 0;
    font-size: 0.95rem;
  }

  @media (max-width: 520px) {
    .card-header { padding: 16px 16px 12px; }
    .card-body { padding: 16px 16px 12px; }
    .btn-row { padding: 0 16px 16px; }
    .step-num { font-size: 2.2rem; }
  }
</style>
</head>
<body>

<div class="header">
  <span class="header-star">✡ ✡ ✡</span>
  <h1>The Passover Seder</h1>
  <div class="header-hebrew">סֵדֶר פֶּסַח</div>
  <div class="header-sub">A step-by-step guide through the order of the night</div>
  <div class="header-family">Marco &bull; Toby &bull; Calverley</div>
  <div class="header-date">April 1, 2026</div>
  <div class="birthday-banner">🎂Happy Birthday Ophir! 🎂</div>
</div>

<div class="steps-nav" id="stepsNav"></div>

<div class="card-wrap">
  <div class="card" id="mainCard">
    <div class="card-header">
      <div class="step-num" id="stepNum">1</div>
      <div class="step-titles">
        <div class="step-name-en" id="stepNameEn">Kadesh</div>
        <div class="step-name-he" id="stepNameHe">קַדֵּשׁ</div>
        <div class="step-meaning" id="stepMeaning">Sanctification</div>
      </div>
    </div>
    <div class="card-body" id="cardBody"></div>
    <div class="btn-row">
      <button class="btn btn-speak" id="btnSpeak" onclick="toggleSpeak()">🔊 Hear Prayers Aloud</button>
      <button class="btn btn-nav" id="btnPrev" onclick="changeStep(-1)">← Previous</button>
      <button class="btn btn-nav" id="btnNext" onclick="changeStep(1)">Next →</button>
      <span class="progress-text" id="progressText">Step 1 of 15</span>
    </div>
  </div>
</div>

<footer>
  <p>חַג פֶּסַח שָׂמֵחַ — Chag Pesach Sameach — Happy Passover</p>
  <p style="margin-top:6px; font-size:0.85rem;">Click "Hear Prayers Aloud" to have the prayers and blessings spoken for you</p>
</footer>

<script>
const STEPS = [
  {
    num: 1,
    en: "Kadesh", he: "קַדֵּשׁ", meaning: "Sanctification",
    description: "The Seder begins with Kiddush — the blessing over wine. Everyone fills their first cup of wine (or grape juice). We recline to the left as we drink, symbolizing freedom. The Kiddush sanctifies the holiday and reminds us that this night is set apart from all others.",
    prayers: [
      {
        label: "Kiddush (on Shabbat, add the opening paragraph)",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, בּוֹרֵא פְּרִי הַגָּפֶן.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, borei p'ri ha-gafen.",
        translation: "Blessed are You, Lord our God, King of the universe, who creates the fruit of the vine.",
      },
      {
        label: "Shehecheyanu — Blessing of gratitude for reaching this season",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, שֶׁהֶחֱיָנוּ וְקִיְּמָנוּ וְהִגִּיעָנוּ לַזְּמַן הַזֶּה.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, shehecheyanu v'kiy'manu v'higianu laz'man hazeh.",
        translation: "Blessed are You, Lord our God, King of the universe, who has kept us alive, sustained us, and brought us to this season.",
      }
    ],
    note: "Drink the first cup of wine/grape juice while reclining to the left.",
  },
  {
    num: 2,
    en: "Urchatz", he: "וּרְחַץ", meaning: "Washing the hands",
    description: "Everyone washes their hands without reciting a blessing. This ritual washing prepares us to handle the karpas (vegetable) that comes next. In some traditions, only the leader washes here. It is a moment of intention — cleansing ourselves before the sacred work of telling the story.",
    prayers: [],
    note: "Wash hands silently — no blessing is said at this stage.",
    items: ["Pour water from a cup over each hand, right then left, three times each.", "Dry hands and return to the table."]
  },
  {
    num: 3,
    en: "Karpas", he: "כַּרְפַּס", meaning: "The Green Vegetable",
    description: "A piece of parsley, celery, or another vegetable is dipped in salt water and eaten. The green vegetable symbolizes the spring renewal and new life. The salt water represents the tears of the enslaved Israelites in Egypt. Together they remind us: even in suffering, life and hope persist.",
    prayers: [
      {
        label: "Blessing over the vegetable",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, בּוֹרֵא פְּרִי הָאֲדָמָה.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, borei p'ri ha-adamah.",
        translation: "Blessed are You, Lord our God, King of the universe, who creates the fruit of the earth.",
      }
    ],
    note: "Eat less than a kezayit (olive-sized portion) of karpas dipped in salt water.",
  },
  {
    num: 4,
    en: "Yachatz", he: "יַחַץ", meaning: "Breaking the Middle Matzah",
    description: "The leader takes the middle of the three matzot on the Seder plate and breaks it in two. The larger piece is set aside as the Afikoman — it will be hidden, and the children must find it later. The smaller piece is returned between the two whole matzot. This broken matzah symbolizes the bread of affliction and the brokenness of slavery.",
    prayers: [],
    note: "Hide the Afikoman! Children will search for it, and it must be found before the Seder can conclude.",
    items: ["Break the middle matzah.", "Wrap the larger half (Afikoman) in a napkin.", "Hide it — or let a child hide it!"]
  },
  {
    num: 5,
    en: "Maggid", he: "מַגִּיד", meaning: "The Telling",
    description: "This is the heart of the Seder — the telling of the Exodus story. We begin by lifting the matzot and reciting Ha Lachma Anya. Then the Four Questions (Ma Nishtana) are asked, traditionally by the youngest child. We then tell the story of the four types of children, recount the ten plagues, and sing Dayenu. We are commanded in every generation to see ourselves as if we personally left Egypt.",
    prayers: [
      {
        label: "Ha Lachma Anya — This is the Bread of Affliction",
        hebrew: "הָא לַחְמָא עַנְיָא דִּי אֲכָלוּ אַבְהָתָנָא בְּאַרְעָא דְמִצְרָיִם. כָּל דִּכְפִין יֵיתֵי וְיֵיכֹל, כָּל דִּצְרִיךְ יֵיתֵי וְיִפְסַח. הָשַּׁתָּא הָכָא, לְשָׁנָה הַבָּאָה בְּאַרְעָא דְיִשְׂרָאֵל. הָשַּׁתָּא עַבְדֵי, לְשָׁנָה הַבָּאָה בְּנֵי חוֹרִין.",
        translit: "Ha lachma anya di achalu avhatana b'ara d'Mitzrayim. Kol dichfin yeitei v'yeichol, kol ditzrich yeitei v'yifsach. Hashata hacha, l'shana haba'a b'ar'a d'Yisrael. Hashata avdei, l'shana haba'a b'nei chorin.",
        translation: "This is the bread of affliction that our ancestors ate in the land of Egypt. All who are hungry, let them come and eat. All who are in need, let them come and celebrate Passover with us. Now we are here; next year may we be in the Land of Israel. Now we are enslaved; next year may we be free.",
      },
      {
        label: "Bivhilu Yatzanu MiMitzrayim — Why We Eat Matzah",
        hebrew: "מַצָּה זוֹ שֶׁאָנוּ אוֹכְלִים, עַל שׁוּם מָה? עַל שׁוּם שֶׁלֹּא הִסְפִּיק בְּצֵקָם שֶׁל אֲבוֹתֵינוּ לְהַחְמִיץ, עַד שֶׁנִּגְלָה עֲלֵיהֶם מֶלֶךְ מַלְכֵי הַמְּלָכִים, הַקָּדוֹשׁ בָּרוּךְ הוּא, וּגְאָלָם. שֶׁנֶּאֱמַר: וַיֹּאפוּ אֶת הַבָּצֵק אֲשֶׁר הוֹצִיאוּ מִמִּצְרַיִם עֻגֹת מַצּוֹת, כִּי לֹא חָמֵץ, כִּי גֹרְשׁוּ מִמִּצְרַיִם וְלֹא יָכְלוּ לְהִתְמַהְמֵהַּ, וְגַם צֵדָה לֹא עָשׂוּ לָהֶם.",
        translit: "Matzah zo she'anu ochlin, al shum mah? Al shum shelo hispik b'tzeikam shel avoteinu l'hachamitz, ad sheniglah aleihem Melech malchei ham'lachim, HaKadosh Baruch Hu, ug'alam. Shene'emar: vayofu et habatzek asher hotzi'u miMitzrayim ugot matzot, ki lo chametz, ki gor'shu miMitzrayim v'lo yach'lu l'hitmahmei'ah, v'gam tzeidah lo asu lahem.",
        translation: "This matzah that we eat — what is the reason? Because the dough of our ancestors did not have time to rise before the King of kings, the Holy One, Blessed be He, revealed Himself to them and redeemed them. As it is said: They baked the dough they had brought out of Egypt into unleavened cakes, for it had not risen, because they were driven out of Egypt and could not delay, nor had they prepared provisions for themselves.",
      },
      {
        label: "Ma Nishtana — The Four Questions (asked by the youngest)",
        hebrew: "מַה נִּשְׁתַּנָּה הַלַּיְלָה הַזֶּה מִכָּל הַלֵּילוֹת?\nשֶׁבְּכָל הַלֵּילוֹת אָנוּ אוֹכְלִין חָמֵץ וּמַצָּה. הַלַּיְלָה הַזֶּה כֻּלּוֹ מַצָּה.\nשֶׁבְּכָל הַלֵּילוֹת אָנוּ אוֹכְלִין שְׁאָר יְרָקוֹת. הַלַּיְלָה הַזֶּה מָרוֹר.\nשֶׁבְּכָל הַלֵּילוֹת אֵין אָנוּ מַטְבִּילִין אֲפִילוּ פַּעַם אֶחָת. הַלַּיְלָה הַזֶּה שְׁתֵּי פְעָמִים.\nשֶׁבְּכָל הַלֵּילוֹת אָנוּ אוֹכְלִין בֵּין יוֹשְׁבִין וּבֵין מְסֻבִּין. הַלַּיְלָה הַזֶּה כֻּלָּנוּ מְסֻבִּין.",
        translit: "Mah nishtanah halailah hazeh mikol haleilot?\nSheb'chol haleilot anu ochlin chametz u'matzah. Halailah hazeh kulo matzah.\nSheb'chol haleilot anu ochlin sh'ar y'rakot. Halailah hazeh maror.\nSheb'chol haleilot ein anu matbilin afilu pa'am echat. Halailah hazeh sh'tei f'amim.\nSheb'chol haleilot anu ochlin bein yoshvin uvein m'subin. Halailah hazeh kulanu m'subin.",
        translation: "Why is this night different from all other nights?\n1. On all other nights we eat bread or matzah; tonight only matzah.\n2. On all other nights we eat all vegetables; tonight we eat bitter herbs.\n3. On all other nights we do not dip even once; tonight we dip twice.\n4. On all other nights we eat sitting or reclining; tonight we all recline.",
      },
      {
        label: "Avadim Hayinu — We Were Slaves",
        hebrew: "עֲבָדִים הָיִינוּ לְפַרְעֹה בְּמִצְרָיִם, וַיּוֹצִיאֵנוּ יְיָ אֱלֹהֵינוּ מִשָּׁם בְּיָד חֲזָקָה וּבִזְרוֹעַ נְטוּיָה. וְאִלּוּ לֹא הוֹצִיא הַקָּדוֹשׁ בָּרוּךְ הוּא אֶת אֲבוֹתֵינוּ מִמִּצְרַיִם, הֲרֵי אָנוּ וּבָנֵינוּ וּבְנֵי בָנֵינוּ מְשֻׁעְבָּדִים הָיִינוּ לְפַרְעֹה בְּמִצְרָיִם.",
        translit: "Avadim hayinu l'Pharoh b'Mitzrayim, vayotzi'einu Adonai Eloheinu misham b'yad chazakah uvizro'a netuyah. V'ilu lo hotzi HaKadosh Baruch Hu et avoteinu miMitzrayim, harei anu uvaneinu uv'nei vaneinu m'shubadim hayinu l'Pharoh b'Mitzrayim.",
        translation: "We were slaves to Pharaoh in Egypt, and the Lord our God brought us out from there with a mighty hand and an outstretched arm. Had the Holy One, Blessed be He, not brought our ancestors out of Egypt, then we and our children and our children's children would still be enslaved to Pharaoh in Egypt.",
      },
      {
        label: "The Ten Plagues — spill a drop of wine for each",
        hebrew: "דָּם. צְפַרְדֵּעַ. כִּנִּים. עָרוֹב. דֶּבֶר.\nשְׁחִין. בָּרָד. אַרְבֶּה. חֹשֶׁךְ. מַכַּת בְּכוֹרוֹת.",
        translit: "Dam. Tz'fardeia. Kinim. Arov. Dever.\nSh'chin. Barad. Arbeh. Choshech. Makat B'chorot.",
        translation: "Blood. Frogs. Lice. Wild Beasts. Pestilence.\nBoils. Hail. Locusts. Darkness. Slaying of the Firstborn.",
      },
      {
        label: "Dayenu — It would have been enough (sing each verse!)",
        hebrew: "אִלּוּ הוֹצִיאָנוּ מִמִּצְרַיִם — דַּיֵּנוּ!\nאִלּוּ נָתַן לָנוּ אֶת הַשַּׁבָּת — דַּיֵּנוּ!\nאִלּוּ נָתַן לָנוּ אֶת הַתּוֹרָה — דַּיֵּנוּ!\nאִלּוּ הִכְנִיסָנוּ לְאֶרֶץ יִשְׂרָאֵל — דַּיֵּנוּ!",
        translit: "Ilu hotzi'anu miMitzrayim — Dayenu!\nIlu natan lanu et haShabbat — Dayenu!\nIlu natan lanu et haTorah — Dayenu!\nIlu hichnisanu l'Eretz Yisrael — Dayenu!",
        translation: "If He had only taken us out of Egypt — it would have been enough!\nIf He had only given us the Shabbat — it would have been enough!\nIf He had only given us the Torah — it would have been enough!\nIf He had only brought us into the Land of Israel — it would have been enough!",
      }
    ],
    note: "Pour the second cup of wine. After Maggid is complete, drink the second cup while reclining.",
  },
  {
    num: 6,
    en: "Rachtzah", he: "רָחְצָה", meaning: "Washing the hands (with blessing)",
    description: "Everyone washes their hands again — this time with the full blessing — in preparation for the meal. This is the traditional handwashing done before eating bread. On Passover, matzah takes the place of bread, so we wash here before eating matzah.",
    prayers: [
      {
        label: "Al Netilat Yadayim — Blessing for handwashing",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, אֲשֶׁר קִדְּשָׁנוּ בְּמִצְוֹתָיו וְצִוָּנוּ עַל נְטִילַת יָדָיִם.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, asher kid'shanu b'mitzvotav v'tzivanu al netilat yadayim.",
        translation: "Blessed are You, Lord our God, King of the universe, who has sanctified us with His commandments and commanded us concerning the washing of hands.",
      }
    ],
    note: "After washing, do not speak until after eating the matzah.",
  },
  {
    num: 7,
    en: "Motzi", he: "מוֹצִיא", meaning: "Blessing over bread",
    description: "The leader lifts all three matzot (two whole + one broken) and recites the traditional blessing over bread/grain. This is the standard HaMotzi blessing said before every bread meal, now applied to matzah.",
    prayers: [
      {
        label: "HaMotzi — Blessing over matzah (as bread)",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, הַמּוֹצִיא לֶחֶם מִן הָאָרֶץ.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, hamotzi lechem min ha-aretz.",
        translation: "Blessed are You, Lord our God, King of the universe, who brings forth bread from the earth.",
      }
    ],
    note: "Hold all three matzot when reciting this blessing.",
  },
  {
    num: 8,
    en: "Matzah", he: "מַצָּה", meaning: "Eating the Matzah",
    description: "The bottom matzah is set down, and the leader recites a special blessing for the mitzvah of eating matzah. Then pieces of matzah are distributed and eaten while reclining to the left. Matzah is the unleavened bread the Israelites baked in haste when they left Egypt — there was no time for the dough to rise.",
    prayers: [
      {
        label: "Al Achilat Matzah — Blessing for eating matzah",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, אֲשֶׁר קִדְּשָׁנוּ בְּמִצְוֹתָיו וְצִוָּנוּ עַל אֲכִילַת מַצָּה.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, asher kid'shanu b'mitzvotav v'tzivanu al achilat matzah.",
        translation: "Blessed are You, Lord our God, King of the universe, who has sanctified us with His commandments and commanded us concerning the eating of matzah.",
      }
    ],
    note: "Eat a kezayit (about half a piece of matzah) while reclining to the left.",
  },
  {
    num: 9,
    en: "Maror", he: "מָרוֹר", meaning: "Bitter Herbs",
    description: "We eat the bitter herbs — typically freshly grated horseradish or romaine lettuce — to taste the bitterness of slavery. As we eat, we feel in our bodies what our ancestors felt in their souls. There is no reclining here; slaves did not recline.",
    prayers: [
      {
        label: "Al Achilat Maror — Blessing for eating bitter herbs",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, אֲשֶׁר קִדְּשָׁנוּ בְּמִצְוֹתָיו וְצִוָּנוּ עַל אֲכִילַת מָרוֹר.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, asher kid'shanu b'mitzvotav v'tzivanu al achilat maror.",
        translation: "Blessed are You, Lord our God, King of the universe, who has sanctified us with His commandments and commanded us concerning the eating of bitter herbs.",
      }
    ],
    note: "Dip the maror into charoset, but shake off most of it before eating.",
  },
  {
    num: 10,
    en: "Koreich", he: "כּוֹרֵךְ", meaning: "The Hillel Sandwich",
    description: "We make a sandwich of matzah, bitter herbs, and charoset — following the practice of the great Sage Hillel, who combined all three Seder symbols together as one. This is the world's oldest recorded sandwich! Some say the charoset represents the mortar the slaves used to build Pharaoh's cities.",
    prayers: [],
    note: "No blessing needed. Eat this sandwich while reclining to the left, in memory of Hillel.",
    items: [
      "Take two pieces of the bottom matzah.",
      "Place bitter herbs and charoset between them.",
      "Eat while reclining, recalling: 'In memory of the Temple, according to the custom of Hillel.'"
    ]
  },
  {
    num: 11,
    en: "Shulchan Oreich", he: "שֻׁלְחָן עוֹרֵךְ", meaning: "The Festive Meal",
    description: "The Seder meal is served! This is the joyful centerpiece of the evening. Traditional foods often include matzah ball soup, brisket, chicken, and side dishes. The meal is eaten in a relaxed and festive atmosphere. Don't forget — no chametz (leavened bread) at any point during Passover.",
    prayers: [],
    note: "Enjoy the meal! The Seder continues afterward — save room for the Afikoman.",
    items: [
      "The meal traditionally begins with hard-boiled eggs dipped in salt water.",
      "Common dishes: matzah ball soup, brisket or roast chicken, tzimmes, potato kugel.",
      "No chametz (leavened food) permitted."
    ]
  },
  {
    num: 12,
    en: "Tzafun", he: "צָפוּן", meaning: "The Hidden (Afikoman)",
    description: "After the meal, it is time to find the Afikoman — the piece of matzah hidden earlier. Children search for it and, once found, 'ransom' it back to the adults in exchange for a prize or promise. The Afikoman must be eaten as the last taste of the night. No food may be eaten after it — we go to sleep with the taste of matzah in our mouths.",
    prayers: [],
    note: "Everyone eats a piece of the Afikoman while reclining. This is the last food of the Seder.",
    items: [
      "Find (or ransom) the Afikoman.",
      "Distribute a piece to everyone at the table.",
      "Eat it while reclining — this is the final food of the Seder."
    ]
  },
  {
    num: 13,
    en: "Bareich", he: "בָּרֵךְ", meaning: "Grace After Meals",
    description: "We fill the third cup of wine and recite Birkat HaMazon — the grace after meals. We also open the door for Elijah the Prophet, pouring a special cup for him. According to tradition, Elijah visits every Seder on Passover night, a herald of the final redemption. We sing Eliyahu HaNavi.",
    prayers: [
      {
        label: "Short Birkat HaMazon opener",
        hebrew: "בָּרוּךְ אַתָּה יְיָ, הַזָּן אֶת הַכֹּל.",
        translit: "Baruch Atah Adonai, hazan et hakol.",
        translation: "Blessed are You, Lord, who nourishes all.",
      },
      {
        label: "Blessing over the third cup of wine",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, בּוֹרֵא פְּרִי הַגָּפֶן.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, borei p'ri ha-gafen.",
        translation: "Blessed are You, Lord our God, King of the universe, who creates the fruit of the vine.",
      },
      {
        label: "Eliyahu HaNavi — Song for Elijah",
        hebrew: "אֵלִיָּהוּ הַנָּבִיא, אֵלִיָּהוּ הַתִּשְׁבִּי,\nאֵלִיָּהוּ, אֵלִיָּהוּ, אֵלִיָּהוּ הַגִּלְעָדִי.\nבִּמְהֵרָה בְיָמֵינוּ יָבוֹא אֵלֵינוּ,\nעִם מָשִׁיחַ בֶּן דָּוִד.",
        translit: "Eliyahu hanavi, Eliyahu hatishbi,\nEliyahu, Eliyahu, Eliyahu hagiladi.\nBimheirah v'yameinu yavo eileinu,\nim Mashiach ben David.",
        translation: "Elijah the prophet, Elijah the Tishbite,\nElijah, Elijah, Elijah the Gileadite.\nMay he come to us soon, in our days,\nwith the Messiah, son of David.",
      }
    ],
    note: "Open the door for Elijah, sing Eliyahu HaNavi, then close the door. Drink the third cup of wine.",
  },
  {
    num: 14,
    en: "Hallel", he: "הַלֵּל", meaning: "Psalms of Praise",
    description: "We fill the fourth cup of wine and recite the remaining Psalms of Hallel (Psalms 115–118). These are songs of praise and gratitude to God for the miracles of the Exodus. We then sing traditional Passover songs including Chad Gadya and Echad Mi Yodea. The fourth cup is drunk at the conclusion of Hallel.",
    prayers: [
      {
        label: "Psalm 118 — Hodu l'Adonai ki tov",
        hebrew: "הוֹדוּ לַיְיָ כִּי טוֹב, כִּי לְעוֹלָם חַסְדּוֹ.\nיֹאמַר נָא יִשְׂרָאֵל, כִּי לְעוֹלָם חַסְדּוֹ.",
        translit: "Hodu l'Adonai ki tov, ki l'olam chasdo.\nYomar na Yisrael, ki l'olam chasdo.",
        translation: "Give thanks to the Lord, for He is good; His love endures forever.\nLet Israel now say: His love endures forever.",
      },
      {
        label: "Blessing over the fourth cup of wine",
        hebrew: "בָּרוּךְ אַתָּה יְיָ אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם, בּוֹרֵא פְּרִי הַגָּפֶן.",
        translit: "Baruch Atah Adonai, Eloheinu Melech ha-olam, borei p'ri ha-gafen.",
        translation: "Blessed are You, Lord our God, King of the universe, who creates the fruit of the vine.",
      },
      {
        label: "Echad Mi Yodea — Who Knows One? (sing together!)",
        hebrew: "אֶחָד מִי יוֹדֵעַ? אֶחָד אֲנִי יוֹדֵעַ: אֶחָד אֱלֹהֵינוּ שֶׁבַּשָּׁמַיִם וּבָאָרֶץ.\nשְׁנַיִם מִי יוֹדֵעַ? שְׁנֵי לֻחוֹת הַבְּרִית.\nשְׁלֹשָׁה מִי יוֹדֵעַ? שְׁלֹשָׁה אָבוֹת.\nאַרְבַּע מִי יוֹדֵעַ? אַרְבַּע אִמָּהוֹת.\nחֲמִשָּׁה מִי יוֹדֵעַ? חֲמִשָּׁה חוּמְשֵׁי תוֹרָה.\nשִׁשָּׁה מִי יוֹדֵעַ? שִׁשָּׁה סִדְרֵי מִשְׁנָה.\nשִׁבְעָה מִי יוֹדֵעַ? שִׁבְעָה יְמֵי שַׁבָּתָא.\nשְׁמוֹנָה מִי יוֹדֵעַ? שְׁמוֹנָה יְמֵי מִילָה.\nתִּשְׁעָה מִי יוֹדֵעַ? תִּשְׁעָה יַרְחֵי לֵידָה.\nעֲשָׂרָה מִי יוֹדֵעַ? עֲשָׂרָה דִבְּרַיָּא.\nאַחַד עָשָׂר מִי יוֹדֵעַ? אַחַד עָשָׂר כּוֹכְבַיָּא.\nשְׁנֵים עָשָׂר מִי יוֹדֵעַ? שְׁנֵים עָשָׂר שִׁבְטַיָּא.\nשְׁלֹשָׁה עָשָׂר מִי יוֹדֵעַ? שְׁלֹשָׁה עָשָׂר מִדַּיָּא.",
        translit: "Echad mi yodea? Echad ani yodea: Echad Eloheinu shebashamayim u-va'aretz.\nSh'nayim mi yodea? Sh'nei luchot hab'rit.\nSh'loshah mi yodea? Sh'loshah avot.\nArba mi yodea? Arba imahot.\nChamishah mi yodea? Chamishah chum'shei Torah.\nShishah mi yodea? Shishah sidrei Mishnah.\nShiv'ah mi yodea? Shiv'ah y'mei Shabata.\nSh'monah mi yodea? Sh'monah y'mei milah.\nTish'ah mi yodea? Tish'ah yar'chei leidah.\nAsarah mi yodea? Asarah dib'raya.\nAchad asar mi yodea? Achad asar kochvaya.\nSh'neim asar mi yodea? Sh'neim asar shiv'taya.\nSh'loshah asar mi yodea? Sh'loshah asar midaya.",
        translation: "Who knows one? One is our God in heaven and on earth.\nWho knows two? Two tablets of the covenant.\nWho knows three? Three patriarchs.\nWho knows four? Four matriarchs.\nWho knows five? Five books of the Torah.\nWho knows six? Six orders of the Mishnah.\nWho knows seven? Seven days of the week.\nWho knows eight? Eight days until circumcision.\nWho knows nine? Nine months of pregnancy.\nWho knows ten? Ten Commandments.\nWho knows eleven? Eleven stars in Joseph's dream.\nWho knows twelve? Twelve tribes of Israel.\nWho knows thirteen? Thirteen attributes of God.",
      },
      {
        label: "Chad Gadya — One Little Goat (the grand finale!)",
        hebrew: "חַד גַּדְיָא, חַד גַּדְיָא, דְּזַבִּין אַבָּא בִּתְרֵי זוּזֵי.\nוְאָתָא שׁוּנְרָא וְאָכְלָה לְגַדְיָא.\nוְאָתָא כַלְבָּא וְנָשַׁךְ לְשׁוּנְרָא.\nוְאָתָא חוּטְרָא וְהִכָּה לְכַלְבָּא.\nוְאָתָא נוּרָא וְשָׂרַף לְחוּטְרָא.\nוְאָתָא מַיָּא וְכָבָה לְנוּרָא.\nוְאָתָא תוֹרָא וְשָׁתָה לְמַיָּא.\nוְאָתָא הַשּׁוֹחֵט וְשָׁחַט לְתוֹרָא.\nוְאָתָא מַלְאַךְ הַמָּוֶת וְשָׁחַט לְשׁוֹחֵט.\nוְאָתָא הַקָּדוֹשׁ בָּרוּךְ הוּא וְשָׁחַט לְמַלְאַךְ הַמָּוֶת.",
        translit: "Chad gadya, chad gadya, d'zabin aba bit'rei zuzei.\nV'ata shunra v'achl'ah l'gadya.\nV'ata chalba v'nashach l'shunra.\nV'ata chutra v'hikah l'chalba.\nV'ata nura v'saraf l'chutra.\nV'ata maya v'chavah l'nura.\nV'ata tora v'shatah l'maya.\nV'ata hashochet v'shachat l'tora.\nV'ata mal'ach hamavet v'shachat l'shochet.\nV'ata HaKadosh Baruch Hu v'shachat l'mal'ach hamavet.",
        translation: "One little goat, one little goat, that father bought for two zuzim.\nThen came a cat and ate the goat.\nThen came a dog and bit the cat.\nThen came a stick and beat the dog.\nThen came fire and burned the stick.\nThen came water and extinguished the fire.\nThen came an ox and drank the water.\nThen came the slaughterer and slaughtered the ox.\nThen came the Angel of Death and slew the slaughterer.\nThen came the Holy One, Blessed be He, and slew the Angel of Death.",
      }
    ],
    note: "Drink the fourth and final cup of wine while reclining.",
  },
  {
    num: 15,
    en: "Nirtzah", he: "נִרְצָה", meaning: "Acceptance & Conclusion",
    description: "The Seder concludes with Nirtzah — we express our hope that this service has been accepted. We sing L'Shanah Haba'ah b'Yerushalayim — 'Next Year in Jerusalem!' — a declaration of hope for redemption and return. The Seder is complete. The story has been told. We have moved from slavery to freedom, from darkness to light.",
    prayers: [
      {
        label: "L'Shanah Haba'ah — Closing declaration",
        hebrew: "לְשָׁנָה הַבָּאָה בִּירוּשָׁלַיִם!",
        translit: "L'shanah haba'ah biYerushalayim!",
        translation: "Next year in Jerusalem!",
      },
      {
        label: "Chasal Siddur Pesach — The Seder is complete",
        hebrew: "חֲסַל סִדּוּר פֶּסַח כְּהִלְכָתוֹ, כְּכָל מִשְׁפָּטוֹ וְחֻקָּתוֹ.\nכַּאֲשֶׁר זָכִינוּ לְסַדֵּר אוֹתוֹ, כֵּן נִזְכֶּה לַעֲשׂוֹתוֹ.",
        translit: "Chasal siddur Pesach k'hilchato, k'chol mishpato v'chukato.\nKa'asher zachinu l'sadder oto, kein nizkeh la'asoto.",
        translation: "The Passover Seder is now complete, according to its laws and customs.\nAs we were privileged to arrange it, so may we merit to observe it.",
      }
    ],
    note: "The Seder is complete! Continue singing Passover songs as long as you like. Chag Sameach! 🎉",
  },
];

let currentStep = 0;
let utterance = null;
let speaking = false;

function buildStepsNav() {
  const nav = document.getElementById('stepsNav');
  STEPS.forEach((s, i) => {
    const btn = document.createElement('button');
    btn.className = 'step-dot';
    btn.textContent = i + 1;
    btn.title = s.en;
    btn.onclick = () => goTo(i);
    btn.id = 'dot-' + i;
    nav.appendChild(btn);
  });
}

function goTo(index) {
  if (index > currentStep) {
    for (let i = currentStep; i < index; i++) {
      const d = document.getElementById('dot-' + i);
      if (d) { d.classList.remove('active'); d.classList.add('completed'); }
    }
  }
  stopSpeaking();
  currentStep = index;
  renderStep();
}

function renderStep() {
  const s = STEPS[currentStep];
  document.getElementById('stepNum').textContent = s.num;
  document.getElementById('stepNameEn').textContent = s.en;
  document.getElementById('stepNameHe').textContent = s.he;
  document.getElementById('stepMeaning').textContent = s.meaning;
  document.getElementById('progressText').textContent = 'Step ' + s.num + ' of 15';

  document.getElementById('btnPrev').disabled = currentStep === 0;
  document.getElementById('btnNext').disabled = currentStep === STEPS.length - 1;
  document.getElementById('btnNext').textContent = currentStep === STEPS.length - 1 ? '\u2713 Complete' : 'Next \u2192';

  document.querySelectorAll('.step-dot').forEach((d, i) => {
    d.classList.remove('active', 'completed');
    if (i < currentStep) d.classList.add('completed');
    else if (i === currentStep) d.classList.add('active');
  });

  const body = document.getElementById('cardBody');
  let html = '';

  html += '<div class="section-label">What to do</div>';
  html += '<p class="description">' + s.description + '</p>';

  if (s.items && s.items.length) {
    html += '<div class="section-label" style="margin-top:16px">Steps</div>';
    html += '<ul class="items-list">';
    s.items.forEach(item => { html += '<li>' + item + '</li>'; });
    html += '</ul>';
  }

  if (s.prayers.length > 0) {
    html += '<div class="section-label" style="margin-top:18px">Blessings & Prayers</div>';
    s.prayers.forEach(p => {
      html += '<div class="prayer-box">';
      if (p.label) html += '<div style="font-size:0.82rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--deep-gold);margin-bottom:8px;font-weight:600;">' + p.label + '</div>';
      html += '<div class="prayer-hebrew">' + p.hebrew.replace(/\n/g,'<br>') + '</div>';
      html += '<div class="prayer-transliteration">' + p.translit.replace(/\n/g,'<br>') + '</div>';
      html += '<div class="prayer-translation">' + p.translation.replace(/\n/g,'<br>') + '</div>';
      html += '</div>';
    });
  }

  if (s.note) {
    html += '<div class="plate-note" style="margin-top:16px;">' +
      '<span class="icon">\uD83D\uDCDC</span>' +
      '<p><strong>Remember:</strong> ' + s.note + '</p>' +
    '</div>';
  }

  body.innerHTML = html;

  // scroll to top of the iframe
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function changeStep(dir) {
  const next = currentStep + dir;
  if (next >= 0 && next < STEPS.length) goTo(next);
}

function buildSpeakText() {
  const s = STEPS[currentStep];
  let text = 'Step ' + s.num + ': ' + s.en + '. Meaning: ' + s.meaning + '. ' + s.description;
  if (s.items && s.items.length) {
    text += ' Steps: ' + s.items.join('. ');
  }
  if (s.prayers.length > 0) {
    s.prayers.forEach(p => {
      text += ' Blessing: ' + p.label + '. Transliteration: ' + p.translit.replace(/\n/g, '. ') + '. Translation: ' + p.translation.replace(/\n/g, '. ') + '. ';
    });
  }
  if (s.note) text += ' Note: ' + s.note;
  return text;
}

function toggleSpeak() {
  if (speaking) { stopSpeaking(); } else { startSpeaking(); }
}

function startSpeaking() {
  if (!window.speechSynthesis) { alert('Sorry, your browser does not support text-to-speech.'); return; }
  const text = buildSpeakText();
  utterance = new SpeechSynthesisUtterance(text);
  utterance.rate = 0.9;
  utterance.pitch = 1.0;
  utterance.onend = () => { speaking = false; updateBtn(); };
  utterance.onerror = () => { speaking = false; updateBtn(); };
  window.speechSynthesis.speak(utterance);
  speaking = true;
  updateBtn();
}

function stopSpeaking() {
  if (window.speechSynthesis) window.speechSynthesis.cancel();
  speaking = false;
  updateBtn();
}

function updateBtn() {
  const btn = document.getElementById('btnSpeak');
  if (speaking) {
    btn.textContent = '\u23F9 Stop Reading';
    btn.classList.add('speaking');
  } else {
    btn.textContent = '\uD83D\uDD0A Hear Prayers Aloud';
    btn.classList.remove('speaking');
  }
}

buildStepsNav();
renderStep();
</script>
</body>
</html>'''

st.components.v1.html(HTML_PAGE, height=1200, scrolling=True)

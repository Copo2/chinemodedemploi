# English articles. Same markers as content_fr.py ([[GUIDE]] renders nothing in English for now).

ARTICLES = [
dict(path="/en/pay-in-china/", group=1, img="streetfood", short="Paying in China with Alipay",
title="How to Pay in China as a Tourist (2027): Alipay & WeChat Pay",
h1="Paying in China: Alipay and WeChat Pay for tourists",
desc="How to pay in China as a foreigner: set up Alipay with your Visa or Mastercard, fees and limits, paying for the metro and taxis, and what to do if a payment fails.",
lead="In China almost everything is paid by scanning a QR code with your phone: restaurants, the metro, street food stalls. Since 2023 Alipay and WeChat Pay accept foreign bank cards, and setup takes about 15 minutes at home before you leave.",
related=["/en/internet-china-esim-vpn/", "/en/china-visa-free/", "/en/china-train/"],
body="""
<h2 id="how">How people pay in China today</h2>
<p>Mobile payments have replaced cash and cards. Most shops have a QR code on the counter: you scan it, type the amount, done. In bigger shops it's the other way round: you show your payment code and the cashier scans it.</p>
<p>Visa and Mastercard work in big hotels and some malls, but rarely elsewhere, and many small vendors no longer keep change. <strong>Without a payment app you will struggle from day one.</strong></p>
[[IMG hotpot|Chongqing hotpot: in restaurants too, you pay with your phone]]
<h2 id="setup">Set up Alipay with your bank card</h2>
<ol>
<li>Download <strong>Alipay</strong> (the blue app) from the App Store or Google Play.</li>
<li>Sign up with your home phone number and the SMS code.</li>
<li>Add your Visa or Mastercard under "Bank cards". Your bank may ask for 3D Secure approval.</li>
<li>Verify your identity with a photo of your passport (sometimes a selfie). It can take minutes to a few hours.</li>
<li>Do a small test purchase on arrival, like a bottle of water.</li>
</ol>
<div class="box"><p><strong>Tip:</strong> tell your bank you are travelling to China and make sure foreign and online payments are enabled. It is the most common reason for declined payments.</p></div>
<h2 id="wechat">What about WeChat Pay?</h2>
<p>WeChat is the messaging app everyone uses in China, and it includes a wallet. Link your card the same way: it is a useful backup if Alipay fails, and handy to chat with hotels and guides.</p>
[[IMG hutong|A Beijing hutong: even small shops take QR code payments]]
<h2 id="fees">Fees and limits</h2>
<p>Historically Alipay charged nothing on payments under ¥200 (about $28) and around 3% above that, and your bank may add its own foreign transaction fee. Conditions change, so check the confirmation screen: fees are shown before you pay. Per-transaction and yearly limits are well above what a tourist needs.</p>
<h2 id="daily">Everyday payments</h2>
<ul>
<li><strong>Metro and buses:</strong> search "Transport" in Alipay to get the city's transit QR code.</li>
<li><strong>Taxis:</strong> book Didi inside Alipay; payment is automatic.</li>
<li><strong>Restaurants:</strong> often you scan the QR code on the table, order on your phone and pay there.</li>
<li><strong>Bike sharing:</strong> scan the bike with Alipay to unlock it.</li>
</ul>
<h2 id="fail">If a payment fails</h2>
<ul>
<li>Check your data connection: the app needs internet to create the code. That's why an <a href="/en/china-esim/">eSIM</a> matters.</li>
<li>Try another card from a different bank.</li>
<li>Switch to WeChat Pay.</li>
<li>Pay cash: withdraw yuan at a major bank ATM (Bank of China, ICBC).</li>
</ul>
[[HOLAFLY]]
""",
faq=[("Can I pay in dollars or euros in China?", "No. Everything is paid in yuan (RMB). Alipay and WeChat Pay convert from your card automatically."),
     ("Do I still need cash in China?", "Very little, but keep 300 to 500 yuan as a backup in case your phone dies or a small shop refuses foreign cards.")]),

dict(path="/en/internet-china-esim-vpn/", group=1, img="metro", short="Internet in China: eSIM or VPN",
title="Internet in China (2027): eSIM vs VPN for Google & WhatsApp",
h1="Internet in China: eSIM or VPN?",
desc="Google, WhatsApp and Instagram are blocked in China. Travel eSIM, VPN or Chinese SIM: what actually works, how much data you need and how to set it up before you fly.",
lead="Google, Gmail, WhatsApp, Instagram, YouTube and most Western services are blocked in China. To keep your phone useful you need a solution ready before you leave. The easiest one is a travel eSIM.",
related=["/en/china-esim/", "/en/pay-in-china/", "/en/china-visa-free/"],
body="""
<h2 id="blocked">What is blocked</h2>
<p>The "Great Firewall" blocks Google (Maps, Gmail, Search), WhatsApp, Instagram, Facebook, YouTube, X, most foreign news sites and many AI tools. Apple Maps, iMessage, Outlook and all Chinese apps work fine.</p>
[[IMG bund|The Bund in Shanghai: to post the view on Instagram you need an eSIM or a VPN]]
<h2 id="esim">The easy option: a travel eSIM</h2>
<p>A foreign eSIM (Holafly, Airalo, Nomad…) routes your data through an operator outside China, so <strong>Google, WhatsApp and Instagram work without a VPN</strong>.</p>
<ul>
<li>Check your phone supports eSIM (most iPhones since the XS and recent Androids).</li>
<li>Buy it a few days before you leave and install it at home over Wi-Fi.</li>
<li>Turn it on when you land, with data roaming enabled.</li>
</ul>
<p><strong>How much data?</strong> 10 to 20 GB for two weeks covers maps, apps, messages and photos.</p>
<div class="box"><p><strong>Which one?</strong> For a first trip I recommend <strong>Holafly</strong>: unlimited data plans (no counting GB), two-minute QR code setup and 24/7 support.</p></div>
[[HOLAFLY]]
<h2 id="vpn">What about a VPN?</h2>
<p>A VPN mostly matters on <strong>Wi-Fi</strong> (hotels, cafés), where you are on the Chinese network and everything is blocked. Install it before you go: VPN websites are blocked in China. The one I used while living in China was <strong>LetsVPN</strong>, downloaded from its official site.</p>
<div class="box warn"><p>Free VPNs almost never work in China, and even good ones drop sometimes. Use the eSIM as your base and the VPN as backup.</p></div>
[[IMG traininside|On Chinese high-speed trains, mobile data works most of the way]]
<h2 id="compare">Comparison</h2>
<table><tr><th>Option</th><th>Google / WhatsApp</th><th>Ease</th><th>Best for</th></tr>
<tr><td>Travel eSIM</td><td>Yes, no VPN needed</td><td>Very easy</td><td>Everyone, first trip</td></tr>
<tr><td>VPN</td><td>Yes, can drop</td><td>Medium</td><td>Backup on Wi-Fi</td></tr>
<tr><td>Chinese SIM</td><td>No (unless VPN)</td><td>Buy locally with passport</td><td>Long stays</td></tr>
<tr><td>Home plan roaming</td><td>Yes</td><td>Nothing to do</td><td>Check prices, often expensive</td></tr></table>
""",
faq=[("Does WhatsApp work in China?", "Not on Chinese networks or Wi-Fi. It works with a foreign eSIM or a VPN."),
     ("Is using a VPN in China legal for tourists?", "Unapproved VPNs are officially banned, but in practice tourists using them are not targeted. A foreign eSIM avoids the question.")]),

dict(path="/en/china-esim/", group=1, img="traininside", short="Best eSIM for China",
title="Best eSIM for China (2027): Google & WhatsApp Without a VPN",
h1="China eSIM: which one to pick and how to set it up",
desc="A travel eSIM lets you use Google, WhatsApp and Instagram in China without a VPN. Which one to choose, how much data you need, step-by-step setup and mistakes to avoid.",
lead="If you prepare only one thing before China, make it internet. Without data there is no Alipay, no Didi, no translator, no maps. The easiest fix is a travel eSIM you install at home before you fly.",
related=["/en/internet-china-esim-vpn/", "/en/pay-in-china/", "/en/china-visa-free/"],
body="""
<h2 id="why">Why a foreign eSIM changes everything in China</h2>
<p>On a Chinese SIM or hotel Wi-Fi you are on the Chinese network, where Google, WhatsApp, Instagram, Gmail and YouTube are blocked. A travel eSIM routes your data through an operator outside China, so <strong>your usual apps work without a VPN</strong>, and Chinese apps (Alipay, Didi, Amap) work too.</p>
<p>Your home SIM stays in the phone, so you still get bank text messages to confirm payments.</p>
[[IMG metro|Shanghai metro: with an eSIM, Google Maps and your apps work everywhere]]
<h2 id="which">My pick: Holafly</h2>
<ul>
<li><strong>Unlimited data:</strong> no counting GB while you live on maps, Alipay, Didi and photo translation all day.</li>
<li><strong>Easy setup:</strong> a QR code by email, scanned at home over Wi-Fi.</li>
<li><strong>24/7 chat support</strong> if something doesn't work when you land.</li>
</ul>
[[HOLAFLY]]
<div class="box"><p><strong>Disclosure:</strong> this is an affiliate link. If you buy through it the site earns a commission at no extra cost to you, which keeps the site free.</p></div>
<h2 id="setup">Setting it up step by step</h2>
<ol>
<li><strong>Check your phone supports eSIM</strong>: iPhone XS or newer, most recent Androids, and not carrier-locked.</li>
<li><strong>Buy it 2–3 days before you leave.</strong> Plans usually start at first connection in the destination.</li>
<li><strong>Install it at home over Wi-Fi</strong> by scanning the QR code. Never delete it afterwards.</li>
<li><strong>When you land</strong>: set the eSIM as your data line and turn on data roaming for it.</li>
</ol>
<div class="box warn"><p><strong>Classic mistake:</strong> waiting until you are in China to buy one. Without data you can't buy it. Do it before you fly.</p></div>
[[IMG bund|The Bund, Shanghai]]
<h2 id="data">How much data?</h2>
<p>On a capped plan, 10–20 GB covers two weeks of maps, apps, messages and photos. If you post stories or watch videos, unlimited saves you the stress.</p>
<h2 id="vpn">Do I still need a VPN?</h2>
<p>Not on mobile data with the eSIM. A VPN helps on <strong>Wi-Fi</strong> (hotels, cafés). More in <a href="/en/internet-china-esim-vpn/">internet in China: eSIM or VPN</a>.</p>
""",
faq=[("Does an eSIM really work in China without a VPN?", "Yes. A foreign travel eSIM routes data outside China, so Google, WhatsApp and Instagram work on mobile data without a VPN."),
     ("Will I get a Chinese phone number?", "No, travel eSIMs are data only. Alipay, Didi and Trip.com work with your home number."),
     ("Is my phone compatible?", "iPhone XS and newer and most recent Androids, if not carrier-locked. Dial *#06#: if an EID number shows, your phone supports eSIM.")]),

dict(path="/en/china-visa-free/", group=1, img="bund", short="China visa-free entry",
title="China Visa-Free Entry 2027: 30 Days & 240-Hour Transit",
h1="Do you need a visa for China in 2027?",
desc="Many nationalities can now visit China visa-free for up to 30 days, extended to the end of 2028. Who qualifies, the conditions, the 240-hour transit option and when you still need a visa.",
lead="China has opened up: citizens of many countries, including most of Europe, can now visit visa-free for up to 30 days, and the scheme was extended to 31 December 2028. Others can use the 240-hour visa-free transit.",
related=["/en/pay-in-china/", "/en/internet-china-esim-vpn/", "/en/china-itinerary-2-weeks/"],
body="""
<h2 id="who">Who can enter without a visa</h2>
<p>Citizens of France, Germany, Spain, Italy, the Netherlands, Belgium, Switzerland, Ireland and many other countries can enter mainland China <strong>visa-free for up to 30 days</strong> for tourism, business, family visits or transit. The list keeps growing: check the Chinese embassy website in your country for the current list.</p>
<div class="box warn"><p><strong>Always check before you travel:</strong> rules change. The reference is the Chinese embassy in your country and your government's travel advice.</p></div>
[[IMG forbidden|The Forbidden City, Beijing]]
<h2 id="conditions">Conditions</h2>
<ul>
<li>Ordinary passport valid for at least 6 months, with blank pages.</li>
<li>Stay of up to 30 days.</li>
<li>Purpose: tourism, business, visits, exchanges or transit. <strong>Not</strong> work, study or journalism.</li>
<li>You may be asked for your onward ticket and first hotel booking.</li>
</ul>
<h2 id="transit">240-hour visa-free transit</h2>
<p>If your country is not on the 30-day list (for example the United States), you can use the visa-free transit of up to 240 hours (10 days): you must arrive from one country and leave to a <strong>third country</strong> (not a round trip), and stay within the permitted regions.</p>
[[IMG jinshanling|The Great Wall at Jinshanling]]
<h2 id="visa">When you still need a visa</h2>
<ul><li>Stays over 30 days.</li><li>Work, internships, study.</li><li>Journalism.</li><li>Tibet also requires a special permit arranged by an agency.</li></ul>
<h2 id="next">The visa is the easy part</h2>
<p>The real challenge is arriving without a way to pay and without internet. Sort out <a href="/en/pay-in-china/">Alipay</a> and <a href="/en/china-esim/">an eSIM</a> before you fly.</p>
[[HOLAFLY]]
""",
faq=[("Can Americans visit China without a visa?", "Not under the 30-day scheme at the time of writing, but they can use the 240-hour visa-free transit when travelling on to a third country."),
     ("Does visa-free entry cover Tibet?", "No. Tibet requires a special permit arranged through an approved agency.")]),

dict(path="/en/china-train/", group=2, img="train", short="Taking the train in China",
title="China High-Speed Train Guide for Foreigners (2027)",
h1="Taking the train in China: booking and boarding",
desc="How to book a train in China as a foreigner with Trip.com or 12306, when tickets go on sale, train codes and classes, and getting through the station with your passport.",
lead="China has the world's largest high-speed rail network: fast, punctual, clean and cheap. Beijing to Shanghai takes about 4.5 hours. For travellers it often beats flying.",
related=["/en/china-itinerary-2-weeks/", "/en/pay-in-china/", "/en/china-off-the-beaten-path/"],
body="""
<h2 id="book">Where to book</h2>
<ul><li><strong>Trip.com</strong>: in English, pay by card, customer service. Small service fee, easiest for a first trip.</li>
<li><strong>12306</strong>: the official railway app, in English. No fees, but registering a foreign passport needs verification.</li></ul>
[[TRIP_TRAIN]]
<h2 id="when">When to book</h2>
<p>Tickets go on sale about <strong>15 days ahead</strong>. Book as soon as they open for popular routes and Chinese holidays (Golden Week in early October, Chinese New Year).</p>
<h2 id="codes">Train codes and classes</h2>
<table><tr><th>Letter</th><th>Type</th><th>Speed</th></tr>
<tr><td>G</td><td>High-speed</td><td>Up to 350 km/h</td></tr><tr><td>D</td><td>Fast</td><td>About 250 km/h</td></tr>
<tr><td>Z, T, K</td><td>Classic, often overnight</td><td>Slow, cheap, sleeper berths</td></tr></table>
<p>Classes: second class (perfectly fine), first class (more space), business (lie-flat, pricey).</p>
<h2 id="station">At the station</h2>
<ul><li><strong>Your passport is your ticket.</strong></li>
<li>Arrive <strong>45 minutes early</strong>: airport-style security and huge stations.</li>
<li>Find your gate number on the boards; boarding closes a few minutes before departure.</li>
<li>Many cities have several stations (Shanghai Hongqiao, Shanghai, Shanghai South…): check yours.</li></ul>
[[IMG traininside|On board a Chinese high-speed train: free hot water, bring a cup]]
""",
faq=[("Can I buy train tickets at the station?", "Yes, at the ticket office with your passport, but popular trains often sell out. Book online."),
     ("Is the train cheaper than flying in China?", "Often, especially in second class, and stations are central. Beyond 6 to 7 hours, flying becomes more practical.")]),

dict(path="/en/china-itinerary-2-weeks/", group=2, img="jinshanling", short="2-week China itinerary",
title="2-Week China Itinerary for First-Timers (by Train)",
h1="Two weeks in China: a first-timer itinerary",
desc="A 12 to 14-day China itinerary for a first trip: Beijing, Xi'an, Chengdu or Guilin, Shanghai. Stops, trains between cities and alternatives.",
lead="Two weeks is the right length for a first trip to China: enough to see the classics without rushing. Here is the most logical route by train, with two variations.",
related=["/en/china-train/", "/en/china-off-the-beaten-path/", "/en/china-visa-free/"],
body="""
<h2 id="classic">The classic 14-day route</h2>
<table><tr><th>Days</th><th>Stop</th><th>Highlights</th></tr>
<tr><td>1–4</td><td>Beijing</td><td>Forbidden City, Temple of Heaven, hutongs, Great Wall (Mutianyu or Jinshanling rather than Badaling)</td></tr>
<tr><td>5–6</td><td>Xi'an</td><td>Terracotta Army, cycling the city walls, Muslim Quarter</td></tr>
<tr><td>7–9</td><td>Chengdu</td><td>Panda base (early morning), teahouses, hotpot, Leshan day trip</td></tr>
<tr><td>10–11</td><td>Hangzhou or Suzhou</td><td>West Lake, classical gardens</td></tr>
<tr><td>12–14</td><td>Shanghai</td><td>The Bund, Former French Concession, Yu Garden, a water town</td></tr></table>
[[IMG jinshanling|The Great Wall at Jinshanling, far quieter than Badaling]]
[[IMG terracotta|The Terracotta Army in Xi'an]]
<h2 id="trains">Getting between stops</h2>
<ul><li>Beijing → Xi'an: high-speed train, about 4.5 to 6 h.</li><li>Xi'an → Chengdu: about 3.5 to 4 h.</li>
<li>Chengdu → Shanghai/Hangzhou: fly (about 3 h).</li><li>Hangzhou → Shanghai: about 1 h.</li></ul>
[[TRIP_TRAIN]]
[[IMG guilin|The Li River between Guilin and Yangshuo]]
<h2 id="nature">Nature variation: the South</h2>
<p>Swap Xi'an and Chengdu for <strong>Guilin and Yangshuo</strong> (Li River, Longji rice terraces) and <strong>Yunnan</strong> (Dali, Lijiang and the much quieter village of Shaxi).</p>
<div class="box"><p><strong>Avoid Chinese holidays:</strong> Golden Week (1–7 October) and Chinese New Year mean packed sights, sold-out trains and doubled hotel prices.</p></div>
""",
faq=[("Is two weeks enough for China?", "For a first trip, yes: Beijing, Xi'an, Chengdu or Guilin, and Shanghai."),
     ("Do I need a tour agency?", "No. With trains, Alipay and Trip.com, China is very doable independently.")]),

dict(path="/en/china-off-the-beaten-path/", group=2, img="tagong", short="China off the beaten path",
title="China Off the Beaten Path: 10 Places Without the Crowds",
h1="China off the beaten path: 10 places without the crowds",
desc="Shaxi instead of Lijiang, Jinshanling instead of Badaling, Xingping instead of Yangshuo: 10 quieter alternatives to China's overcrowded sights.",
lead="China's famous sights can draw tens of thousands of visitors a day. For each crowded classic there is a quieter alternative that is just as beautiful. These are my favourites.",
related=["/en/china-itinerary-2-weeks/", "/en/china-train/", "/en/pay-in-china/"],
body="""
<h2 id="alternatives">6 alternatives to crowded sights</h2>
<h3>Jinshanling instead of Badaling (Great Wall)</h3><p>About 2.5 hours from Beijing, with watchtowers as far as you can see and few people on weekdays.</p>
<h3>Shaxi instead of Lijiang (Yunnan)</h3><p>An old Tea Horse Road stop with a market square and wooden theatre. Lijiang has become a theme park; Shaxi is still a village.</p>
[[IMG shaxi|Shaxi, a preserved village in Yunnan]]
<h3>Xingping instead of Yangshuo (Guangxi)</h3><p>The landscape on the 20-yuan note, on the Li River, with hikes between karst peaks.</p>
<h3>Sanqingshan instead of Huangshan (Jiangxi)</h3><p>Granite peaks and cliffside walkways, with far fewer visitors.</p>
<h3>Xitang instead of Zhouzhuang (near Shanghai)</h3><p>A water town with covered galleries along the canals. Go on a weekday evening when the lanterns light up.</p>
<h3>Quanzhou instead of Xiamen (Fujian)</h3><p>A UNESCO-listed former Maritime Silk Road port with temples and an ancient mosque, and very few foreign tourists.</p>
<h2 id="gems">4 gems for the adventurous</h2>
<h3>Danba (Sichuan)</h3><p>Tibetan villages with ancient stone towers clinging to the mountains.</p>
<h3>Tagong (Sichuan)</h3><p>High grasslands, a monastery and snow peaks. Mind the altitude (about 3,700 m).</p>
[[IMG tagong|Jinlong monastery near Tagong]]
<h3>Langmusi (Gansu–Sichuan)</h3><p>A village with two Tibetan monasteries and hikes in gorges and meadows.</p>
<h3>Kaiping diaolou (Guangdong)</h3><p>UNESCO-listed fortified tower houses mixing Chinese and Western styles.</p>
""",
faq=[("Can I reach these places without speaking Chinese?", "Yes, with Amap, Didi, a translator app and Trip.com bookings. Western Sichuan takes more time: mountain roads are long.")]),
]

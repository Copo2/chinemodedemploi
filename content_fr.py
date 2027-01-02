# Articles FR. Balises spéciales : [[GUIDE]] encart guide, [[TRIP_TRAIN]] / [[TRIP_HOTEL]] / [[TRIP_HOME]] boutons Trip.com,
# [[IMG fichier|légende]] photo créditée. Chaque <h2> doit avoir un id (sommaire auto).

ARTICLES = [
# ---------------------------------------------------------------- PAYER
dict(path="/payer-en-chine/", en="/en/pay-in-china/", group=1, img="streetfood", short="Payer en Chine avec Alipay",
title="Payer en Chine en 2027 : Alipay et WeChat Pay pour touristes",
h1="Payer en Chine : Alipay et WeChat Pay, le mode d'emploi",
desc="Comment payer en Chine quand on est touriste : installer Alipay avec ta carte Visa ou Mastercard, frais, plafonds, et quoi faire si le paiement ne passe pas.",
lead="En Chine, presque tout se paie en scannant un QR code avec son téléphone : le resto, le métro, le vendeur de brochettes. Bonne nouvelle : depuis 2023, Alipay et WeChat Pay acceptent les cartes bancaires étrangères. Tout se règle en 15 minutes, chez toi, avant de partir.",
related=["/internet-chine-esim-vpn/", "/applis-chine/", "/budget-voyage-chine/"],
body="""
<h2 id="comment">Comment on paie en Chine aujourd'hui</h2>
<p>Les paiements mobiles ont remplacé les espèces et la carte. Dans la plupart des commerces, il y a un QR code collé au comptoir : tu le scannes avec ton appli, tu tapes le montant, c'est payé. Dans les commerces plus grands, c'est l'inverse : tu montres ton QR code et le caissier le scanne.</p>
<p>Ta carte Visa ou Mastercard passe dans les grands hôtels, certains centres commerciaux et les boutiques de luxe, mais rarement ailleurs. Et beaucoup de petits commerçants n'ont plus de monnaie. <strong>Sans appli de paiement, tu vas galérer dès le premier jour.</strong></p>

[[IMG hotpot|Hotpot à Chongqing : au restaurant aussi, tout se paie avec le téléphone]]
<h2 id="installer">Installer Alipay avec ta carte bancaire</h2>
<p>Alipay est le plus simple pour un touriste. À faire en France, quand tu reçois encore les SMS de ta banque :</p>
<ol>
<li>Télécharge <strong>Alipay</strong> (l'appli bleue, sur l'App Store ou Google Play).</li>
<li>Inscris-toi avec ton numéro de téléphone français (+33). Tu reçois un code par SMS.</li>
<li>Va dans « Bank cards » et ajoute ta carte Visa ou Mastercard. Ta banque peut demander une validation 3D Secure.</li>
<li>Vérifie ton identité : photo de ton passeport, parfois un selfie. La validation prend de quelques minutes à quelques heures.</li>
<li>Fais un test sur place avec un petit achat (une bouteille d'eau) pour vérifier que tout marche.</li>
</ol>
<div class="box"><p><strong>Astuce :</strong> préviens ta banque que tu pars en Chine et vérifie que les paiements à l'étranger et en ligne sont activés. C'est la première cause de refus.</p></div>

<h2 id="wechat">Et WeChat Pay ?</h2>
<p>WeChat est la messagerie que tout le monde utilise en Chine, et elle a aussi un portefeuille (WeChat Pay). Tu peux y lier ta carte de la même façon. C'est utile comme solution de secours si Alipay bloque, et pour discuter avec ton hôtel ou ton guide. Mais pour payer, Alipay suffit dans 95 % des cas.</p>

[[IMG hutong|Un hutong de Pékin : même chez les petits commerçants, on scanne un QR code]]
<h2 id="frais">Frais et plafonds</h2>
<p>Les paiements avec une carte étrangère peuvent avoir des frais : historiquement, Alipay ne prenait rien sous 200 ¥ (environ 25 €) et environ 3 % au-delà. Ta banque peut aussi ajouter ses propres frais de change. Les conditions évoluent, donc regarde l'écran de confirmation avant de payer : les frais y sont indiqués.</p>
<p>Il y a aussi des plafonds par transaction et par an, largement suffisants pour un voyage touristique.</p>
<table><tr><th>Moyen</th><th>Où ça marche</th><th>Mon avis</th></tr>
<tr><td>Alipay + carte</td><td>Partout ou presque : restos, métro, taxis, boutiques</td><td>Indispensable</td></tr>
<tr><td>WeChat Pay + carte</td><td>Partout aussi</td><td>Bon plan B</td></tr>
<tr><td>Carte Visa/Mastercard</td><td>Grands hôtels, grandes enseignes</td><td>Pas fiable seule</td></tr>
<tr><td>Espèces (yuans)</td><td>Acceptées légalement, mais monnaie rare</td><td>Garde 300 à 500 ¥ en secours</td></tr></table>

<h2 id="quotidien">Payer au quotidien avec Alipay</h2>
<ul>
<li><strong>Métro et bus :</strong> dans Alipay, cherche « Transport » pour générer un QR code de transport de la ville. Tu le passes au portique.</li>
<li><strong>Taxis et VTC :</strong> commande Didi directement dans Alipay (mini-programme), le paiement est automatique.</li>
<li><strong>Restaurants :</strong> souvent, tu scannes le QR code de la table, tu commandes depuis ton téléphone et tu paies directement.</li>
<li><strong>Vélos en libre-service :</strong> scanne le vélo avec Alipay, il se déverrouille.</li>
</ul>
[[GUIDE]]
<h2 id="probleme">Si le paiement ne passe pas</h2>
<ul>
<li>Vérifie que tu as bien internet : l'appli doit se connecter pour générer le QR code. D'où l'intérêt d'une <a href="/esim-chine/">eSIM</a>.</li>
<li>Essaie une autre carte (garde une deuxième carte d'une autre banque).</li>
<li>Bascule sur WeChat Pay.</li>
<li>Paie en espèces : retire des yuans dans un distributeur de grande banque (Bank of China, ICBC) qui accepte les cartes étrangères.</li>
</ul>
[[HOLAFLY]]
""",
faq=[("Peut-on payer en euros en Chine ?", "Non. Tout se paie en yuans (¥, aussi appelés RMB). Alipay et WeChat Pay convertissent automatiquement depuis ta carte en euros."),
     ("Alipay marche-t-il avec une carte Revolut ou une néobanque ?", "En général oui, tant que c'est une carte Visa ou Mastercard. Garde une deuxième carte d'une autre banque en secours."),
     ("Faut-il encore des espèces en Chine ?", "Très peu, mais garde 300 à 500 yuans en secours, pour une panne de téléphone ou un petit commerce qui refuse les cartes étrangères.")]),

# ---------------------------------------------------------------- INTERNET
dict(path="/internet-chine-esim-vpn/", en="/en/internet-china-esim-vpn/", group=1, img="metro", short="Internet en Chine : eSIM ou VPN",
title="Internet en Chine : eSIM ou VPN pour Google et WhatsApp (2027)",
h1="Internet en Chine : eSIM, VPN, quelle solution choisir ?",
desc="Google, WhatsApp et Instagram sont bloqués en Chine. eSIM étrangère, VPN ou SIM chinoise : ce qui marche vraiment, combien de data prévoir et comment l'installer avant de partir.",
lead="En Chine, Google, Gmail, WhatsApp, Instagram, YouTube et la plupart des services occidentaux sont bloqués. Pour garder ton téléphone utile, il faut une solution prête avant de partir. La plus simple : une eSIM de voyage.",
related=["/esim-chine/", "/payer-en-chine/", "/applis-chine/"],
body="""
<h2 id="bloque">Ce qui est bloqué en Chine</h2>
<p>Le « grand pare-feu » bloque Google (Maps, Gmail, Drive, recherche), WhatsApp, Instagram, Facebook, YouTube, X, la plupart des sites d'actualité étrangers et beaucoup d'IA. Ce qui marche sans rien faire : Apple Maps (assez bien en Chine), iMessage, Outlook, Booking, et toutes les applis chinoises.</p>

[[IMG bund|Le Bund à Shanghai : pour poster la vue sur Instagram, il faut une eSIM ou un VPN]]
<h2 id="esim">La solution simple : une eSIM de voyage</h2>
<p>Une eSIM étrangère (Holafly, Airalo, Nomad…) fait passer ta connexion par un opérateur hors de Chine. Résultat : <strong>Google, WhatsApp et Instagram fonctionnent sans VPN</strong>. C'est le plus simple pour un premier voyage.</p>
<ul>
<li>Vérifie que ton téléphone accepte l'eSIM (la plupart des iPhone depuis le XS et des Android récents).</li>
<li>Achète-la quelques jours avant le départ et installe-la chez toi en Wi-Fi (scan d'un QR code).</li>
<li>Active-la à l'atterrissage : active la ligne eSIM pour les données et l'itinérance de données.</li>
</ul>
<p><strong>Combien de data ?</strong> 10 à 20 Go pour deux semaines suffisent pour Maps, les applis, les messages et les photos. Prends plus si tu partages beaucoup de vidéos.</p>
<p>Le détail (installation, compatibilité, data) est dans <a href="/esim-chine/">quelle eSIM pour la Chine</a>.</p>
<div class="box"><p><strong>Laquelle prendre ?</strong> Pour un premier voyage, je conseille <strong>Holafly</strong> : forfaits en data illimitée (plus besoin de compter les Go), installation en deux minutes par QR code et service client en français.</p></div>
[[HOLAFLY]]

<h2 id="vpn">Et le VPN ?</h2>
<p>Un VPN sert surtout quand tu es en <strong>Wi-Fi</strong> (hôtel, café) : là, tu passes par le réseau chinois et tout est bloqué. Il faut l'installer avant de partir, car les sites des VPN sont bloqués en Chine et ils ne sont pas sur l'App Store chinois. Le VPN que j'utilisais en Chine était <strong>LetsVPN</strong>, à télécharger depuis son site officiel avant le départ.</p>
<div class="box warn"><p><strong>Attention :</strong> les VPN gratuits ne marchent quasiment jamais en Chine, et même les bons VPN coupent parfois. C'est pour ça que l'eSIM reste la base, et le VPN le secours.</p></div>

[[IMG traininside|Dans le TGV chinois, le réseau mobile capte presque tout le trajet]]
<h2 id="comparatif">eSIM, VPN ou SIM chinoise : le comparatif</h2>
<table><tr><th>Solution</th><th>Google / WhatsApp</th><th>Simplicité</th><th>Pour qui</th></tr>
<tr><td>eSIM de voyage</td><td>Oui, sans VPN</td><td>Très simple</td><td>Tout le monde, premier voyage</td></tr>
<tr><td>VPN</td><td>Oui, mais coupures possibles</td><td>Moyenne</td><td>En complément, pour le Wi-Fi</td></tr>
<tr><td>SIM chinoise</td><td>Non (sauf VPN)</td><td>Achat sur place avec passeport</td><td>Longs séjours</td></tr>
<tr><td>Forfait français</td><td>Oui</td><td>Rien à faire</td><td>Vérifie si la Chine est incluse, sinon très cher</td></tr></table>

<h2 id="combo">Le combo que je recommande</h2>
<p>Une <strong>eSIM Holafly</strong> (ou une autre eSIM avec 10 à 20 Go) pour deux semaines, plus <strong>LetsVPN installé en secours</strong> pour le Wi-Fi de l'hôtel. Avec ça, tu as Google Maps, WhatsApp, Alipay et Didi qui marchent dès l'atterrissage.</p>
[[HOLAFLY]]
[[GUIDE]]
<h2 id="avant">À télécharger avant de partir</h2>
<p>Comme le Play Store et certains sites sont inaccessibles, installe tout en France : Alipay, WeChat, Didi, Amap, ton VPN, et télécharge les cartes hors ligne. La liste complète est dans <a href="/applis-chine/">les applis indispensables</a>.</p>
""",
faq=[("WhatsApp marche-t-il en Chine ?", "Pas sur le réseau chinois ni en Wi-Fi. Il marche avec une eSIM étrangère ou un VPN."),
     ("Est-ce légal d'utiliser un VPN en Chine en touriste ?", "Les VPN non autorisés sont officiellement interdits, mais en pratique les touristes qui en utilisent ne sont pas inquiétés. Une eSIM étrangère évite la question."),
     ("Mon forfait français marche-t-il en Chine ?", "Ça dépend de ton opérateur : certains forfaits incluent quelques Go en Chine. Sinon, l'itinérance hors Europe coûte très cher : prends une eSIM.")]),

# ---------------------------------------------------------------- ESIM
dict(path="/esim-chine/", en="/en/china-esim/", group=1, img="traininside", short="Quelle eSIM pour la Chine ?",
title="Quelle eSIM pour la Chine en 2027 ? Mon conseil pour avoir Google et WhatsApp",
h1="eSIM Chine : laquelle choisir et comment l'installer",
desc="Une eSIM de voyage permet d'utiliser Google, WhatsApp et Instagram en Chine sans VPN. Laquelle prendre, combien de data, installation pas à pas et erreurs à éviter.",
lead="Si tu ne dois préparer qu'une chose avant la Chine, c'est internet. Sans connexion, pas d'Alipay, pas de Didi, pas de traduction, pas de carte. La solution la plus simple : une eSIM de voyage, installée chez toi avant de partir.",
related=["/internet-chine-esim-vpn/", "/payer-en-chine/", "/applis-chine/"],
body="""
<h2 id="pourquoi">Pourquoi une eSIM étrangère change tout en Chine</h2>
<p>Avec une SIM chinoise ou le Wi-Fi de l'hôtel, tu passes par le réseau chinois : Google, WhatsApp, Instagram, Gmail et YouTube sont bloqués. Une eSIM de voyage fait transiter tes données par un opérateur hors de Chine. Résultat : <strong>tes applis habituelles marchent comme en France, sans VPN</strong>, et les applis chinoises (Alipay, Didi, Amap) marchent aussi.</p>
<p>Autre avantage : ta SIM française reste dans le téléphone. Tu continues à recevoir tes SMS de banque, utiles pour valider un paiement.</p>

[[IMG metro|Le métro de Shanghai : avec une eSIM, Google Maps et tes applis marchent partout]]
<h2 id="laquelle">Laquelle je conseille : Holafly</h2>
<p>Pour un voyage touristique, je conseille <strong>Holafly</strong>, pour trois raisons :</p>
<ul>
<li><strong>Data illimitée :</strong> tu ne comptes pas les Go. En Chine, tu passes ta journée sur Amap, Alipay, Didi et le traducteur photo : c'est là qu'on explose un petit forfait.</li>
<li><strong>Installation simple :</strong> un QR code reçu par mail, à scanner chez toi en Wi-Fi.</li>
<li><strong>Service client en français</strong>, joignable par chat si quelque chose ne marche pas à l'arrivée.</li>
</ul>
<p>Tu choisis simplement le nombre de jours de ton voyage.</p>
[[HOLAFLY]]
<div class="box"><p><strong>Transparence :</strong> le lien ci-dessus est un lien affilié. Si tu achètes via ce lien, le site touche une commission, sans surcoût pour toi. C'est ce qui permet de garder le site gratuit.</p></div>

<h2 id="installer">Installer ton eSIM pas à pas</h2>
<ol>
<li><strong>Vérifie que ton téléphone accepte l'eSIM</strong> : iPhone XS ou plus récent, la plupart des Android récents (Samsung Galaxy S20+, Pixel 3+…). Il ne doit pas être bloqué par un opérateur.</li>
<li><strong>Achète l'eSIM 2 à 3 jours avant le départ.</strong> Le forfait ne démarre en général qu'à la première connexion dans le pays.</li>
<li><strong>Installe-la chez toi, en Wi-Fi</strong> : Réglages, Données cellulaires, Ajouter une eSIM, puis scan du QR code. Ne supprime jamais l'eSIM ensuite : elle ne se réinstalle pas toujours.</li>
<li><strong>À l'atterrissage</strong> : choisis l'eSIM pour les données cellulaires, active l'itinérance des données sur cette ligne, et garde ta SIM française pour les appels et SMS.</li>
</ol>
<div class="box warn"><p><strong>L'erreur classique :</strong> attendre d'être en Chine pour acheter. Sans internet, tu ne peux pas acheter, et le site du vendeur peut être lent ou bloqué. Achète et installe tout en France.</p></div>

[[IMG bund|Le Bund, Shanghai]]
<h2 id="data">Combien de data prévoir ?</h2>
<table><tr><th>Usage</th><th>Par jour</th></tr>
<tr><td>Cartes (Amap, Apple Maps)</td><td>50 à 150 Mo</td></tr>
<tr><td>Alipay, Didi, mini-programmes</td><td>20 à 50 Mo</td></tr>
<tr><td>WhatsApp, messages, photos envoyées</td><td>100 à 300 Mo</td></tr>
<tr><td>Instagram, TikTok, vidéos</td><td>500 Mo à 1,5 Go</td></tr></table>
<p>Avec un forfait limité, compte 10 à 20 Go pour deux semaines. Si tu postes des stories ou regardes des vidéos, l'illimité évite les mauvaises surprises.</p>

<h2 id="vpn">Faut-il quand même un VPN ?</h2>
<p>Avec l'eSIM, non, tant que tu es sur les données mobiles. Le VPN sert en <strong>Wi-Fi</strong> (hôtel, café), où tu repasses par le réseau chinois. Je conseille d'en installer un en secours avant de partir : j'utilisais LetsVPN quand j'étais en Chine. Tout est expliqué dans <a href="/internet-chine-esim-vpn/">internet en Chine : eSIM ou VPN</a>.</p>
[[GUIDE]]
""",
faq=[("Une eSIM marche-t-elle vraiment en Chine sans VPN ?", "Oui. Une eSIM de voyage étrangère passe par un opérateur hors de Chine : Google, WhatsApp et Instagram fonctionnent sans VPN tant que tu es sur les données mobiles."),
     ("Aurai-je un numéro chinois avec l'eSIM ?", "Non, les eSIM de voyage donnent de la data, pas de numéro chinois. Ce n'est pas un problème : Alipay, Didi et Trip.com fonctionnent avec ton numéro français."),
     ("Quand faut-il installer l'eSIM ?", "Chez toi, en Wi-Fi, quelques jours avant le départ. Tu l'actives à l'atterrissage en choisissant la ligne eSIM pour les données."),
     ("Mon téléphone est-il compatible ?", "iPhone XS et plus récents, et la plupart des Android récents, s'ils ne sont pas bloqués par un opérateur. Tape *#06# : si un numéro EID s'affiche, ton téléphone accepte l'eSIM.")]),

# ---------------------------------------------------------------- VISA
dict(path="/visa-chine/", en="/en/china-visa-free/", group=1, img="bund", short="Visa Chine : 30 jours sans visa",
title="Visa Chine 2027 : 30 jours sans visa pour les Français, Belges, Suisses",
h1="Visa pour la Chine : faut-il encore un visa en 2027 ?",
desc="Les Français, Belges, Suisses et beaucoup d'Européens peuvent entrer en Chine sans visa jusqu'à 30 jours. Conditions, documents, transit 240 h et cas où le visa reste obligatoire.",
lead="Pour un voyage touristique de moins de 30 jours, la plupart des Européens n'ont plus besoin de visa pour la Chine. L'exemption a été prolongée jusqu'au 31 décembre 2028. Voici les conditions et les cas où il faut quand même un visa.",
related=["/payer-en-chine/", "/internet-chine-esim-vpn/", "/itineraire-chine-2-semaines/"],
body="""
<h2 id="qui">Qui peut entrer sans visa</h2>
<p>Les ressortissants de France, Belgique, Suisse, Luxembourg, et de nombreux autres pays européens peuvent entrer en Chine continentale <strong>sans visa jusqu'à 30 jours</strong>, pour du tourisme, une visite familiale, des affaires ou un transit. Les Canadiens en bénéficient aussi. La mesure a été prolongée <strong>jusqu'au 31 décembre 2028</strong>.</p>
<div class="box warn"><p><strong>Vérifie toujours avant de partir :</strong> les règles évoluent. La référence, c'est le site de l'ambassade de Chine dans ton pays et la fiche <a href="https://www.diplomatie.gouv.fr/fr/conseils-aux-voyageurs/conseils-par-pays-destination/chine/">Conseils aux voyageurs</a>.</p></div>

[[IMG forbidden|La Cité interdite, à Pékin]]
<h2 id="conditions">Les conditions</h2>
<ul>
<li>Passeport ordinaire valide au moins 6 mois après ton arrivée, avec des pages libres.</li>
<li>Séjour de 30 jours maximum (compté à partir du lendemain de l'arrivée).</li>
<li>Motif : tourisme, affaires, visite, échanges ou transit. <strong>Pas</strong> pour travailler, étudier ou faire du journalisme.</li>
<li>Tu peux devoir montrer ton billet retour ou de sortie et ta première réservation d'hôtel.</li>
</ul>

<h2 id="arrivee">À l'arrivée</h2>
<p>Tu remplis une carte d'arrivée (souvent en ligne ou sur des bornes à l'aéroport), tu passes l'immigration avec tes empreintes digitales, et c'est tout. Garde l'adresse de ton premier hôtel en chinois sur ton téléphone : on peut te la demander.</p>
<p>Ensuite, chaque hôtel enregistre ton passeport auprès de la police. Si tu dors chez un particulier, il doit te déclarer au commissariat dans les 24 h.</p>

[[IMG jinshanling|La Grande Muraille à Jinshanling]]
<h2 id="transit">Le transit sans visa 240 heures</h2>
<p>Pour les nationalités qui n'ont pas l'exemption de 30 jours (par exemple les Américains), il existe le transit sans visa jusqu'à 240 heures (10 jours) : il faut arriver d'un pays et repartir vers un <strong>pays tiers</strong> (pas un aller-retour), en restant dans les régions autorisées.</p>

<h2 id="visa">Quand il faut quand même un visa</h2>
<ul>
<li>Séjour de plus de 30 jours.</li>
<li>Travail, stage, études : visas Z, X, etc.</li>
<li>Journalisme.</li>
<li>Tibet : il faut en plus un permis spécial, obtenu via une agence.</li>
</ul>
[[GUIDE]]
<h2 id="ensuite">Le visa, c'est le plus simple</h2>
<p>Le vrai défi, ce n'est pas l'entrée : c'est d'arriver sans moyen de payer et sans internet. Règle ces deux points avant de partir : <a href="/payer-en-chine/">payer avec Alipay</a> et <a href="/esim-chine/">internet avec une eSIM</a>.</p>
[[HOLAFLY]]
""",
faq=[("Combien de temps peut-on rester en Chine sans visa ?", "30 jours pour les Français, Belges, Suisses et beaucoup d'Européens, jusqu'au 31 décembre 2028."),
     ("Peut-on aller à Hong Kong et revenir en Chine ?", "Hong Kong et Macao sont hors de la Chine continentale pour l'immigration. Chaque nouvelle entrée en Chine continentale ouvre une nouvelle période sans visa, sous réserve des règles en vigueur."),
     ("Faut-il un visa pour le Tibet ?", "L'exemption ne suffit pas : il faut un permis spécial pour le Tibet, obtenu via une agence agréée.")]),

# ---------------------------------------------------------------- APPLIS
dict(path="/applis-chine/", group=1, img="xitang", short="Les 7 applis indispensables",
title="Les 7 applis indispensables pour voyager en Chine (2027)",
h1="Les 7 applis à installer avant de partir en Chine",
desc="Alipay, WeChat, Amap, Didi, Trip.com, Pleco, traducteur : les applis indispensables pour voyager en Chine, à quoi elles servent et comment les installer avant le départ.",
lead="En Chine, ton téléphone fait tout : payer, se repérer, commander un taxi, réserver un train, traduire un menu. Installe ces 7 applis en France, quand tu as encore accès à tous les stores et à tes SMS.",
related=["/payer-en-chine/", "/internet-chine-esim-vpn/", "/train-chine/"],
body="""
<h2 id="liste">Les 7 applis</h2>
<h3>1. Alipay : payer partout</h3>
<p>L'appli de paiement numéro un. Elle contient aussi des mini-programmes pour Didi, les vélos, les tickets de métro et la traduction. <a href="/payer-en-chine/">Comment l'installer avec ta carte</a>.</p>
<h3>2. WeChat : messagerie et plan B</h3>
<p>Tout le monde l'utilise, y compris les hôtels et les guides. Elle sert aussi de solution de paiement de secours.</p>
<h3>3. Amap (Gaode) : la vraie carte</h3>
<p>Google Maps est imprécis en Chine. Amap est l'équivalent chinois : itinéraires à pied, métro, bus, horaires. L'interface est en chinois, mais on s'y fait vite (en tapant les noms en chinois ou en pinyin). Apple Maps marche aussi assez bien en Chine, car il utilise les données d'Amap.</p>
<h3>4. Didi : le Uber chinois</h3>
<p>Accessible directement depuis Alipay, avec traduction automatique de l'adresse. Le paiement se fait tout seul.</p>
<h3>5. Trip.com : trains, hôtels, vols</h3>
<p>En français, avec un service client joignable : le plus simple pour réserver des trains et des hôtels qui acceptent les étrangers.</p>
[[TRIP_HOME]]
<h3>6. Un traducteur</h3>
<p>Google Traduction (avec la langue chinoise téléchargée hors ligne), DeepL ou le traducteur d'Apple. La traduction par photo est magique pour les menus.</p>
<h3>7. Pleco : le dictionnaire</h3>
<p>Le meilleur dictionnaire chinois, hors ligne, avec reconnaissance d'écriture. Utile pour comprendre un panneau.</p>
<div class="box"><p><strong>En bonus :</strong> Dianping pour trouver les restos les mieux notés par les Chinois, et Xiaohongshu (RedNote) pour dénicher les spots peu connus. Les deux sont en chinois, mais la traduction de l'écran suffit.</p></div>
[[GUIDE]]
[[IMG metro|Le métro de Shanghai]]
<h2 id="avant">À faire avant de partir</h2>
<ul>
<li>Crée tes comptes en France : la vérification par SMS marche mieux avec ta SIM française.</li>
<li>Lie ta carte à Alipay et fais vérifier ton passeport.</li>
<li>Télécharge le chinois hors ligne dans ton traducteur.</li>
<li>Installe ton <a href="/esim-chine/">eSIM</a> en Wi-Fi, et ton VPN en secours (son site est bloqué en Chine).</li>
<li>Note les adresses de tes hôtels en caractères chinois.</li>
</ul>
""",
faq=[("Google Maps marche-t-il en Chine ?", "Il est bloqué sans eSIM étrangère ou VPN, et même accessible, il est souvent décalé. Utilise Amap ou Apple Maps."),
     ("Faut-il parler chinois pour utiliser ces applis ?", "Non : Alipay, Trip.com et Didi existent en anglais, et la traduction de l'écran suffit pour les autres.")]),

# ---------------------------------------------------------------- TRAIN
dict(path="/train-chine/", en="/en/china-train/", group=2, img="train", short="Prendre le train en Chine",
title="Train en Chine : réserver un TGV chinois quand on est étranger",
h1="Prendre le train en Chine : réserver et voyager en TGV",
desc="Réserver un train en Chine avec Trip.com ou 12306, ouverture des ventes, classes, codes G et D, passage en gare avec ton passeport : le guide pas à pas.",
lead="La Chine a le plus grand réseau de trains à grande vitesse du monde : rapide, ponctuel, propre et pas cher. Pékin-Shanghai se fait en 4 h 30 environ. Pour un voyageur, c'est souvent mieux que l'avion.",
related=["/itineraire-chine-2-semaines/", "/hotel-chine-etranger/", "/applis-chine/"],
body="""
<h2 id="reserver">Où réserver</h2>
<p>Deux options :</p>
<ul>
<li><strong>Trip.com</strong> : en français, paiement avec ta carte, service client. Petits frais de service, mais c'est le plus simple pour un premier voyage.</li>
<li><strong>12306</strong> : l'appli officielle des chemins de fer chinois, en anglais. Pas de frais, mais l'inscription avec un passeport étranger demande une vérification.</li>
</ul>
[[TRIP_TRAIN]]
<h2 id="quand">Quand réserver</h2>
<p>Les ventes ouvrent environ <strong>15 jours avant</strong> le départ. Pour les trajets populaires (Pékin-Shanghai, Shanghai-Hangzhou, Guilin-Yangshuo) et surtout pendant les vacances chinoises, réserve dès l'ouverture. Pendant la Golden Week (début octobre) et le Nouvel An chinois, les billets partent en quelques minutes.</p>

<h2 id="codes">Codes de train et classes</h2>
<table><tr><th>Lettre</th><th>Type</th><th>Vitesse</th></tr>
<tr><td>G</td><td>Grande vitesse</td><td>Jusqu'à 350 km/h</td></tr>
<tr><td>D</td><td>Rapide</td><td>Environ 250 km/h</td></tr>
<tr><td>C</td><td>Intercités grande vitesse</td><td>Trajets courts</td></tr>
<tr><td>Z, T, K</td><td>Classiques, souvent de nuit</td><td>Lents mais pas chers, couchettes</td></tr></table>
<p>Classes : <strong>seconde</strong> (largement suffisante), <strong>première</strong> (plus d'espace), <strong>business</strong> (sièges inclinables, cher). Dans les trains de nuit : couchette dure (6 par compartiment) ou molle (4 par compartiment, avec porte).</p>

<h2 id="gare">À la gare</h2>
<ul>
<li><strong>Ton passeport est ton billet.</strong> Plus besoin de ticket papier dans la plupart des gares.</li>
<li>Arrive <strong>45 minutes avant</strong> : contrôle de sécurité comme à l'aéroport, et les gares sont immenses.</li>
<li>Repère ton numéro de porte d'embarquement (« gate ») sur les écrans. L'embarquement ferme quelques minutes avant le départ.</li>
<li>Attention : une même ville a souvent plusieurs gares (Shanghai Hongqiao, Shanghai, Shanghai Sud…). Vérifie la bonne.</li>
</ul>
[[IMG traininside|À bord d'un TGV chinois : eau chaude gratuite, pense à ta tasse]]
<h2 id="durees">Quelques durées de trajet</h2>
<table><tr><th>Trajet</th><th>Durée environ (G)</th></tr>
<tr><td>Pékin → Shanghai</td><td>4 h 30 à 6 h</td></tr>
<tr><td>Shanghai → Hangzhou</td><td>1 h</td></tr>
<tr><td>Pékin → Xi'an</td><td>4 h 30 à 6 h</td></tr>
<tr><td>Chengdu → Chongqing</td><td>1 h à 1 h 30</td></tr>
<tr><td>Guangzhou → Guilin</td><td>2 h 30 à 3 h</td></tr></table>
<p>Ces durées varient selon le train : vérifie au moment de réserver.</p>
[[GUIDE]]
""",
faq=[("Peut-on acheter un billet de train en gare ?", "Oui, aux guichets avec ton passeport, mais les trains populaires sont souvent complets. Mieux vaut réserver en ligne."),
     ("Le train est-il moins cher que l'avion en Chine ?", "Souvent, surtout en seconde classe, et il part du centre-ville. Au-delà de 6 à 7 heures de train, l'avion devient plus intéressant.")]),

# ---------------------------------------------------------------- HOTEL
dict(path="/hotel-chine-etranger/", group=2, img="xingping", short="Hôtels qui acceptent les étrangers",
title="Hôtel en Chine : trouver un hôtel qui accepte les étrangers",
h1="Dormir en Chine : les hôtels qui acceptent les étrangers",
desc="Tous les hôtels chinois ne peuvent pas accueillir d'étrangers. Comment trouver un hôtel autorisé, quel type choisir, quel budget prévoir, et Airbnb en Chine.",
lead="Piège classique : tous les hôtels chinois n'ont pas le droit d'accueillir des étrangers. Réserver le mauvais, c'est se retrouver à la porte à 22 h. Voici comment l'éviter.",
related=["/budget-voyage-chine/", "/train-chine/", "/itineraire-chine-2-semaines/"],
body="""
<h2 id="pourquoi">Pourquoi certains hôtels refusent les étrangers</h2>
<p>Les hôtels doivent enregistrer le passeport de chaque client étranger auprès de la police. Seuls ceux qui ont l'autorisation et le système pour le faire peuvent t'accueillir. Les petits hôtels bon marché ne l'ont souvent pas.</p>

[[IMG pingyao|La vieille ville de Pingyao, Shanxi]]
<h2 id="trouver">Comment trouver un hôtel autorisé</h2>
<ol>
<li><strong>Réserve sur Trip.com</strong> : la plupart des annonces indiquent si l'hôtel accepte les étrangers. En cas de doute, écris à l'hôtel par la messagerie de l'appli avant de payer.</li>
<li><strong>Choisis un hôtel à moins de 5 minutes à pied du métro</strong> : c'est ce qui fait gagner le plus de temps.</li>
<li><strong>À l'arrivée</strong>, l'hôtel scanne ton passeport. Une caution est parfois demandée, rendue au départ.</li>
</ol>
[[TRIP_HOTEL]]
<h2 id="types">Quel type d'hébergement</h2>
<table><tr><th>Type</th><th>Prix par nuit</th><th>Mon avis</th></tr>
<tr><td>Chaîne chinoise (Atour, Ji Hotel, Hanting)</td><td>25 à 50 €</td><td>Le meilleur rapport qualité-prix : propre, moderne, bien situé</td></tr>
<tr><td>Chaîne internationale</td><td>80 € et plus</td><td>Rassurant, accepte toujours les étrangers</td></tr>
<tr><td>Auberge de jeunesse</td><td>8 à 20 €</td><td>Idéal pour rencontrer d'autres voyageurs</td></tr>
<tr><td>Maison d'hôtes (minsu) dans les villages</td><td>20 à 60 €</td><td>Charmant, vérifie qu'elle accepte les étrangers</td></tr>
<tr><td>Airbnb, chez l'habitant</td><td>variable</td><td>Risqué : l'enregistrement à la police reste obligatoire et certains hôtes ne le font pas</td></tr></table>

[[IMG hutong|Un hutong de Pékin : beaucoup d'auberges se cachent dans ces ruelles]]
<h2 id="conseils">Mes conseils</h2>
<ul>
<li>Garde l'adresse de chaque hôtel en caractères chinois dans ton téléphone, pour la montrer au chauffeur.</li>
<li>Les chambres chinoises ont souvent une fenêtre ou non : vérifie (« windowless » est fréquent dans les hôtels pas chers).</li>
<li>Petit-déjeuner chinois (riz, nouilles, raviolis) : souvent inclus, rarement occidental.</li>
<li>Pendant les vacances chinoises, les prix doublent : réserve tôt.</li>
</ul>
[[GUIDE]]
""",
faq=[("Airbnb fonctionne-t-il en Chine ?", "Airbnb a arrêté son activité domestique en Chine continentale en 2022. Les plateformes chinoises proposent des locations, mais l'enregistrement police reste obligatoire : les hôtels sont plus simples."),
     ("Que faire si l'hôtel refuse de m'accueillir ?", "Contacte le service client de la plateforme de réservation pour être relogé ou remboursé, et cherche un hôtel de chaîne à proximité.")]),

# ---------------------------------------------------------------- ITINERAIRE
dict(path="/itineraire-chine-2-semaines/", en="/en/china-itinerary-2-weeks/", group=2, img="jinshanling", short="Itinéraire Chine 2 semaines",
title="Itinéraire Chine 2 semaines : premier voyage, étape par étape",
h1="Itinéraire Chine en 2 semaines pour un premier voyage",
desc="Un itinéraire de 12 à 14 jours pour un premier voyage en Chine : Pékin, Xi'an, Chengdu ou Guilin, Shanghai. Les étapes, les trains entre chaque ville et les variantes.",
lead="Deux semaines, c'est le bon format pour un premier voyage en Chine : assez pour voir les grands classiques sans courir. Voici l'itinéraire le plus logique, en train, avec deux variantes.",
related=["/train-chine/", "/quand-partir-en-chine/", "/chine-hors-des-sentiers-battus/"],
body="""
<h2 id="classique">L'itinéraire classique en 14 jours</h2>
<table><tr><th>Jours</th><th>Étape</th><th>À voir</th></tr>
<tr><td>1 à 4</td><td>Pékin</td><td>Cité interdite, Temple du Ciel, hutongs, Grande Muraille (Mutianyu ou Jinshanling plutôt que Badaling)</td></tr>
<tr><td>5 à 6</td><td>Xi'an</td><td>Armée de terre cuite, remparts à vélo, quartier musulman</td></tr>
<tr><td>7 à 9</td><td>Chengdu</td><td>Base des pandas (tôt le matin), maisons de thé, hotpot, Leshan en excursion</td></tr>
<tr><td>10 à 11</td><td>Hangzhou ou Suzhou</td><td>Lac de l'Ouest, jardins classiques</td></tr>
<tr><td>12 à 14</td><td>Shanghai</td><td>Bund, concession française, Yu Garden, village d'eau (Xitang ou Zhujiajiao)</td></tr></table>
[[IMG jinshanling|La Grande Muraille à Jinshanling, beaucoup plus calme que Badaling]]
[[IMG terracotta|L'armée de terre cuite, à Xi'an]]
<h2 id="trains">Les trajets entre les étapes</h2>
<ul>
<li>Pékin → Xi'an : TGV, environ 4 h 30 à 6 h.</li>
<li>Xi'an → Chengdu : TGV, environ 3 h 30 à 4 h.</li>
<li>Chengdu → Shanghai ou Hangzhou : avion conseillé (environ 3 h), le train est très long.</li>
<li>Hangzhou → Shanghai : TGV, environ 1 h.</li>
</ul>
[[TRIP_TRAIN]]
<h2 id="nature">Variante nature : le Sud</h2>
<p>Remplace Xi'an et Chengdu par <strong>Guilin et Yangshuo</strong> (rivière Li, rizières de Longji, vélo dans la campagne) et le <strong>Yunnan</strong> (Kunming, Dali, Lijiang, et le village de Shaxi, beaucoup plus calme). Arrivée à Shanghai ou Hong Kong.</p>
[[IMG guilin|La rivière Li, entre Guilin et Yangshuo]]
<h2 id="court">Si tu n'as que 10 jours</h2>
<p>Pékin (3 jours) → Xi'an (2 jours) → Shanghai (3 jours), avec une journée à Hangzhou ou Suzhou. Évite de vouloir tout faire : les distances sont énormes.</p>
<div class="box"><p><strong>Conseil :</strong> regarde le calendrier des vacances chinoises avant de fixer tes dates. Pendant la Golden Week (1er au 7 octobre) et le Nouvel An chinois, les sites sont saturés et les trains complets. Voir <a href="/quand-partir-en-chine/">quand partir en Chine</a>.</p></div>
[[GUIDE]]
""",
faq=[("Deux semaines suffisent-elles pour la Chine ?", "Pour un premier voyage, oui : Pékin, Xi'an, Chengdu ou Guilin et Shanghai. Au-delà, tu pourras ajouter le Yunnan ou l'Ouest tibétain."),
     ("Faut-il passer par une agence ?", "Non. Avec les trains, Alipay et Trip.com, la Chine se visite très bien en solo.")]),

# ---------------------------------------------------------------- QUAND
dict(path="/quand-partir-en-chine/", group=2, img="sanqingshan", short="Quand partir en Chine",
title="Quand partir en Chine ? Meilleure période par région (2027)",
h1="Quand partir en Chine : la meilleure saison par région",
desc="Meilleure période pour visiter la Chine selon la région : Pékin, Shanghai, Guilin, Yunnan, Sichuan. Climat, mousson, et les vacances chinoises à éviter absolument.",
lead="La Chine est immense : quand il fait -10 °C à Pékin, il fait 20 °C au Yunnan. En règle générale, le printemps (avril-mai) et l'automne (septembre-octobre) sont les meilleures saisons, à condition d'éviter les vacances chinoises.",
related=["/itineraire-chine-2-semaines/", "/budget-voyage-chine/", "/chine-hors-des-sentiers-battus/"],
body="""
<h2 id="regions">La meilleure période par région</h2>
<table><tr><th>Région</th><th>Idéal</th><th>À éviter</th></tr>
<tr><td>Pékin et le Nord</td><td>Avril-mai, septembre-octobre</td><td>Hiver glacial, été chaud et pollué</td></tr>
<tr><td>Shanghai et l'Est</td><td>Avril-mai, octobre-novembre</td><td>Juin (pluies « meiyu »), juillet-août étouffants</td></tr>
<tr><td>Guilin et le Sud</td><td>Avril, septembre-novembre</td><td>Mai-juin très pluvieux</td></tr>
<tr><td>Yunnan</td><td>Octobre à avril</td><td>Juin-septembre (mousson)</td></tr>
<tr><td>Sichuan de l'Ouest, plateau tibétain</td><td>Mai-juin, septembre-octobre</td><td>Hiver très froid, routes fermées</td></tr></table>

[[IMG wuyuan|Wuyuan, dans le Jiangxi]]
<h2 id="vacances">Les vacances chinoises à éviter</h2>
<p>C'est le point le plus important. Pendant ces périodes, des centaines de millions de Chinois voyagent en même temps : sites saturés, trains complets, prix des hôtels doublés.</p>
<ul>
<li><strong>Nouvel An chinois</strong> (fin janvier ou février, date variable) : environ une semaine, plus deux semaines de trajets.</li>
<li><strong>Fête du travail</strong> : 1er au 5 mai environ.</li>
<li><strong>Golden Week</strong> : 1er au 7 octobre. La pire période pour visiter.</li>
<li>Les week-ends et les vacances scolaires d'été (juillet-août) sont aussi chargés.</li>
</ul>
<div class="box warn"><p>Si tu dois partir pendant ces dates, va dans des lieux moins connus et réserve trains et hôtels dès l'ouverture des ventes. Idées dans <a href="/chine-hors-des-sentiers-battus/">la Chine hors des sentiers battus</a>.</p></div>

[[IMG harbin|Harbin, dans le nord-est : l'hiver y est glacial]]
<h2 id="mois">Mois par mois, en résumé</h2>
<ul>
<li><strong>Mars à mai :</strong> excellent presque partout (attention au 1er mai).</li>
<li><strong>Juin à août :</strong> chaud, humide, pluvieux au Sud. Bien pour le plateau tibétain et le Nord-Ouest.</li>
<li><strong>Septembre à novembre :</strong> la meilleure période globale, hors Golden Week.</li>
<li><strong>Décembre à février :</strong> froid au Nord, calme et pas cher. Bien pour le Yunnan et le Sud.</li>
</ul>
[[GUIDE]]
""",
faq=[("Quel est le meilleur mois pour visiter la Chine ?", "Avril, mai (hors 1er-5 mai), septembre et la deuxième quinzaine d'octobre sont les meilleurs compromis entre météo et affluence."),
     ("Peut-on visiter la Chine en hiver ?", "Oui : c'est la basse saison, avec des prix bas. Pékin est froid mais sec et ensoleillé, et le Yunnan est agréable.")]),

# ---------------------------------------------------------------- BUDGET
dict(path="/budget-voyage-chine/", group=2, img="hotpot", short="Budget voyage en Chine",
title="Budget voyage Chine : combien coûtent 2 semaines en 2027 ?",
h1="Budget voyage en Chine : combien prévoir par jour ?",
desc="Combien coûte un voyage en Chine : hébergement, repas, trains, visites. Budget par jour routard ou confort, prix des vols et exemples pour deux semaines.",
lead="La Chine est moins chère qu'on ne le pense une fois sur place : repas à 3 à 8 €, métro à moins de 1 €, hôtels de chaîne modernes à 30 à 50 €. Le plus gros poste reste le vol.",
related=["/hotel-chine-etranger/", "/payer-en-chine/", "/itineraire-chine-2-semaines/"],
body="""
<h2 id="jour">Budget par jour, hors vol</h2>
<table><tr><th>Poste</th><th>Routard</th><th>Confort</th></tr>
<tr><td>Hébergement</td><td>10 à 20 € (auberge)</td><td>40 à 70 € (hôtel de chaîne ou boutique)</td></tr>
<tr><td>Repas</td><td>10 à 15 €</td><td>20 à 35 €</td></tr>
<tr><td>Transports en ville</td><td>2 à 5 €</td><td>5 à 10 € (Didi)</td></tr>
<tr><td>Visites</td><td>5 à 10 €</td><td>10 à 20 €</td></tr>
<tr><td><strong>Total par jour</strong></td><td><strong>35 à 55 €</strong></td><td><strong>85 à 135 €</strong></td></tr></table>
<p>À ajouter : les trains entre les villes (par exemple environ 80 € pour Pékin-Shanghai en seconde classe) et les vols intérieurs.</p>

[[IMG streetfood|La street food, le meilleur rapport qualité-prix de Chine]]
<h2 id="vol">Le vol</h2>
<p>Un aller-retour Paris-Pékin ou Paris-Shanghai coûte en général entre 500 et 900 € selon la saison, moins avec une escale et en réservant tôt. Les compagnies chinoises sont souvent les moins chères.</p>

<h2 id="exemple">Exemple pour 2 semaines</h2>
<ul>
<li>Vol : 650 €</li>
<li>14 nuits en hôtel de chaîne (en chambre double partagée) : environ 300 € par personne</li>
<li>Repas : environ 280 €</li>
<li>Trains et un vol intérieur : environ 300 €</li>
<li>Visites, transports en ville, eSIM : environ 200 €</li>
</ul>
<p><strong>Total : environ 1 700 € par personne</strong> pour un voyage confortable de deux semaines, vol compris.</p>
[[IMG hotpot|Hotpot : l'un des repas les plus conviviaux, et rarement cher]]
[[IMG metro|Le métro de Shanghai, quelques yuans le trajet]]
<h2 id="economiser">Comment économiser</h2>
<ul>
<li>Mange là où mangent les Chinois : cantines, marchés, restos de nouilles.</li>
<li>Prends des trains de nuit sur les longues distances : tu économises une nuit d'hôtel.</li>
<li>Évite les vacances chinoises, où les prix doublent.</li>
<li>Paie avec Alipay sous 200 ¥ pour limiter les frais éventuels (voir <a href="/payer-en-chine/">payer en Chine</a>).</li>
</ul>
[[GUIDE]]
""",
faq=[("La Chine est-elle chère pour un Français ?", "Non : sur place, c'est généralement moins cher qu'en France, surtout la nourriture et les transports. Les grandes villes comme Shanghai restent plus chères que l'intérieur du pays."),
     ("Combien coûte un repas en Chine ?", "Un bol de nouilles ou des raviolis coûtent 2 à 5 €, un repas dans un restaurant correct 8 à 15 € par personne.")]),

# ---------------------------------------------------------------- ARNAQUES
dict(path="/arnaques-chine/", group=2, img="quanzhou", short="Arnaques à éviter en Chine",
title="Arnaques en Chine : les pièges à touristes à connaître",
h1="Arnaques en Chine : les pièges classiques et comment les éviter",
desc="La Chine est un pays sûr, mais quelques arnaques visent les touristes : cérémonie du thé, faux taxis, galeries d'art, faux guides. Comment les reconnaître et les éviter.",
lead="La Chine est l'un des pays les plus sûrs au monde pour un voyageur : la petite délinquance est rare, même la nuit. Mais quelques arnaques bien rodées visent les touristes dans les grandes villes. Les connaître suffit à les éviter.",
related=["/payer-en-chine/", "/applis-chine/", "/hotel-chine-etranger/"],
body="""
<h2 id="the">L'arnaque à la cérémonie du thé</h2>
<p>La plus connue, surtout à Pékin (place Tian'anmen, Wangfujing) et à Shanghai (Nanjing Road, le Bund). Des jeunes sympathiques, parlant bien anglais, engagent la conversation (« on veut pratiquer notre anglais ») puis te proposent une dégustation de thé ou un verre. À la fin, l'addition fait plusieurs centaines d'euros.</p>
<p><strong>Comment l'éviter :</strong> refuse poliment toute invitation d'inconnus vers un salon de thé ou un bar qu'ils choisissent.</p>

[[IMG forbidden|La Cité interdite, à Pékin : un des quartiers où l'on t'invite à « boire le thé »]]
<h2 id="art">Les « étudiants en art »</h2>
<p>Même principe : on t'invite à voir une « exposition d'étudiants », puis on te pousse à acheter une peinture à un prix délirant.</p>

<h2 id="taxi">Les faux taxis et chauffeurs sans compteur</h2>
<p>À la sortie des aéroports et des gares, des rabatteurs proposent un taxi. Ignore-les : suis les panneaux vers la file de taxis officiels, ou commande un <strong>Didi</strong> dans Alipay, avec un prix affiché à l'avance.</p>

[[IMG bund|Le Bund à Shanghai, autre lieu classique de l'arnaque au thé]]
<h2 id="autres">Les autres pièges</h2>
<ul>
<li><strong>Les faux guides</strong> près des grands sites, qui t'emmènent dans des boutiques où ils touchent une commission.</li>
<li><strong>Les billets vendus par des revendeurs</strong> à l'entrée des sites : achète uniquement en ligne ou aux guichets officiels (beaucoup de sites demandent ton passeport et une réservation préalable).</li>
<li><strong>Le change dans la rue</strong> : jamais. Utilise les distributeurs des grandes banques.</li>
<li><strong>Les tours « Grande Muraille pas chers »</strong> qui passent la journée dans des boutiques de jade.</li>
</ul>

<h2 id="savoir-vivre">Quelques règles de savoir-vivre</h2>
<ul>
<li>On ne laisse pas de pourboire en Chine (sauf parfois aux guides privés).</li>
<li>Ne plante pas tes baguettes verticalement dans le riz : ça évoque les funérailles.</li>
<li>Évite les sujets politiques sensibles en conversation.</li>
<li>Les files d'attente sont parfois… souples. Reste calme.</li>
</ul>
[[GUIDE]]
""",
faq=[("La Chine est-elle dangereuse pour les touristes ?", "Non, c'est l'un des pays les plus sûrs au monde. Les risques principaux sont les arnaques aux touristes et la circulation (scooters électriques silencieux)."),
     ("Peut-on voyager seule en Chine en tant que femme ?", "Oui, la Chine est réputée très sûre, y compris la nuit dans les grandes villes. Les précautions habituelles suffisent.")]),

# ---------------------------------------------------------------- HORS SENTIERS
dict(path="/chine-hors-des-sentiers-battus/", en="/en/china-off-the-beaten-path/", group=2, img="tagong", short="La Chine hors des sentiers battus",
title="Chine hors des sentiers battus : 10 lieux loin des foules",
h1="La Chine hors des sentiers battus : 10 lieux sans la foule",
desc="Shaxi plutôt que Lijiang, Jinshanling plutôt que Badaling, Xingping plutôt que Yangshuo : 10 alternatives calmes aux sites saturés de Chine, avec comment y aller.",
lead="Les grands sites chinois peuvent accueillir des dizaines de milliers de visiteurs par jour. Pour chaque classique saturé, il existe une alternative aussi belle et beaucoup plus calme. Voici mes préférées.",
related=["/itineraire-chine-2-semaines/", "/quand-partir-en-chine/", "/train-chine/"],
body="""
<h2 id="alternatives">6 alternatives aux sites saturés</h2>
<h3>Jinshanling plutôt que Badaling (Grande Muraille)</h3>
<p>À environ 2 h 30 de Pékin, une section restaurée en partie, avec des tours de guet à perte de vue et très peu de monde en semaine.</p>
<h3>Shaxi plutôt que Lijiang (Yunnan)</h3>
<p>Un ancien relais de la route du thé et des chevaux, avec une place de marché et un théâtre en bois. Lijiang est devenu un parc d'attractions, Shaxi est resté un village.</p>
[[IMG shaxi|Shaxi, un village préservé du Yunnan, entre Dali et Lijiang]]
<h3>Xingping plutôt que Yangshuo (Guangxi)</h3>
<p>Le paysage du billet de 20 yuans, sur la rivière Li. Un vieux bourg calme, à 1 h de Yangshuo, avec des randonnées entre les pitons karstiques.</p>
[[IMG xingping|Xingping et les pitons karstiques de la rivière Li]]
<h3>Sanqingshan plutôt que Huangshan (Jiangxi)</h3>
<p>Des pics de granit et des passerelles accrochées à la falaise, comme à Huangshan, avec beaucoup moins de monde.</p>
<h3>Xitang plutôt que Zhouzhuang (près de Shanghai)</h3>
<p>Un village d'eau avec ses galeries couvertes le long des canaux. À visiter en semaine et le soir, quand les lanternes s'allument.</p>
<h3>Quanzhou plutôt que Xiamen (Fujian)</h3>
<p>Ancien grand port de la route de la soie maritime, classé à l'Unesco : temples, mosquée ancienne, et très peu de touristes étrangers.</p>
[[IMG quanzhou|La cour du temple Kaiyuan, à Quanzhou]]

<h2 id="pepites">4 pépites pour les plus aventureux</h2>
<h3>Danba (Sichuan)</h3>
<p>Des villages tibétains aux tours de pierre millénaires, accrochés aux montagnes de l'Ouest du Sichuan.</p>
<h3>Tagong (Sichuan)</h3>
<p>Prairies d'altitude, monastère et nomades, au pied des montagnes enneigées. Attention à l'altitude (environ 3 700 m).</p>
[[IMG tagong|Le monastère de Jinlong et le massif de Zhara Lhatse, près de Tagong]]
<h3>Langmusi (Gansu-Sichuan)</h3>
<p>Un village de deux monastères tibétains, avec des randonnées dans les gorges et les prairies.</p>
<h3>Les diaolou de Kaiping (Guangdong)</h3>
<p>Des tours-maisons fortifiées mi-chinoises, mi-européennes, construites par des émigrés revenus au pays. Classées à l'Unesco.</p>
<div class="box"><p><strong>Pour trouver encore plus de spots :</strong> cherche ta destination sur Xiaohongshu (RedNote), le réseau social où les Chinois partagent leurs coins préférés, et traduis l'écran.</p></div>
[[GUIDE]]
""",
faq=[("Ces lieux sont-ils accessibles sans parler chinois ?", "Oui, avec Amap, Didi, un traducteur et des réservations sur Trip.com. Pour le Sichuan de l'Ouest, prévois plus de temps : les routes de montagne sont longues."),
     ("Faut-il un permis pour Tagong ou Danba ?", "Non, ces zones du Sichuan ne demandent pas le permis du Tibet, sauf restrictions temporaires : vérifie avant de partir.")]),

# ---------------------------------------------------------------- SHANGHAI
dict(path="/shanghai-que-faire/", group=2, img="bund", short="Shanghai : que faire",
title="Que faire à Shanghai : quartiers, visites et conseils (2027)",
h1="Que faire à Shanghai : le guide d'un ancien étudiant",
desc="Que voir à Shanghai en 3 jours : le Bund, la concession française, Yu Garden, Pudong, les villages d'eau autour. Quartiers où dormir, transports et conseils pratiques.",
lead="Shanghai est souvent la porte d'entrée en Chine : une ville immense, moderne, facile à vivre, avec des quartiers très différents. Trois jours suffisent pour l'essentiel, plus une excursion dans un village d'eau.",
related=["/itineraire-chine-2-semaines/", "/chine-hors-des-sentiers-battus/", "/hotel-chine-etranger/"],
body="""
<h2 id="incontournables">Les incontournables</h2>
<ul>
<li><strong>Le Bund :</strong> la promenade au bord du fleuve Huangpu, avec les immeubles des années 1920 d'un côté et les gratte-ciel de Pudong de l'autre. À voir de jour et de nuit.</li>
<li><strong>L'ancienne concession française :</strong> des rues bordées de platanes, des villas, des cafés et des petites boutiques. Le quartier le plus agréable pour se promener (autour de Wukang Road, Anfu Road, Fuxing Road).</li>
<li><strong>Yu Garden et la vieille ville :</strong> un jardin classique superbe, à visiter tôt le matin pour éviter la foule.</li>
<li><strong>Pudong :</strong> la Shanghai Tower et ses observatoires, pour la vue sur la ville.</li>
<li><strong>Tianzifang et Xintiandi :</strong> des ruelles de maisons shikumen transformées, touristiques mais jolies.</li>
</ul>

[[IMG suzhou|Un jardin de Suzhou, à 30 minutes de Shanghai en TGV]]
<h2 id="excursions">Les excursions</h2>
<ul>
<li><strong>Villages d'eau :</strong> Zhujiajiao (accessible en métro) ou Xitang (en train), plus calme en semaine.</li>
<li><strong>Suzhou :</strong> les jardins classiques, à 30 minutes de TGV.</li>
<li><strong>Hangzhou :</strong> le lac de l'Ouest et les plantations de thé de Longjing, à 1 h de TGV.</li>
</ul>
[[IMG xitang|Xitang, un village d'eau à environ 1 h 30 de Shanghai]]
<h2 id="dormir">Où dormir</h2>
<table><tr><th>Quartier</th><th>Pour qui</th></tr>
<tr><td>Près de People's Square ou Nanjing Road Est</td><td>Premier séjour, tout est à pied ou à une station de métro</td></tr>
<tr><td>Ancienne concession française (Jing'an, Xuhui)</td><td>Ambiance, cafés, restos</td></tr>
<tr><td>Près de la gare de Hongqiao</td><td>Uniquement si tu prends un train tôt</td></tr></table>
[[TRIP_HOTEL]]
[[IMG metro|Le métro de Shanghai]]
<h2 id="pratique">Infos pratiques</h2>
<ul>
<li><strong>Depuis l'aéroport de Pudong :</strong> métro ligne 2, ou le Maglev (train à sustentation magnétique) jusqu'à Longyang Road, puis métro.</li>
<li><strong>Le métro</strong> est excellent et couvre toute la ville : paie avec le QR code de transport d'Alipay.</li>
<li><strong>Le soir,</strong> les rooftops du Bund et de Pudong offrent les plus belles vues.</li>
</ul>
[[GUIDE]]
""",
faq=[("Combien de jours à Shanghai ?", "Trois jours pour la ville, plus un ou deux jours d'excursion (village d'eau, Suzhou ou Hangzhou)."),
     ("Shanghai est-elle chère ?", "C'est la ville la plus chère de Chine, mais elle reste abordable : un repas local coûte 5 à 10 €, le métro moins de 1 €.")]),
]

# ---------------------------------------------------------------- LOGEMENT LONGUE DURÉE
ARTICLES += [
dict(path="/logement-longue-duree-shanghai/", group=2, img="bund", short="Se loger à Shanghai pour plusieurs mois",
title="Logement longue durée à Shanghai : stage, études, travail",
h1="Se loger à Shanghai pour plusieurs mois, sans prise de tête",
desc="Stage, semestre d'échange ou mission à Shanghai : pourquoi louer un appartement classique est compliqué pour un étranger, et pourquoi l'appart-hôtel longue durée est la solution la plus simple, surtout si tu arrives seul.",
lead="Tu pars à Shanghai pour un stage, un semestre ou une mission de quelques mois ? Le logement est souvent la plus grosse galère de l'arrivée. J'y ai fait mes études : voici comment ça se passe vraiment, et la solution la plus simple pour arriver serein.",
related=["/hotel-chine-etranger/", "/shanghai-que-faire/", "/internet-chine-esim-vpn/"],
body="""
<h2 id="galere">Pourquoi louer un appartement classique est compliqué</h2>
<p>Sur le papier, louer un appartement à Shanghai n'a rien d'impossible. En pratique, pour un étranger qui vient d'arriver, ça cumule les difficultés :</p>
<ul>
<li><strong>Tout se passe en chinois</strong> : annonces, visites avec l'agent, contrat, échanges avec le propriétaire.</li>
<li><strong>Beaucoup d'argent d'avance</strong> : en général une caution et plusieurs mois de loyer payés d'un coup, plus des frais d'agence.</li>
<li><strong>Des contrats pensés pour un an</strong>, rarement pour un stage de 4 ou 6 mois.</li>
<li><strong>Les factures à gérer</strong> : électricité, eau, gaz et internet, souvent à payer via des applis en chinois.</li>
<li><strong>L'enregistrement auprès de la police</strong> : tout étranger doit être déclaré à son adresse dans les 24 heures. À l'hôtel, c'est automatique ; en location, c'est à toi de le faire.</li>
<li><strong>Le risque de mauvaise surprise</strong> : appartement différent des photos, propriétaire injoignable, caution difficile à récupérer.</li>
</ul>
<p>Et tout ça au moment où tu n'as pas encore de repères, parfois pas encore de réseau, et un stage ou des cours qui commencent le lundi.</p>

[[IMG metro|Le métro de Shanghai : vise un logement à quelques minutes d'une station]]
<h2 id="solution">La solution simple : l'appart-hôtel longue durée</h2>
<p>Un appart-hôtel, c'est un vrai appartement meublé, avec cuisine, dans une résidence qui fonctionne comme un hôtel. Pour un séjour de quelques mois, c'est de loin l'option la plus tranquille :</p>
<ul>
<li><strong>Tu poses ta valise et c'est prêt</strong> : meubles, cuisine équipée, linge, internet.</li>
<li><strong>L'enregistrement auprès de la police est géré</strong> par la réception, comme dans un hôtel.</li>
<li><strong>Un contrat simple</strong>, adapté à la durée de ton séjour.</li>
<li><strong>Les charges sont en général comprises</strong>, avec souvent le ménage et une réception sur place.</li>
<li><strong>Quelqu'un à qui parler</strong> en cas de problème, plutôt qu'un propriétaire qui ne répond pas.</li>
</ul>
<p>C'est un peu plus cher qu'une location classique au mois, mais tu évites les frais d'agence, les mois de loyer d'avance et des journées entières de démarches.</p>

<h2 id="seul">Surtout si tu arrives seul</h2>
<p>Quand on part à deux ou avec une école qui gère le logement, on s'en sort. Quand on arrive seul, c'est une autre histoire : les premiers jours, tu découvres le paiement mobile, le métro, la langue, la fatigue du décalage horaire, et tu n'as personne pour t'aider à lire un contrat ou appeler un propriétaire.</p>
<p>Avec un appart-hôtel, tu as une adresse fixe dès l'atterrissage, une réception qui peut t'aider, et tu peux consacrer tes premiers jours à ton stage, tes cours et à découvrir la ville, pas à chercher un toit.</p>

[[IMG xitang|Xitang, une escapade facile le week-end]]
<h2 id="comparatif">Comparatif</h2>
<table><tr><th></th><th>Appartement classique</th><th>Appart-hôtel longue durée</th><th>Hôtel</th></tr>
<tr><td>Démarches</td><td>Agence, contrat en chinois</td><td>Simples</td><td>Aucune</td></tr>
<tr><td>Argent d'avance</td><td>Caution et plusieurs mois</td><td>Réduit</td><td>Aucun</td></tr>
<tr><td>Enregistrement police</td><td>À faire soi-même</td><td>Géré</td><td>Géré</td></tr>
<tr><td>Cuisine, espace</td><td>Oui</td><td>Oui</td><td>Non</td></tr>
<tr><td>Prix sur plusieurs mois</td><td>Le moins cher</td><td>Intermédiaire</td><td>Le plus cher</td></tr>
<tr><td>Idéal pour</td><td>Séjour d'un an ou plus</td><td>Stage, semestre, mission</td><td>Quelques jours</td></tr></table>

<div class="box"><p><strong>Où réserver ?</strong> Sur Trip.com, tu trouves des appart-hôtels à Shanghai réservables au mois : dans la liste, filtre sur le type « Appartement » et indique tes vraies dates, les prix dégressifs pour les longs séjours s'affichent directement. Pense à vérifier dans l'annonce que la résidence accepte les étrangers.</p></div>
<div class="aff"><a class="btn alt" href="https://fr.trip.com/hotels/list?city=2&amp;Allianceid=11877727&amp;SID=339321641" rel="sponsored nofollow" target="_blank">Voir les appart-hôtels à Shanghai sur Trip.com</a></div>

<h2 id="conseils">Mes conseils pour bien choisir</h2>
<ul>
<li><strong>Vise la proximité du métro</strong> plutôt qu'un quartier précis : à Shanghai, 5 minutes à pied d'une station changent tout.</li>
<li><strong>Calcule ton trajet</strong> jusqu'à ton entreprise ou ton université sur Amap avant de réserver.</li>
<li><strong>Demande ce qui est inclus</strong> : charges, internet, ménage, linge.</li>
<li><strong>Prépare ton arrivée</strong> : eSIM, Alipay et VPN installés en France (voir mes guides), et l'adresse du logement en chinois dans ton téléphone.</li>
</ul>
""",
faq=[("Faut-il se déclarer à la police en arrivant à Shanghai ?", "Oui, tout étranger doit être enregistré à son adresse dans les 24 heures. À l'hôtel et en appart-hôtel, c'est la réception qui s'en charge. En location classique, c'est à toi d'aller au commissariat du quartier avec ton passeport et ton contrat."),
     ("Peut-on louer un appartement à Shanghai pour 3 à 6 mois ?", "C'est possible mais difficile : la plupart des propriétaires veulent un bail d'un an. L'appart-hôtel longue durée est fait pour ces durées."),
     ("Combien coûte un logement à Shanghai pour un stage ?", "Tout dépend du quartier et du type de logement. Demande toujours un prix mensuel tout compris (charges, internet, ménage) pour comparer correctement.")]),
]

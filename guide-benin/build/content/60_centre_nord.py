PAGES = [
# ---------------------------------------------------------------- DASSA-ZOUMÈ
dict(type="opener", chapter="Dassa-Zoumè", num=8, title="Dassa-Zoumè", region="Collines · à 200 km au nord de Cotonou",
     photo="das_hero", minimap="maps/mini_dassa.svg",
     lede="Une ville posée au milieu de 41 collines de granit. On y monte à pied pour voir le pays idaasha d'en haut, et des milliers de pèlerins y convergent chaque été.",
     body=[
       "Sur la route du Nord, Dassa-Zoumè surprend par son relief : des dômes de roche nue, des chaos de blocs et des sentiers qui mènent aux anciens sites royaux. La colline des Princes, accessible avec un guide, offre l'un des plus beaux panoramas du centre du pays.",
       "C'est aussi le premier lieu de pèlerinage catholique du Bénin. Depuis 1954, la grotte Notre-Dame d'Arigbo, nichée dans la roche, attire chaque été des milliers de fidèles venus de tout le pays et des pays voisins.",
     ],
     facts=[("À ne pas manquer", "La montée de la colline des Princes"),
            ("Le grand rendez-vous", "Le pèlerinage marial national, fin août"),
            ("Découverte", "Le Centre Okuta, art et loisirs"),
            ("Combien de temps", "Une étape d'une nuit sur la route du Nord")]),

dict(type="practical", chapter="Dassa-Zoumè", title="Dassa-Zoumè pratique", map="maps/dassa.png",
     points=[("Grotte Notre-Dame d'Arigbo", "Grotte Notre-Dame d'Arigbo Dassa-Zoumè"), ("Centre Okuta", "Centre culturel et Touristique OKUTA Dassa")],
     boxes=[
       dict(h="À voir et à faire", rows=[("Les 41 collines", "Randonnées guidées et panoramas ; partez tôt, avant la chaleur."), ("Grotte d'Arigbo", "Statue de la Vierge dans la roche et chemin de croix dans la végétation. Lieu de prière : silence et tenue correcte."), ("Centre Okuta", "Lieu d'art, de culture et de loisirs installé dans les rochers, révélé par les créateurs de contenu béninois.")]),
       dict(h="Le pèlerinage marial national", rows=[("Depuis", "1954"), ("Dernière édition", "71e édition, du 22 au 24 août 2025"), ("Période habituelle", "Autour du 15 août ou fin août ; dates 2027 non annoncées"), ("Affluence", "Plusieurs milliers de fidèles")]),
       dict(h="Y aller", text="Par la route nationale inter-États n° 2, à environ 3 heures de Cotonou. Étape idéale entre Abomey et Savalou."),
     ],
     videos=["lNAro-R_HAY", "IEKz_V4Vpx8", "BXC9Uul57eo"]),

# ---------------------------------------------------------------- SAVALOU
dict(type="compact", chapter="Savalou", num=9, title="Savalou", region="Collines · à 30 km à l'ouest de Dassa-Zoumè",
     photo="sav_hero", minimap="maps/mini_savalou.svg",
     lede="Chaque mois d'août, la ville du roi Gbaguidi célèbre la première igname de la saison. Une fête populaire, royale et gourmande.",
     body=[
       "La fête de l'igname de Savalou est née de la fête patronale du 15 août 1952 ; en 2006, le roi Tossoh Gbaguidi XIII lui a ajouté un volet rituel. Avant les réjouissances, on consulte le Fâ et on offre aux divinités la nouvelle récolte, la variété « laboco », la première tubercule de la saison.",
       "Puis la ville entière se met à table : igname pilée (« agoun »), bouillie, frite, autour des stands, des concerts et des danses. Savalou est la plus célèbre des fêtes de l'igname du Bénin, également célébrée à Dassa-Zoumè et Bassila.",
     ],
     boxes=[dict(h="Repères", rows=[("Date habituelle", "Autour du 15 août (rituels le 14)"), ("Édition 2027", "Non annoncée au 1er décembre 2026"), ("À voir", "Le palais royal des Gbaguidi et les villages sacrés de Dankoli, haut lieu vodun où l'on plante des chevilles de bois pour formuler un vœu"), ("Combiner avec", "Dassa-Zoumè (30 km) et la Gaani de Nikki")])],
     videos=["N3Bg9DUxwfA", "lRaDz6hs5Sg"]),

# ---------------------------------------------------------------- NATITINGOU
dict(type="opener", chapter="Natitingou", num=10, title="Natitingou", region="Atacora · à plus de 500 km au nord de Cotonou",
     photo="nat_hero", minimap="maps/mini_natitingou.svg",
     lede="La chaîne de l'Atacora, des maisons-forteresses en terre à étage, des cascades : c'est le Bénin que personne n'imagine en arrivant à Cotonou.",
     body=[
       "Natitingou est la porte du pays des Batammariba, que l'on appelait autrefois Somba. Leurs takienta, les « tata somba », sont de petits châteaux de terre crue à tourelles : le bétail en bas, les greniers et les chambres sur la terrasse. Les plus beaux se trouvent sur la route de Boukoumbé, vers la frontière du Togo.",
       "Autour de la ville, les chutes de Kota et le belvédère de Koussoukoingou complètent un séjour de nature et d'architecture unique dans le pays.",
     ],
     warn="<b>Sécurité.</b> La France classe Natitingou, Boukoumbé et Tanguiéta en zone « déconseillée sauf raison impérative » (risque d'enlèvement visant les Occidentaux), et les parcs de la Pendjari et du W en zone « formellement déconseillée » (mise à jour du 21/04/2026). La Belgique déconseille fortement les séjours non essentiels au nord de la ligne Boukoumbé – Natitingou – Bembéréké – Pèrèrè (02/09/2026). Consultez les conseils de votre pays avant tout projet.",
     facts=[("À ne pas manquer", "Les tata somba de la route de Boukoumbé"),
            ("Nature", "Les chutes de Kota, à 15 km"),
            ("Panorama", "Koussoukoingou, à 570 m d'altitude"),
            ("Combien de temps", "3 jours, avec un guide local")]),

dict(type="places", chapter="Natitingou", title="Le pays somba", cols=3, items=[
  dict(name="Les tata somba de Boukoumbé", tag="Architecture · route du Togo", photo="nat_tata", place="Boukoumbé",
       text="Le long de la route de Boukoumbé, désormais goudronnée, les takienta se dressent au milieu des champs. Chaque maison est un monde : autel des ancêtres à l'entrée, étable au rez-de-chaussée, terrasse où l'on sèche le mil et où dorment les enfants.",
       info="Visite uniquement avec un guide et l'accord des familles ; une contribution est d'usage. Le même habitat, côté togolais (Koutammakou), est inscrit au patrimoine mondial."),
  dict(name="Koussoukoingou", tag="Village et belvédère", photo="nat_koussou", place="Koussoukoingou",
       text="Perché à 570 mètres sur la route de Boukoumbé, le village domine les plaines. Un projet d'écotourisme y a aménagé des tata pour accueillir les voyageurs pour la nuit.",
       info="Accueil à confirmer auprès d'un guide ou d'Eco-Bénin avant de partir."),
  dict(name="Les chutes de Kota", tag="Cascades", photo="nat_kota", place="Chutes de Kota",
       text="À une quinzaine de kilomètres au sud-est de Natitingou, une série de cascades et de vasques au milieu de la végétation. Une nouvelle piste en facilite l'accès ; le débit est maximal pendant la saison des pluies.",
       info="Prévoir des chaussures fermées ; prudence sur les rochers mouillés."),
]),

dict(type="feature", chapter="Natitingou", title="Natitingou, musée et alentours", photo="nat_musee", rev=True,
     kicker="Culture et nature",
     h="Comprendre l'Atacora avant de le parcourir",
     lede="Le musée régional de Natitingou est le meilleur point de départ : maquettes de tata, objets rituels, outils et histoire des peuples de l'Atacora.",
     paras=[
       "Le gouvernement béninois recense d'autres ensembles de tata à Perma, Kouaba, Kouandata et Péporiyakou, ainsi que la stèle de Kaba. À une centaine de kilomètres au sud, près de Djougou, les villages Taneka perchés sur leur montagne, avec leurs maisons rondes à toit conique et leurs rois-prêtres, méritent un détour : armes et alcool y sont interdits.",
       "Plus au nord, le parc national de la Pendjari, géré par African Parks depuis 2017, abrite l'une des dernières grandes populations de lions d'Afrique de l'Ouest et la cascade de Tanougou. Il est aujourd'hui classé en zone « formellement déconseillée » par la France : ce guide ne recommande pas de s'y rendre.",
     ],
     boxes=[dict(h="Où dormir", rows=[("Hôtel Tata Somba", "L'hôtel historique de la ville, inspiré de l'architecture des tata."), ("Le Bélier", "Adresse bien notée par les voyageurs, quartier Ourbouga.")]), dict(h="Pendjari", dark=True, text="Bientôt, peut-être : un parc d'exception, à ne visiter que si les conseils officiels l'autorisent à nouveau.")],
     videos=["l0j8MtJV6Iw"]),

dict(type="practical", chapter="Natitingou", title="Natitingou pratique", map="maps/natitingou.png",
     points=[("Musée régional", "Musée régional de Natitingou"), ("Chutes de Kota", "Chutes de Kota"), ("Koussoukoingou", "Koussoukoingou"), ("Boukoumbé", "Boukoumbé"), ("Hôtel Tata Somba", "Hôtel Tata Somba Natitingou"), ("Taneka Koko", "Tanéka Koko Copargo")],
     boxes=[
       dict(h="Y aller", text="Plus de 500 km de Cotonou, soit une longue journée de route via Dassa-Zoumè et Djougou. Ne roulez pas de nuit. Faites étape à Dassa ou à Djougou."),
       dict(h="Sur place", text="Un guide local est indispensable pour les villages somba et les cascades ; il connaît les familles, les règles et l'état des pistes. Informez vos proches de vos déplacements."),
       dict(h="Quand venir", text="De novembre à février pour la fraîcheur relative et les pistes sèches ; de juillet à septembre pour des cascades à plein débit."),
       dict(h="Sécurité", dark=True, text="Zone orange pour la France (« déconseillée sauf raison impérative ») au 21/04/2026. Vérifiez la situation la veille du départ."),
     ],
     videos=["-R2AyqJJTpU", "vcyFBNmpGUk"]),

# ---------------------------------------------------------------- NIKKI
dict(type="compact", chapter="Nikki", num=11, title="Nikki", region="Borgou · à 115 km à l'est de Parakou",
     photo="nik_hero", minimap="maps/mini_nikki.svg",
     lede="Des centaines de cavaliers en tenue d'apparat, des tambours sacrés et un empereur : la Gaani est la fête identitaire des peuples baatonu et boo.",
     body=[
       "Siège de l'un des plus anciens royaumes du Nord, Nikki accueille chaque année la Gaani, qui célèbre l'unité des Baatonu, des Boo et de leurs voisins. Pendant trois jours, les princes wassangari font la démonstration de leur art équestre devant l'empereur : courses, ruades et voltes au rythme des tambours.",
       "La date suit le calendrier musulman (la fête est née d'une adaptation locale du Mawlid) et recule donc d'environ onze jours chaque année. Depuis 2026, l'État organise la fête, qui dispose d'une nouvelle arène de 3 500 places.",
     ],
     warn="<b>Sécurité.</b> Nikki se trouve dans la bande Kandi – Tchaourou classée « déconseillée sauf raison impérative » par la France ; la frontière nord-est avec le Nigeria est « formellement déconseillée » jusqu'aux environs de Nikki (21/04/2026). Ne voyagez qu'avec un organisateur reconnu.",
     boxes=[dict(h="Repères", rows=[("Gaani 2026", "Du 25 au 27 août : tambours sacrés, grande parade équestre, audience royale (Kayessi)"), ("Gaani 2027", "Date non annoncée ; probablement mi-août"), ("Dormir", "Offre très limitée : base conseillée à Parakou")])],
     videos=["elhkG0RJjCc", "5-24egLhB1E"]),

# ---------------------------------------------------------------- KÉTOU
dict(type="compact", chapter="Kétou", num=12, title="Kétou", region="Plateau · à 140 km au nord-est de Cotonou, près du Nigeria",
     photo="ket_hero", minimap="maps/mini_ketou.svg",
     lede="L'une des plus anciennes cités yoruba, liée par son histoire à Ilé-Ifè. On y entre encore par la porte qui fut l'unique accès au royaume.",
     body=[
       "La porte d'Akaba Idena, dite « magique », fermait autrefois l'enceinte fortifiée de la ville ; la tradition lui prête le pouvoir de repousser les ennemis. Elle abrite aujourd'hui un petit musée. Le palais royal et le grand marché complètent la visite.",
       "Kétou est aussi une terre de Gèlèdè : les masques y sortent lors des grandes cérémonies, et Bénin TV y a consacré un reportage en août 2026. Une étape idéale pour qui veut comprendre le monde yoruba au Bénin.",
     ],
     boxes=[dict(h="Repères", rows=[("À voir", "Porte d'Akaba Idena, palais royal, marché"), ("Y aller", "Environ 140 km de Cotonou par Pobè, 2 h 30 à 3 heures"), ("Dormir", "Offre limitée : visite à la journée depuis Porto-Novo")])],
     videos=["a9oYN30EJc8", "pnREXoxbWCQ"]),
]

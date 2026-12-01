CH = "Ouidah"

PAGES = [
dict(type="opener", chapter=CH, num=2, title="Ouidah", region="Atlantique · à 40 km à l'ouest de Cotonou",
     photo="oui_porte_hero", minimap="maps/mini_ouidah.svg",
     lede="Quatre kilomètres de piste de sable entre une ancienne place de vente aux enchères et l'océan. Ouidah est à la fois un lieu de mémoire de la traite et la capitale vivante du vodun.",
     body=[
       "Ancien comptoir du royaume de Xwéda, puis port négrier majeur du golfe de Guinée, Ouidah a vu partir des centaines de milliers de captifs vers les Amériques. La ville l'assume : on la visite à pied, en suivant la Route de l'Esclave jusqu'à la Porte du Non-Retour.",
       "Mais Ouidah n'est pas une ville-musée. Face à la basilique, le temple des Pythons reçoit toujours les fidèles ; dans la forêt de Kpassè, les divinités côtoient les sculptures contemporaines. Et chaque mois de janvier, les Vodun Days attirent des foules venues du monde entier.",
     ],
     facts=[("À ne pas manquer", "La Route de l'Esclave, à pied, avec un guide"),
            ("Le grand rendez-vous", "Vodun Days, du 2 au 9 janvier 2027"),
            ("Bientôt", "Navire-musée L'Aurore, musée de la mémoire, Marina"),
            ("Combien de temps", "1 jour ; 2 pendant les Vodun Days")]),

dict(type="places", chapter=CH, title="À voir absolument", cols=3, items=[
  dict(name="La Route de l'Esclave", tag="Parcours de mémoire · 4 km", photo="oui_route",
       place="Mémorial de Zoungbodji Ouidah",
       text="Le chemin suivi par les captifs, de la place des enchères (place Chacha) jusqu'à la plage. Le long de la piste : l'arbre de l'oubli, autour duquel on faisait tourner les hommes pour effacer leur mémoire, le site de Zomaï et le mémorial de Zoungbodji, avant le dernier kilomètre vers l'océan.",
       info="Accès libre ; un guide local rend le parcours beaucoup plus parlant. Le parcours figure sur la liste indicative du patrimoine mondial de l'UNESCO."),
  dict(name="La Porte du Non-Retour", tag="Monument · plage de Ouidah", photo="oui_porte",
       place="Porte du Non-Retour Ouidah",
       text="Érigée en 1995 à l'initiative de l'UNESCO, l'arche de béton et de bronze marque l'endroit où les captifs étaient embarqués. Elle est aujourd'hui au cœur d'un vaste chantier : marina, hôtels et un navire-musée sont en construction tout autour.",
       info="Accès libre. Lieu de la grande célébration des Vodun Days."),
  dict(name="Le temple des Pythons et la basilique", tag="Lieux de culte face à face", photo="oui_pythons",
       place="Temple des Pythons Ouidah",
       text="Le temple de Dangbé abrite des dizaines de pythons royaux, animal sacré à Ouidah. En face, la basilique de l'Immaculée-Conception. Ces deux lieux de culte qui se font face résument la ville mieux que tout discours.",
       info="Visite guidée du temple payante sur place ; on peut tenir un python sous la surveillance d'un gardien.", links=[("Basilique", "MAPS:Basilique de l'Immaculée Conception Ouidah")]),
]),

dict(type="places", chapter=CH, title="Ouidah, entre art et chantiers", cols=4, items=[
  dict(name="La forêt sacrée de Kpassè", tag="Forêt sacrée", photo="oui_kpasse", place="Forêt sacrée de Kpassè Ouidah",
       text="Selon la tradition, le roi Kpassè s'y serait métamorphosé en arbre. La forêt est ouverte aux non-initiés : sentiers ombragés, divinités vodun et sculptures d'artistes contemporains.",
       info="Visite guidée sur place."),
  dict(name="Le musée de la Fondation Zinsou", tag="Art contemporain · Villa Ajavon", photo="oui_zinsou", place="Fondation Zinsou Ouidah Villa Ajavon",
       text="Dans une villa afro-brésilienne restaurée, la Fondation Zinsou présente sa collection d'art contemporain africain. Son « Jardin d'Essai » a ouvert une nouvelle saison en novembre 2025.",
       info="Horaires à vérifier auprès de la Fondation.", links=[("fondation-zinsou.org", "https://www.fondation-zinsou.org/")]),
  dict(name="Le navire-musée « L'Aurore »", tag="Musée immersif", photo="oui_aurore", flag="soon", place="Porte du Non-Retour Ouidah",
       text="Une réplique grandeur nature d'un navire négrier du XVIIe siècle, installée dans un lagon près de la Porte du Non-Retour, pour faire revivre la traversée. Le premier navire-musée d'Afrique, selon ses promoteurs.",
       info="Ouverture annoncée « prochainement » (avril 2026), sans date officielle."),
  dict(name="Le Fort portugais", tag="Musée de la mémoire", photo="oui_fort", flag="soon", place="Fort Portugais de Ouidah",
       text="Bâti en 1721 par les Portugais, le fort São João Baptista d'Ajudá abritait le musée d'histoire de Ouidah. Il est en réhabilitation pour accueillir le futur Musée international de la mémoire et de l'esclavage.",
       info="En travaux au 1er décembre 2026 ; pas de date d'ouverture annoncée."),
]),

dict(type="feature", chapter=CH, title="Vodun Days", photo="oui_vodun", rev=True,
     kicker="Festival · Ouidah · janvier",
     h="Huit jours pour comprendre le vodun",
     lede="Processions, masques, chants et concerts géants : chaque mois de janvier, Ouidah devient la capitale mondiale du vodun.",
     paras=[
       "Né de la fête nationale du vodun, célébrée chaque 10 janvier depuis les années 1990, l'événement a été repensé en 2024 sous le nom de Vodun Days. Au programme : la grande cérémonie vodun, des processions dans les places et couvents du centre historique, des spectacles dans l'arène de Ouidah, un village d'artisans et de gastronomie, et des concerts devant la Porte du Non-Retour.",
       "L'édition 2026 (8-10 janvier) a réuni Angélique Kidjo, Davido et Meiway en concert ; le gouvernement attendait plus de deux millions de visiteurs et participants, une estimation officielle et non un comptage. Pour 2027, le festival passe à huit jours.",
     ],
     boxes=[dict(h="Prochaine édition (confirmée)", rows=[("Dates", "Du 2 au 9 janvier 2027"), ("Jours fériés", "Jeudi 7 et vendredi 8 janvier 2027"), ("Lieux", "Centre historique, arène, Porte du Non-Retour"), ("Conseil", "Réservez l'hébergement des mois à l'avance, ou logez à Cotonou")])],
     videos=["aaapmbWY45s", "5LtKnkKZKfU"]),

dict(type="lists", chapter=CH, title="Dormir et manger", groups=[
  dict(h="Où dormir", intro="Notes Google relevées le 1er décembre 2026.", entries=[
    dict(n="Casa Del Papa Resort & Spa", t="Resort · bord de mer", p="Entre lagune et océan, à l'écart de la ville : piscine, jardins et plage privée.", place="Casa Del Papa Resort Ouidah"),
    dict(n="Native Hotel", t="Hôtel-boutique · avenue de France", p="Décor contemporain inspiré du patrimoine béninois, au cœur de la ville historique.", place="Native Hotels Ouidah"),
    dict(n="Dhawa Ouidah", t="Hôtel 4 étoiles · Djègbadji", p="132 chambres sur 23 hectares entre océan et mangroves, spa et piscine. Ouverture annoncée au printemps 2027 sur le site de l'hôtel.", place="Dhawa Ouidah", flag="soon", links=[("dhawa.com", "https://www.dhawa.com/benin/ouidah")]),
  ]),
  dict(h="Où manger", intro="Les trois tables les mieux notées de la ville.", entries=[
    dict(n="Kolè", t="Cuisine traditionnelle · près de Kpassè", p="Cuisine béninoise de tradition ; on peut passer en cuisine et participer à la préparation des plats.", place="Kolè Ouidah restaurant"),
    dict(n="Alôzô", t="Terrasse-restaurant", p="L'autre adresse plébiscitée par les voyageurs, en centre-ville.", place="Alozo Terrasse Ouidah"),
    dict(n="Hakuna Matata", t="Grillades · Route de l'Esclave", p="Halte pratique sur le parcours de mémoire ; repas à partir de 5 000 FCFA selon un créateur de contenu.", place="Hakuna Matata Ouidah restaurant"),
    dict(n="Le village des Vodun Days", t="Pendant le festival", p="En janvier, le village du festival rassemble les stands de gastronomie de tout le pays."),
  ]),
]),

dict(type="practical", chapter=CH, title="Ouidah pratique", map="maps/ouidah.png",
     points=[("Place Chacha", "Place Chacha Ouidah"), ("Temple des Pythons", "Temple des Pythons Ouidah"), ("Basilique", "Basilique de l'Immaculée Conception Ouidah"), ("Forêt de Kpassè", "Forêt sacrée de Kpassè Ouidah"), ("Fondation Zinsou", "Fondation Zinsou Ouidah Villa Ajavon"), ("Fort portugais", "Fort Portugais de Ouidah"), ("Arbre de l'oubli", "The tree of oblivion Ouidah"), ("Mémorial de Zoungbodji", "Mémorial de Zoungbodji Ouidah"), ("Porte du Non-Retour", "Porte du Non-Retour Ouidah")],
     boxes=[
       dict(h="Y aller", text="À 40 km de Cotonou par la route des Pêches ou la route nationale : environ une heure. Taxi, voiture avec chauffeur ou excursion organisée."),
       dict(h="Se déplacer", text="Le centre historique se visite à pied. Pour la Route de l'Esclave (4 km jusqu'à la plage), prévoyez une voiture ou un guide motorisé pour le retour."),
       dict(h="Quand venir", text="Toute l'année en saison sèche (novembre à mars). Pour les Vodun Days, du 2 au 9 janvier 2027 : réservez très tôt."),
       dict(h="Bon à savoir", text="Demandez toujours l'autorisation avant de photographier une cérémonie ou un adepte. Certains couvents sont interdits aux non-initiés."),
     ],
     videos=["XWhK2HQaugk", "sKqq9P5hMAo", "vYVRlbQlSg4"]),
]

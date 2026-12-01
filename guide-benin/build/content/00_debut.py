TOC = [("Cotonou", 1), ("Ouidah", 2), ("Porto-Novo", 3), ("Abomey", 4), ("Ganvié · Abomey-Calavi", 5), ("Grand-Popo", 6),
       ("Possotomè", 7), ("Dassa-Zoumè", 8), ("Savalou", 9), ("Natitingou", 10), ("Nikki", 11), ("Kétou", 12)]

PAGES = [
dict(type="cover", photo="cover", kicker="Le guide immersif · Édition 2027",
     title="Bénin", sub="Douze villes, du littoral atlantique aux monts de l'Atacora",
     list="Cotonou · Ouidah · Porto-Novo · Abomey · Ganvié · Grand-Popo · Possotomè · Dassa-Zoumè · Savalou · Natitingou · Nikki · Kétou",
     edition="Informations vérifiées le 1er décembre 2026"),

dict(type="html", title="Avant de partir", chapter="Sommaire", html="""
<div class="cols2" style="grid-template-columns: 640px 1fr">
 <div class="prose">
  <div class="kicker">Éditorial</div>
  <h3 style="font-size:38px;margin:8px 0 14px">Un pays qu'on croit connaître</h3>
  <div class="lede">On réduit souvent le Bénin à trois images : la Porte du Non-Retour, les pythons de Ouidah, les pilotis de Ganvié. Elles sont dans ce guide. Mais le pays est bien plus vaste.</div>
  <p>Il y a les palais de terre d'Abomey et les guerrières qui ont inspiré la statue géante de Cotonou. Il y a la mosquée-église de Porto-Novo, les collines de granit de Dassa-Zoumè, les châteaux de terre de l'Atacora. Il y a les fêtes : les Vodun Days en janvier, les masques en juillet, l'igname et les cavaliers de la Gaani en août, l'afrobeat de WeLovEya en décembre.</p>
  <p>Ce guide est organisé par villes. Chaque chapitre réunit tout ce qu'il faut pour y séjourner : lieux à voir, sorties, festivals, hôtels, restaurants, carte et vidéos à scanner. Les adresses ont été vérifiées sur leur fiche Google Maps, les dates de festivals auprès des organisateurs ou de la presse béninoise, et les consignes de sécurité auprès des autorités consulaires.</p>
  <p class="muted" style="font-size:12.5px">Repères : <span class="flag soon">Bientôt</span> lieu annoncé mais pas encore ouvert. Les prix cités par des créateurs de contenu sont signalés comme tels. Les liens et QR codes sont cliquables dans la version numérique.</p>
 </div>
 <div>
  <div class="kicker" style="margin-bottom:12px">Sommaire</div>
  <div class="toc">
   <div><span>Le Bénin en bref</span><span>3</span></div>
   <div><span>Informations pratiques</span><span>5</span></div>
   {CHAPTERS}
   <div><span>Circuits</span><span>{P_CIRC}</span></div>
   <div><span>Infos utiles, crédits</span><span>{P_FIN}</span></div>
  </div>
 </div>
</div>"""),

dict(type="html", title="Le Bénin en bref", chapter="Introduction", html="""
<div class="cols2" style="grid-template-columns: 560px 1fr; gap:56px">
 <div style="position:relative"><img src="maps/benin_cities.svg" style="height:700px;display:block;margin:auto" alt=""></div>
 <div class="prose">
  <div class="kicker">Un pays tout en longueur</div>
  <h3 style="font-size:36px;margin:8px 0 12px">De la lagune au Sahel, 700 kilomètres de contrastes</h3>
  <div class="lede">Le Bénin s'étire sur environ 700 km, entre le golfe de Guinée et le fleuve Niger. En une semaine de route, on passe des cocotiers de la côte aux savanes et aux montagnes du Nord.</div>
  <p><b>Au Sud</b>, la côte des lagunes concentre les grandes villes et l'histoire de la traite : Cotonou, Porto-Novo, Ouidah, Grand-Popo, et les cités lacustres de Ganvié et des Aguégués. C'est aussi le berceau du vodun, religion reconnue et célébrée par une fête nationale.</p>
  <p><b>Au Centre</b>, le plateau d'Abomey garde les palais du royaume du Danxomè, puis apparaissent les collines de granit de Dassa-Zoumè et de Savalou.</p>
  <p><b>Au Nord</b>, l'Atacora dresse ses reliefs et ses tata somba, tandis que le Borgou perpétue les traditions équestres des princes wassangari.</p>
  <div class="box"><h4>Repères</h4><table>
   <tr><td>Capitale</td><td>Porto-Novo (capitale officielle) ; Cotonou, siège du gouvernement</td></tr>
   <tr><td>Langue officielle</td><td>Français ; fon, yoruba, bariba, dendi et des dizaines d'autres langues</td></tr>
   <tr><td>Monnaie</td><td>Franc CFA (XOF), parité fixe : 1 € = 655,957 FCFA</td></tr>
   <tr><td>Fuseau horaire</td><td>UTC+1, pas de changement d'heure</td></tr>
   <tr><td>Électricité</td><td>220 V, prises de type C et E</td></tr>
  </table></div>
 </div>
</div>"""),

dict(type="feature", chapter="Introduction", title="Un pays en mouvement", photo="intro_change", rev=False,
     kicker="Ce qui a changé",
     h="Le Bénin a décidé de miser sur le tourisme",
     lede="En quelques années, le pays s'est doté de nouveaux monuments, de grands festivals et d'une marque : « Bénin, un monde de splendeurs ».",
     paras=[
       "Depuis 2022, Cotonou a vu naître la Place de l'Amazone, le Jardin Mathieu Kérékou et un front de mer réaménagé. Les Vodun Days (Ouidah), le Festival des Masques (Porto-Novo) et la Gaani (Nikki), désormais organisés avec l'appui de l'État, sont devenus de grands rendez-vous internationaux.",
       "D'autres chantiers sont en cours : musée des Rois et des Amazones à Abomey, musée de la mémoire et de l'esclavage à Ouidah, musée d'art contemporain à Cotonou, marina de Ouidah et station balnéaire d'Avlékété. Ce guide signale chacun de ces projets par la mention « Bientôt » et ne les présente jamais comme visitables avant leur ouverture.",
     ],
     boxes=[dict(h="À voir avant de partir", text="Deux documentaires pour s'imprégner du pays : « Bénin, une autre Afrique » (Échappées belles) et « Cotonou, Ouidah, Ganvié » (TV5MONDE).")],
     videos=["OeTbVmQ7azo", "7hvqxD8VZf0"]),

dict(type="html", title="Informations pratiques", chapter="Préparer son voyage", html="""
<div class="cols3">
 <div class="prose">
  <h3>Entrer au Bénin</h3>
  <p><b>E-visa obligatoire</b> avant le départ pour la plupart des voyageurs (certaines nationalités, notamment africaines, en sont dispensées : vérifiez votre cas), à demander exclusivement sur le portail officiel <a class="btn" href="https://evisa.bj/">evisa.bj ↗</a>. Trois formules : 30 jours entrée simple, 30 jours entrées multiples, 90 jours entrées multiples. Les tarifs officiels s'affichent au moment de la demande ; méfiez-vous des sites intermédiaires, plus chers.</p>
  <p><b>Passeport</b> valable au moins six mois après la date d'arrivée.</p>
  <p><b>Fièvre jaune</b> : la vaccination est <b>obligatoire</b> pour entrer au Bénin (France Diplomatie). Le vaccin est valable à vie.</p>
  <p><b>Paludisme</b> : le Bénin est une zone d'endémie. Consultez un médecin ou un centre de vaccinations internationales avant le départ pour un traitement préventif, et protégez-vous des moustiques le soir.</p>
  <p><b>Assurance</b> : indispensable, rapatriement compris.</p>
 </div>
 <div class="prose">
  <h3>Sur place</h3>
  <p><b>Argent</b> : franc CFA. Retraits aux distributeurs des banques dans les grandes villes ; espèces indispensables hors de Cotonou. Préférez les distributeurs situés à l'intérieur des agences.</p>
  <p><b>Se déplacer</b> : voiture avec chauffeur pour les circuits, VTC à Cotonou (Gozem), taxis collectifs entre les villes. La France déconseille les taxis-motos (zémidjans) en raison des accidents fréquents, et recommande de ne pas circuler de nuit.</p>
  <p><b>Téléphone</b> : cartes SIM locales disponibles avec une pièce d'identité.</p>
  <p><b>Photographier</b> : demandez toujours l'autorisation, surtout lors des cérémonies vodun. Il est interdit de photographier les installations militaires.</p>
  <p><b>Baignade</b> : déconseillée sur tout le littoral (barre, courants violents). La plage d'El Dorado, à Cotonou, protégée par des brise-lames, est la seule citée comme exception par les autorités belges.</p>
 </div>
 <div class="prose">
  <h3>Quand partir ?</h3>
  <p><b>Novembre à mars</b> : saison sèche, la meilleure période pour tout le pays. L'harmattan, vent sec venu du Sahara, voile parfois le ciel de décembre à février.</p>
  <p><b>Avril à juillet</b> : grande saison des pluies au Sud. <b>Août</b> : petite saison sèche sur la côte et mois des grandes fêtes (Masques, igname, Gaani, pèlerinage de Dassa).</p>
  <p><b>Septembre à novembre</b> : nouvelles pluies au Sud ; au Nord, la saison des pluies dure de juin à octobre et rend certaines pistes difficiles.</p>
  <div class="box dark"><h4>Sécurité : ce qu'il faut savoir</h4>
   Le Sud et le Centre du pays sont en « vigilance renforcée » pour la France. Le Nord est plus sensible : Natitingou, Boukoumbé, Tanguiéta et la bande Kandi – Tchaourou (dont Nikki) sont « déconseillés sauf raison impérative », et les parcs de la Pendjari et du W « formellement déconseillés » (France, 21/04/2026). Consultez les conseils de votre pays avant le départ et inscrivez-vous auprès de votre ambassade (Ariane pour les Français).
  </div>
 </div>
</div>"""),

dict(type="html", title="Le calendrier des grands rendez-vous", chapter="Préparer son voyage", html="""
<p class="muted" style="font-size:14px;margin-bottom:16px;max-width:1100px">Les festivals sont présentés en détail dans le chapitre de leur ville. « Confirmé » signifie que les dates ont été annoncées officiellement ; sinon, la période indiquée est la période habituelle.</p>
<div class="cal">
 <div class="m"><h4>Janvier</h4><p><b>Vodun Days</b>, Ouidah<br><small>Du 2 au 9 janvier 2027 · confirmé · ch. 2</small></p><p><b>Fête nationale du vodun</b><br><small>Jours fériés les 7 et 8 janvier 2027</small></p></div>
 <div class="m"><h4>Février – avril</h4><p><b>Saison sèche</b> : la meilleure période pour le Nord et les circuits.</p></div>
 <div class="m"><h4>Mai – juin</h4><p><b>Nonvitcha</b>, Grand-Popo<br><small>Dimanche de Pentecôte, soit le 16 mai 2027 (calculé) · ch. 6</small></p><p><b>Fête de la musique</b><br><small>21 juin, dans tout le pays</small></p></div>
 <div class="m"><h4>Juillet</h4><p><b>Festival des Masques</b>, Porto-Novo<br><small>Fin juillet ou début août · dates 2027 non annoncées · ch. 3</small></p></div>
 <div class="m"><h4>Août</h4><p><b>Fête de l'igname</b>, Savalou<br><small>Autour du 15 août · ch. 9</small></p><p><b>Pèlerinage marial</b>, Dassa-Zoumè<br><small>Fin août · ch. 8</small></p><p><b>Gaani</b>, Nikki<br><small>Calendrier musulman, vers la mi-août en 2027 · ch. 11</small></p></div>
 <div class="m"><h4>Novembre – décembre</h4><p><b>SIMA</b>, Cotonou<br><small>Novembre · ch. 1</small></p><p><b>WeLovEya</b>, Cotonou<br><small>26 et 27 décembre 2026 · confirmé · ch. 1</small></p></div>
</div>
<div class="box" style="margin-top:22px;max-width:1100px"><h4>Bon à savoir</h4>Le 1er août (fête de l'Indépendance) est férié. Pendant les grands festivals, les hôtels de Ouidah, Porto-Novo et Nikki sont pris d'assaut : réservez plusieurs mois à l'avance ou logez à Cotonou et Parakou.</div>
"""),
]

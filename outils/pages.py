"""Génère les pages thématiques (3 thèmes x 4 langues) dans site/.

Usage : python3 outils/pages.py site
"""
import sys, json, html

OUT = sys.argv[1]
DOMAIN = 'https://appartement-pyrenees-aspin.netlify.app'
MAIL = 'frederic.joly@ethikk-immo.fr'
TEL = '+33615535199'
HOME = {'fr': 'index.html', 'en': 'en.html', 'es': 'es.html', 'it': 'it.html', 'de': 'de.html', 'ru': 'ru.html', 'hi': 'hi.html'}
MENU = {
 'fr': ('Menu', 'Activités', 'Idées de séjour', 'Infos pratiques', 'Questions'),
 'en': ('Menu', 'Activities', 'Holiday ideas', 'Practical info', 'FAQ'),
 'es': ('Menú', 'Actividades', 'Ideas de estancia', 'Información práctica', 'Preguntas'),
 'it': ('Menu', 'Attività', 'Idee di soggiorno', 'Info pratiche', 'Domande'),
 'de': ('Menü', 'Aktivitäten', 'Reiseideen', 'Praktische Infos', 'Fragen'),
 'ru': ('Меню', 'Активный отдых', 'Идеи для отдыха', 'Полезная информация', 'Вопросы'),
 'hi': ('मेन्यू', 'गतिविधियाँ', 'यात्रा के सुझाव', 'उपयोगी जानकारी', 'प्रश्न'),
}
NAMES = {'fr': 'Français', 'en': 'English', 'es': 'Español', 'it': 'Italiano', 'de': 'Deutsch', 'ru': 'Русский', 'hi': 'हिन्दी'}
LOCALE = {'fr': 'fr_FR', 'en': 'en_GB', 'es': 'es_ES', 'it': 'it_IT', 'de': 'de_DE', 'ru': 'ru_RU', 'hi': 'hi_IN'}
LANGS = ['fr', 'en', 'es', 'it', 'de', 'ru', 'hi']

SLUGS = {
  'pele': {'fr': 'pelerinage-lourdes-hebergement-groupe.html', 'en': 'en-lourdes-pilgrimage-group-accommodation.html',
           'es': 'es-peregrinacion-lourdes-alojamiento-grupo.html', 'it': 'it-pellegrinaggio-lourdes-alloggio-gruppo.html'},
  'ski':  {'fr': 'sejour-ski-famille-pyrenees.html', 'en': 'en-family-ski-holiday-pyrenees.html',
           'es': 'es-vacaciones-esqui-familia-pirineos.html', 'it': 'it-vacanza-sci-famiglia-pirenei.html'},
  'grp':  {'fr': 'hebergement-groupe-pyrenees.html', 'en': 'en-group-accommodation-pyrenees.html',
           'es': 'es-alojamiento-grupos-pirineos.html', 'it': 'it-alloggio-gruppi-pirenei.html'},
}

UI = {
 'fr': dict(back="L'appartement", photos='Photos', map='Voir sur la carte', news='Actualités', book='Réserver', lang='Langue',
            guests='voyageurs', rooms='chambres', baths='salles de bain', area='de surface',
            cta='Demander les disponibilités', faq='Questions fréquentes', gallery="L'appartement en images",
            contact_h='Demandez vos dates', contact_p="La réservation en ligne arrive très bientôt. En attendant, écrivez-nous ou appelez-nous : nous vous répondons rapidement et réservons directement avec vous, 15 % moins cher que sur les plateformes.",
            mail='Nous écrire', tel='06 15 53 51 99', more='Nos idées de séjour', home='Accueil', see_apt="Découvrir l'appartement",
            foot='Hébergement groupe et famille près de Lourdes', hosts='Vos hôtes : Frédéric, Florent et Vincent', addr="8 route d'Argelès, 65100 Aspin-en-Lavedan"),
 'en': dict(back='The apartment', photos='Photos', map='See on the map', news='News', book='Book', lang='Language',
            guests='guests', rooms='bedrooms', baths='bathrooms', area='floor area',
            cta='Ask for availability', faq='Frequently asked questions', gallery='The apartment in pictures',
            contact_h='Ask for your dates', contact_p='Online booking is coming very soon. In the meantime, email or call us: we reply quickly and book directly with you, 15% cheaper than on booking platforms.',
            mail='Email us', tel='+33 6 15 53 51 99', more='Holiday ideas', home='Home', see_apt='Discover the apartment',
            foot='Group and family accommodation near Lourdes', hosts='Your hosts: Frédéric, Florent and Vincent', addr="8 route d'Argelès, 65100 Aspin-en-Lavedan, France"),
 'es': dict(back='El apartamento', photos='Fotos', map='Ver en el mapa', news='Noticias', book='Reservar', lang='Idioma',
            guests='huéspedes', rooms='dormitorios', baths='baños', area='de superficie',
            cta='Consultar disponibilidad', faq='Preguntas frecuentes', gallery='El apartamento en imágenes',
            contact_h='Consulte sus fechas', contact_p='La reserva en línea llegará muy pronto. Mientras tanto, escríbanos o llámenos: le respondemos rápidamente y reservamos directamente con usted, un 15 % más barato que en las plataformas.',
            mail='Escríbanos', tel='+33 6 15 53 51 99', more='Ideas de estancia', home='Inicio', see_apt='Descubrir el apartamento',
            foot='Alojamiento para grupos y familias cerca de Lourdes', hosts='Sus anfitriones: Frédéric, Florent y Vincent', addr="8 route d'Argelès, 65100 Aspin-en-Lavedan, Francia"),
 'it': dict(back="L'appartamento", photos='Foto', map='Vedi sulla mappa', news='Notizie', book='Prenota', lang='Lingua',
            guests='ospiti', rooms='camere', baths='bagni', area='di superficie',
            cta='Chiedi la disponibilità', faq='Domande frequenti', gallery="L'appartamento in immagini",
            contact_h='Chiedeteci le vostre date', contact_p='La prenotazione online arriverà a breve. Nel frattempo, scriveteci o chiamateci: rispondiamo rapidamente e prenotiamo direttamente con voi, il 15% in meno rispetto alle piattaforme.',
            mail='Scriveteci', tel='+33 6 15 53 51 99', more='Idee di soggiorno', home='Home', see_apt="Scopri l'appartamento",
            foot='Alloggio per gruppi e famiglie vicino a Lourdes', hosts='I vostri host: Frédéric, Florent e Vincent', addr="8 route d'Argelès, 65100 Aspin-en-Lavedan, Francia"),
}

THEMES = {
 'pele': {
  'photo': '0388', 'gallery': ['0391', '0396', '0378', '0404'],
  'fr': dict(
   menu='Pèlerinage en groupe',
   title='Hébergement pour pèlerinage en groupe à Lourdes – 10 personnes',
   desc="Appartement de 120 m² pour groupes de pèlerins à 10 min du Sanctuaire de Lourdes : 10 personnes, 3 chambres avec salle de bain, grande table, parking pour plusieurs voitures. Réservation directe.",
   h1='Un hébergement de groupe pour votre <em>pèlerinage à Lourdes</em>',
   lead="Paroisse, aumônerie, famille ou groupe d'amis : jusqu'à 10 pèlerins réunis dans un grand appartement de 120 m² à Aspin-en-Lavedan, à environ 10 minutes en voiture du Sanctuaire Notre-Dame de Lourdes.",
   why_h='Pourquoi loger ici pendant votre pèlerinage',
   why=[('Tout le groupe ensemble', "Trois chambres, chacune avec sa salle de bain et ses WC : chacun garde son intimité, mais le groupe vit sous le même toit."),
        ('Des temps de partage', "Une grande table pour 10, une cuisine ouverte et un salon cosy pour les repas, les temps de prière ou les veillées après les célébrations."),
        ('Au calme, près du Sanctuaire', "Un village paisible au pied des Pyrénées, à environ 10 minutes en voiture de la Grotte, loin de l'agitation du centre-ville."),
        ('Pratique pour un groupe', "Parking gratuit pour plusieurs voitures, arrêt du bus Lio 965 à 100 m, arrivée autonome par digicode à partir de 16 h.")],
   info_h='Vivre le Sanctuaire au rythme du groupe',
   info=["D'avril à fin octobre, la procession mariale aux flambeaux a lieu chaque soir à 21 h. En 2026, elle s'est tenue du 5 avril au 1er novembre. En hiver, la Grotte de Massabielle est ouverte de 7 h à 22 h.",
         "Pour organiser des célébrations ou des activités en groupe, le Sanctuaire met à disposition des organisateurs de pèlerinages un portail dédié, le portail OPAL. Les horaires changent selon les saisons : consultez le programme du Sanctuaire avant votre venue.",
         "Entre deux temps forts, la vallée offre de belles respirations : le funiculaire du Pic du Jer au-dessus de Lourdes, le village et l'abbatiale de Saint-Savin, ou une balade sur la voie verte des Gaves."],
   faq=[("À quelle distance se trouve le Sanctuaire ?", "Environ 10 minutes en voiture. L'arrêt du bus Lio 965 est à 100 m de l'appartement, et la gare de Lourdes à environ 10 minutes en taxi."),
        ("L'appartement est-il adapté aux personnes à mobilité réduite ?", "L'appartement est au 1er étage, sans ascenseur. Il ne convient donc pas aux personnes qui ne peuvent pas monter un escalier : contactez-nous pour en parler avant de réserver."),
        ("Combien de pèlerins peut-on accueillir ?", "Jusqu'à 10 personnes, réparties dans 3 chambres qui ont chacune leur salle de bain avec WC."),
        ("Peut-on préparer les repas sur place ?", "Oui, la grande cuisine ouverte est équipée et la table du séjour accueille 10 personnes.")]),
  'en': dict(
   menu='Group pilgrimage',
   title='Group pilgrimage accommodation in Lourdes – sleeps 10',
   desc='120 m² apartment for pilgrim groups 10 min from the Sanctuary of Lourdes: sleeps 10, 3 bedrooms with private bathrooms, large dining table, parking for several cars. Book direct.',
   h1='Group accommodation for your <em>pilgrimage to Lourdes</em>',
   lead='Parish, chaplaincy, family or friends: up to 10 pilgrims together in a large 120 m² apartment in Aspin-en-Lavedan, about 10 minutes by car from the Sanctuary of Our Lady of Lourdes.',
   why_h='Why stay here for your pilgrimage',
   why=[('The whole group together', 'Three bedrooms, each with its own bathroom and WC: everyone keeps their privacy while the group lives under one roof.'),
        ('Time to share', 'A table for 10, an open kitchen and a cosy lounge for meals, prayer or evening gatherings after the celebrations.'),
        ('Peaceful, close to the Sanctuary', 'A quiet village at the foot of the Pyrenees, about 10 minutes by car from the Grotto, away from the bustle of the town centre.'),
        ('Practical for groups', 'Free parking for several cars, Lio 965 bus stop 100 m away, self check-in with a door code from 4 pm.')],
   info_h='Experience the Sanctuary at your group\'s pace',
   info=['From April to the end of October, the Marian torchlight procession takes place every evening at 9 pm. In 2026 it ran from 5 April to 1 November. In winter, the Grotto of Massabielle is open from 7 am to 10 pm.',
         'To arrange celebrations or activities for a group, the Sanctuary provides pilgrimage organisers with a dedicated portal called OPAL. Times vary with the seasons: check the Sanctuary\'s programme before you come.',
         'Between the highlights, the valley offers welcome breaks: the Pic du Jer funicular above Lourdes, the village and abbey church of Saint-Savin, or a walk along the Voie Verte des Gaves greenway.'],
   faq=[('How far is the Sanctuary?', 'About 10 minutes by car. The Lio 965 bus stop is 100 m from the apartment, and Lourdes station is about 10 minutes away by taxi.'),
        ('Is the apartment suitable for people with reduced mobility?', 'The apartment is on the first floor with no lift, so it is not suitable for people who cannot climb stairs: please contact us to discuss before booking.'),
        ('How many pilgrims can stay?', 'Up to 10 people, in 3 bedrooms each with its own bathroom and WC.'),
        ('Can we cook our own meals?', 'Yes, the large open kitchen is equipped and the dining table seats 10.')]),
  'es': dict(
   menu='Peregrinación en grupo',
   title='Alojamiento para peregrinación en grupo en Lourdes – 10 personas',
   desc='Apartamento de 120 m² para grupos de peregrinos a 10 min del Santuario de Lourdes: 10 personas, 3 dormitorios con baño, gran mesa, aparcamiento para varios coches. Reserva directa.',
   h1='Un alojamiento de grupo para su <em>peregrinación a Lourdes</em>',
   lead='Parroquia, capellanía, familia o amigos: hasta 10 peregrinos juntos en un gran apartamento de 120 m² en Aspin-en-Lavedan, a unos 10 minutos en coche del Santuario de Nuestra Señora de Lourdes.',
   why_h='Por qué alojarse aquí durante su peregrinación',
   why=[('Todo el grupo junto', 'Tres dormitorios, cada uno con su baño y aseo: cada uno conserva su intimidad y el grupo vive bajo el mismo techo.'),
        ('Momentos para compartir', 'Una mesa para 10, una cocina abierta y un salón acogedor para las comidas, la oración o las veladas después de las celebraciones.'),
        ('Tranquilo y cerca del Santuario', 'Un pueblo tranquilo al pie de los Pirineos, a unos 10 minutos en coche de la Gruta, lejos del bullicio del centro.'),
        ('Práctico para grupos', 'Aparcamiento gratuito para varios coches, parada del autobús Lio 965 a 100 m, llegada autónoma con código a partir de las 16 h.')],
   info_h='Vivir el Santuario al ritmo del grupo',
   info=['De abril a finales de octubre, la procesión mariana de las antorchas se celebra cada noche a las 21 h. En 2026 tuvo lugar del 5 de abril al 1 de noviembre. En invierno, la Gruta de Massabielle abre de 7 h a 22 h.',
         'Para organizar celebraciones o actividades en grupo, el Santuario ofrece a los organizadores de peregrinaciones un portal específico, el portal OPAL. Los horarios cambian según la temporada: consulte el programa del Santuario antes de venir.',
         'Entre dos momentos fuertes, el valle ofrece buenos respiros: el funicular del Pic du Jer sobre Lourdes, el pueblo y la abadía de Saint-Savin o un paseo por la vía verde de los Gaves.'],
   faq=[('¿A qué distancia está el Santuario?', 'A unos 10 minutos en coche. La parada del autobús Lio 965 está a 100 m del apartamento y la estación de Lourdes a unos 10 minutos en taxi.'),
        ('¿Está adaptado a personas con movilidad reducida?', 'El apartamento está en el primer piso, sin ascensor. No es adecuado para personas que no puedan subir escaleras: contáctenos antes de reservar.'),
        ('¿Cuántos peregrinos pueden alojarse?', 'Hasta 10 personas, en 3 dormitorios con baño y aseo propios.'),
        ('¿Se pueden preparar las comidas?', 'Sí, la gran cocina abierta está equipada y la mesa del salón acoge a 10 personas.')]),
  'it': dict(
   menu='Pellegrinaggio in gruppo',
   title='Alloggio per pellegrinaggio di gruppo a Lourdes – 10 persone',
   desc="Appartamento di 120 m² per gruppi di pellegrini a 10 min dal Santuario di Lourdes: 10 persone, 3 camere con bagno, grande tavolo, parcheggio per più auto. Prenotazione diretta.",
   h1='Un alloggio di gruppo per il vostro <em>pellegrinaggio a Lourdes</em>',
   lead="Parrocchia, cappellania, famiglia o amici: fino a 10 pellegrini insieme in un grande appartamento di 120 m² ad Aspin-en-Lavedan, a circa 10 minuti in auto dal Santuario di Nostra Signora di Lourdes.",
   why_h='Perché alloggiare qui durante il pellegrinaggio',
   why=[('Tutto il gruppo insieme', 'Tre camere, ognuna con il proprio bagno e WC: ognuno mantiene la propria privacy e il gruppo vive sotto lo stesso tetto.'),
        ('Momenti di condivisione', 'Un tavolo per 10, una cucina a vista e un salotto accogliente per i pasti, la preghiera o le veglie dopo le celebrazioni.'),
        ('Tranquillo, vicino al Santuario', 'Un paese tranquillo ai piedi dei Pirenei, a circa 10 minuti in auto dalla Grotta, lontano dalla confusione del centro.'),
        ('Pratico per i gruppi', "Parcheggio gratuito per più auto, fermata dell'autobus Lio 965 a 100 m, arrivo autonomo con codice dalle 16.")],
   info_h='Vivere il Santuario al ritmo del gruppo',
   info=["Da aprile a fine ottobre la processione mariana aux flambeaux si svolge ogni sera alle 21. Nel 2026 si è tenuta dal 5 aprile al 1° novembre. In inverno la Grotta di Massabielle è aperta dalle 7 alle 22.",
         "Per organizzare celebrazioni o attività di gruppo, il Santuario mette a disposizione degli organizzatori di pellegrinaggi un portale dedicato, il portale OPAL. Gli orari cambiano con le stagioni: consultate il programma del Santuario prima di partire.",
         "Tra un momento e l'altro, la valle offre belle pause: la funicolare del Pic du Jer sopra Lourdes, il villaggio e l'abbazia di Saint-Savin o una passeggiata sulla via verde dei Gaves."],
   faq=[('Quanto dista il Santuario?', "Circa 10 minuti in auto. La fermata dell'autobus Lio 965 è a 100 m dall'appartamento e la stazione di Lourdes a circa 10 minuti in taxi."),
        ("L'appartamento è adatto a persone con mobilità ridotta?", "L'appartamento è al primo piano, senza ascensore: non è adatto a chi non può salire le scale. Contattateci prima di prenotare."),
        ('Quanti pellegrini può ospitare?', 'Fino a 10 persone, in 3 camere ognuna con bagno e WC privati.'),
        ('Si possono preparare i pasti?', 'Sì, la grande cucina a vista è attrezzata e il tavolo della sala da pranzo accoglie 10 persone.')]),
 },
 'ski': {
  'photo': '0410', 'gallery': ['0383', '0386', '0403', '0401'],
  'fr': dict(
   menu='Ski en famille',
   title='Séjour ski en famille dans les Pyrénées – appartement 10 personnes près de Lourdes',
   desc="Appartement de 120 m² pour un séjour ski en famille dans les Pyrénées : Hautacam à 30 min, Luz Ardiden et Cauterets à 40 min. 10 personnes, 3 chambres avec salle de bain, parking gratuit.",
   h1='Un séjour ski en famille <em>au pied des Pyrénées</em>',
   lead="Un grand appartement chaleureux pour 10 personnes à Aspin-en-Lavedan, entre Lourdes et Argelès-Gazost, pour rayonner chaque jour vers les stations de la vallée.",
   why_h='Pourquoi choisir cet appartement pour le ski',
   why=[('Plusieurs stations à portée', "Hautacam à environ 30 minutes, Luz Ardiden et Cauterets à environ 40 minutes, le Grand Tourmalet à environ 1 h de route."),
        ('Toute la famille réunie', "Trois chambres avec chacune leur salle de bain : parents, enfants et grands-parents ont chacun leur espace."),
        ('Des soirées au chaud', "Grand salon cosy, cuisine ouverte et table pour 10 pour se retrouver après les pistes. L'appartement est climatisé."),
        ('Pratique au quotidien', "Parking gratuit pour plusieurs voitures et arrivée autonome par digicode à partir de 16 h, même après une journée de route.")],
   info_h='Les stations près de l\'appartement',
   info=["Hautacam, la plus proche, est une station familiale perchée à 1 500 m au-dessus d'Argelès-Gazost. On y trouve une vingtaine de pistes, du ski de fond, des raquettes et sa célèbre Mountain Luge, une luge sur rails accessible dès 3 ans.",
         "Luz Ardiden offre environ 60 km de pistes jusqu'à 2 500 m d'altitude. Cauterets et le Grand Tourmalet (La Mongie, Barèges) complètent le choix pour les skieurs confirmés.",
         "Les dates d'ouverture dépendent de l'enneigement : consultez le site de chaque station avant de partir. Chaque semaine, notre rubrique Actualités fait le point sur la saison."],
   faq=[('Quelle est la station la plus proche ?', "Hautacam, à environ 30 minutes de route. C'est une station familiale, idéale pour les débutants et les enfants."),
        ('Combien de personnes peut-on loger ?', "Jusqu'à 10 personnes, dans 3 chambres qui ont chacune leur salle de bain avec WC."),
        ('Y a-t-il un parking ?', "Oui, un parking gratuit sur place pour plusieurs voitures."),
        ('Peut-on arriver tard ?', "Oui, l'arrivée est autonome par digicode et serrure connectée, à partir de 16 h.")]),
  'en': dict(
   menu='Family ski holiday',
   title='Family ski holiday in the Pyrenees – apartment for 10 near Lourdes',
   desc='120 m² apartment for a family ski holiday in the Pyrenees: Hautacam 30 min, Luz Ardiden and Cauterets 40 min. Sleeps 10, 3 bedrooms with private bathrooms, free parking.',
   h1='A family ski holiday <em>at the foot of the Pyrenees</em>',
   lead='A large, welcoming apartment for 10 in Aspin-en-Lavedan, between Lourdes and Argelès-Gazost, from which to head out to the valley\'s ski resorts every day.',
   why_h='Why choose this apartment for skiing',
   why=[('Several resorts within reach', 'Hautacam about 30 minutes away, Luz Ardiden and Cauterets about 40 minutes, Grand Tourmalet about 1 hour by road.'),
        ('The whole family together', 'Three bedrooms, each with its own bathroom: parents, children and grandparents all have their own space.'),
        ('Cosy evenings', 'A large cosy lounge, open kitchen and table for 10 to get together after a day on the slopes. The apartment is air-conditioned.'),
        ('Practical every day', 'Free parking for several cars and self check-in with a door code from 4 pm, even after a long drive.')],
   info_h='The ski resorts near the apartment',
   info=['Hautacam, the closest, is a family resort at 1,500 m above Argelès-Gazost, with around twenty runs, cross-country skiing, snowshoeing and its famous Mountain Luge, a rail toboggan suitable from age 3.',
         'Luz Ardiden offers about 60 km of runs up to 2,500 m. Cauterets and the Grand Tourmalet (La Mongie, Barèges) round out the choice for experienced skiers.',
         'Opening dates depend on snow conditions: check each resort\'s website before you set off. Every week, our News section gives an update on the season.'],
   faq=[('Which resort is closest?', 'Hautacam, about 30 minutes by road. It is a family resort, ideal for beginners and children.'),
        ('How many people can stay?', 'Up to 10 people, in 3 bedrooms each with its own bathroom and WC.'),
        ('Is there parking?', 'Yes, free on-site parking for several cars.'),
        ('Can we arrive late?', 'Yes, check-in is self-service with a door code and smart lock, from 4 pm.')]),
  'es': dict(
   menu='Esquí en familia',
   title='Vacaciones de esquí en familia en los Pirineos – apartamento para 10 cerca de Lourdes',
   desc='Apartamento de 120 m² para unas vacaciones de esquí en familia en los Pirineos: Hautacam a 30 min, Luz Ardiden y Cauterets a 40 min. 10 personas, 3 dormitorios con baño, aparcamiento gratuito.',
   h1='Vacaciones de esquí en familia <em>al pie de los Pirineos</em>',
   lead='Un gran apartamento acogedor para 10 personas en Aspin-en-Lavedan, entre Lourdes y Argelès-Gazost, para salir cada día hacia las estaciones del valle.',
   why_h='Por qué elegir este apartamento para esquiar',
   why=[('Varias estaciones cerca', 'Hautacam a unos 30 minutos, Luz Ardiden y Cauterets a unos 40 minutos, el Grand Tourmalet a 1 h en coche aproximadamente.'),
        ('Toda la familia junta', 'Tres dormitorios, cada uno con su baño: padres, niños y abuelos tienen su propio espacio.'),
        ('Veladas acogedoras', 'Un gran salón, cocina abierta y mesa para 10 para reunirse después de las pistas. El apartamento tiene aire acondicionado.'),
        ('Práctico cada día', 'Aparcamiento gratuito para varios coches y llegada autónoma con código a partir de las 16 h, incluso después de un largo viaje.')],
   info_h='Las estaciones cerca del apartamento',
   info=['Hautacam, la más cercana, es una estación familiar a 1.500 m sobre Argelès-Gazost, con una veintena de pistas, esquí de fondo, raquetas y su famosa Mountain Luge, un trineo sobre raíles accesible desde los 3 años.',
         'Luz Ardiden ofrece unos 60 km de pistas hasta 2.500 m de altitud. Cauterets y el Grand Tourmalet (La Mongie, Barèges) completan la oferta para esquiadores con experiencia.',
         'Las fechas de apertura dependen de la nieve: consulte la web de cada estación antes de salir. Cada semana, nuestra sección Noticias informa sobre la temporada.'],
   faq=[('¿Cuál es la estación más cercana?', 'Hautacam, a unos 30 minutos en coche. Es una estación familiar, ideal para principiantes y niños.'),
        ('¿Cuántas personas pueden alojarse?', 'Hasta 10 personas, en 3 dormitorios con baño y aseo propios.'),
        ('¿Hay aparcamiento?', 'Sí, aparcamiento gratuito para varios coches.'),
        ('¿Se puede llegar tarde?', 'Sí, la llegada es autónoma con código y cerradura inteligente, a partir de las 16 h.')]),
  'it': dict(
   menu='Sci in famiglia',
   title='Vacanza sulla neve in famiglia nei Pirenei – appartamento per 10 vicino a Lourdes',
   desc="Appartamento di 120 m² per una vacanza sulla neve in famiglia nei Pirenei: Hautacam a 30 min, Luz Ardiden e Cauterets a 40 min. 10 persone, 3 camere con bagno, parcheggio gratuito.",
   h1='Una vacanza sulla neve in famiglia <em>ai piedi dei Pirenei</em>',
   lead="Un grande appartamento accogliente per 10 persone ad Aspin-en-Lavedan, tra Lourdes e Argelès-Gazost, da cui partire ogni giorno verso le stazioni della valle.",
   why_h='Perché scegliere questo appartamento per sciare',
   why=[('Diverse stazioni vicine', "Hautacam a circa 30 minuti, Luz Ardiden e Cauterets a circa 40 minuti, il Grand Tourmalet a circa 1 ora d'auto."),
        ('Tutta la famiglia insieme', 'Tre camere, ognuna con il proprio bagno: genitori, bambini e nonni hanno ciascuno il proprio spazio.'),
        ('Serate al caldo', "Un grande salotto accogliente, cucina a vista e tavolo per 10 per ritrovarsi dopo le piste. L'appartamento è climatizzato."),
        ('Pratico ogni giorno', 'Parcheggio gratuito per più auto e arrivo autonomo con codice dalle 16, anche dopo un lungo viaggio.')],
   info_h="Le stazioni vicino all'appartamento",
   info=["Hautacam, la più vicina, è una stazione per famiglie a 1.500 m sopra Argelès-Gazost, con una ventina di piste, sci di fondo, ciaspole e la famosa Mountain Luge, uno slittino su rotaia adatto dai 3 anni.",
         "Luz Ardiden offre circa 60 km di piste fino a 2.500 m di quota. Cauterets e il Grand Tourmalet (La Mongie, Barèges) completano la scelta per gli sciatori esperti.",
         "Le date di apertura dipendono dall'innevamento: consultate il sito di ogni stazione prima di partire. Ogni settimana la nostra sezione Notizie fa il punto sulla stagione."],
   faq=[('Qual è la stazione più vicina?', "Hautacam, a circa 30 minuti d'auto. È una stazione per famiglie, ideale per principianti e bambini."),
        ('Quante persone può ospitare?', 'Fino a 10 persone, in 3 camere ognuna con bagno e WC privati.'),
        ("C'è un parcheggio?", 'Sì, parcheggio gratuito per più auto.'),
        ('Si può arrivare tardi?', "Sì, l'arrivo è autonomo con codice e serratura smart, dalle 16.")]),
 },
 'grp': {
  'photo': '0392', 'gallery': ['0390', '0397', '0373', '0401'],
  'fr': dict(
   menu='Hébergement de groupe',
   title='Hébergement de groupe dans les Pyrénées – grande capacité 10 personnes près de Lourdes',
   desc="Hébergement grande capacité dans les Pyrénées pour groupes d'amis, familles et randonneurs : 120 m², 10 personnes, 3 chambres avec salle de bain, grande table, parking. Près de Lourdes.",
   h1='Un hébergement de groupe <em>dans les Pyrénées</em>',
   lead="Retrouvailles familiales, week-end entre amis, séjour randonnée ou vélo : 120 m² pour 10 personnes à Aspin-en-Lavedan, aux portes de Lourdes et des vallées des Gaves.",
   why_h='Pensé pour les groupes',
   why=[('De la place pour tous', "120 m², trois chambres avec chacune leur salle de bain et WC, une grande pièce à vivre lumineuse."),
        ('Une grande table pour 10', "Cuisine ouverte équipée, coin repas et salon cosy : les repas et les soirées se partagent vraiment."),
        ('Au cœur des activités', "Randonnée, VTT, voie verte des Gaves, grands cols cyclistes, Gavarnie, Pont d'Espagne et Pic du Midi à portée de voiture."),
        ('Simple à organiser', "Parking gratuit pour plusieurs voitures, animaux acceptés, arrivée autonome à partir de 16 h, réservation directe sans frais de plateforme.")],
   info_h='Que faire en groupe autour de l\'appartement',
   info=["Juste en bas, la voie verte des Gaves suit une ancienne voie ferrée entre Lourdes et la vallée d'Argelès-Gazost : idéale pour des balades à vélo ou à pied en famille, à l'écart des voitures.",
         "Pour les plus sportifs, les grands cols des Pyrénées sont proches, et les sentiers de randonnée partent dans toutes les directions. Le Cirque de Gavarnie, classé au patrimoine mondial, et le Pic du Midi sont à environ 1 h de route.",
         "Les jours plus calmes, Lourdes et son château fort, le marché d'Argelès-Gazost ou le parc animalier des Pyrénées font de belles sorties pour tous les âges."],
   faq=[('Combien de personnes peut-on accueillir ?', "Jusqu'à 10 personnes, dans 3 chambres qui ont chacune leur salle de bain avec WC."),
        ('Les animaux sont-ils acceptés ?', 'Oui, les animaux sont acceptés.'),
        ('Y a-t-il un parking pour plusieurs voitures ?', 'Oui, le parking gratuit sur place accueille plusieurs voitures.'),
        ('Faut-il laisser une caution ?', "Oui, une caution de 500 € en pré-autorisation bancaire, libérée 48 h après le départ.")]),
  'en': dict(
   menu='Group accommodation',
   title='Group accommodation in the Pyrenees – large holiday rental for 10 near Lourdes',
   desc='Large holiday accommodation in the Pyrenees for groups of friends, families and hikers: 120 m², sleeps 10, 3 bedrooms with private bathrooms, big table, parking. Near Lourdes.',
   h1='Group accommodation <em>in the Pyrenees</em>',
   lead='Family reunions, weekends with friends, hiking or cycling trips: 120 m² for 10 people in Aspin-en-Lavedan, on the edge of Lourdes and the Gaves valleys.',
   why_h='Designed for groups',
   why=[('Room for everyone', '120 m², three bedrooms each with its own bathroom and WC, and a large, bright living area.'),
        ('A big table for 10', 'Equipped open kitchen, dining area and cosy lounge: meals and evenings are truly shared.'),
        ('At the heart of the action', 'Hiking, mountain biking, the Voie Verte des Gaves greenway, famous cycling passes, Gavarnie, Pont d\'Espagne and the Pic du Midi within driving distance.'),
        ('Easy to organise', 'Free parking for several cars, pets welcome, self check-in from 4 pm, direct booking with no platform fees.')],
   info_h='Things to do as a group nearby',
   info=['Just below, the Voie Verte des Gaves greenway follows an old railway line between Lourdes and the Argelès-Gazost valley: perfect for family bike rides or walks, away from traffic.',
         'For the sporty, the great Pyrenean passes are close by and hiking trails head off in every direction. The Cirque de Gavarnie, a UNESCO World Heritage site, and the Pic du Midi are about an hour\'s drive away.',
         'On quieter days, Lourdes and its fortified castle, the Argelès-Gazost market or the Pyrenees wildlife park make great outings for all ages.'],
   faq=[('How many people can stay?', 'Up to 10 people, in 3 bedrooms each with its own bathroom and WC.'),
        ('Are pets allowed?', 'Yes, pets are welcome.'),
        ('Is there parking for several cars?', 'Yes, the free on-site parking fits several cars.'),
        ('Is there a security deposit?', 'Yes, a €500 deposit as a card pre-authorisation, released 48 hours after departure.')]),
  'es': dict(
   menu='Alojamiento para grupos',
   title='Alojamiento para grupos en los Pirineos – gran capacidad 10 personas cerca de Lourdes',
   desc='Alojamiento de gran capacidad en los Pirineos para grupos de amigos, familias y senderistas: 120 m², 10 personas, 3 dormitorios con baño, gran mesa, aparcamiento. Cerca de Lourdes.',
   h1='Un alojamiento para grupos <em>en los Pirineos</em>',
   lead='Reuniones familiares, fines de semana entre amigos, viajes de senderismo o bicicleta: 120 m² para 10 personas en Aspin-en-Lavedan, a las puertas de Lourdes y de los valles de los Gaves.',
   why_h='Pensado para grupos',
   why=[('Espacio para todos', '120 m², tres dormitorios con baño y aseo propios y una gran sala de estar luminosa.'),
        ('Una gran mesa para 10', 'Cocina abierta equipada, comedor y salón acogedor: las comidas y las veladas se comparten de verdad.'),
        ('En el centro de las actividades', 'Senderismo, BTT, vía verde de los Gaves, grandes puertos ciclistas, Gavarnie, el Pont d\'Espagne y el Pic du Midi a poca distancia en coche.'),
        ('Fácil de organizar', 'Aparcamiento gratuito para varios coches, se admiten mascotas, llegada autónoma a partir de las 16 h, reserva directa sin comisiones.')],
   info_h='Qué hacer en grupo cerca del apartamento',
   info=['Justo abajo, la vía verde de los Gaves sigue una antigua vía de tren entre Lourdes y el valle de Argelès-Gazost: ideal para paseos en bicicleta o a pie en familia, lejos del tráfico.',
         'Para los más deportistas, los grandes puertos de los Pirineos están cerca y los senderos salen en todas direcciones. El Circo de Gavarnie, Patrimonio Mundial de la UNESCO, y el Pic du Midi están a aproximadamente 1 h en coche.',
         'Los días más tranquilos, Lourdes y su castillo fortificado, el mercado de Argelès-Gazost o el parque de animales de los Pirineos son buenas salidas para todas las edades.'],
   faq=[('¿Cuántas personas pueden alojarse?', 'Hasta 10 personas, en 3 dormitorios con baño y aseo propios.'),
        ('¿Se admiten mascotas?', 'Sí, se admiten mascotas.'),
        ('¿Hay aparcamiento para varios coches?', 'Sí, el aparcamiento gratuito tiene sitio para varios coches.'),
        ('¿Hay que dejar fianza?', 'Sí, una fianza de 500 € como preautorización bancaria, liberada 48 h después de la salida.')]),
  'it': dict(
   menu='Alloggio per gruppi',
   title='Alloggio per gruppi nei Pirenei – grande capacità 10 persone vicino a Lourdes',
   desc="Alloggio di grande capacità nei Pirenei per gruppi di amici, famiglie ed escursionisti: 120 m², 10 persone, 3 camere con bagno, grande tavolo, parcheggio. Vicino a Lourdes.",
   h1='Un alloggio per gruppi <em>nei Pirenei</em>',
   lead="Riunioni di famiglia, weekend tra amici, viaggi a piedi o in bici: 120 m² per 10 persone ad Aspin-en-Lavedan, alle porte di Lourdes e delle valli dei Gaves.",
   why_h='Pensato per i gruppi',
   why=[('Spazio per tutti', '120 m², tre camere ognuna con bagno e WC privati e una grande zona giorno luminosa.'),
        ('Un grande tavolo per 10', 'Cucina a vista attrezzata, zona pranzo e salotto accogliente: pasti e serate si condividono davvero.'),
        ('Nel cuore delle attività', "Escursioni, mountain bike, via verde dei Gaves, grandi passi ciclistici, Gavarnie, Pont d'Espagne e Pic du Midi a breve distanza in auto."),
        ('Facile da organizzare', 'Parcheggio gratuito per più auto, animali ammessi, arrivo autonomo dalle 16, prenotazione diretta senza commissioni.')],
   info_h="Cosa fare in gruppo nei dintorni",
   info=["Proprio sotto, la via verde dei Gaves segue una vecchia ferrovia tra Lourdes e la valle di Argelès-Gazost: ideale per passeggiate in bici o a piedi in famiglia, lontano dal traffico.",
         "Per i più sportivi, i grandi passi dei Pirenei sono vicini e i sentieri partono in tutte le direzioni. Il Circo di Gavarnie, patrimonio mondiale UNESCO, e il Pic du Midi sono a circa 1 ora d'auto.",
         "Nei giorni più tranquilli, Lourdes e il suo castello fortificato, il mercato di Argelès-Gazost o il parco faunistico dei Pirenei sono belle uscite per tutte le età."],
   faq=[('Quante persone può ospitare?', 'Fino a 10 persone, in 3 camere ognuna con bagno e WC privati.'),
        ('Gli animali sono ammessi?', 'Sì, gli animali sono ammessi.'),
        ("C'è un parcheggio per più auto?", 'Sì, il parcheggio gratuito accoglie più auto.'),
        ('È prevista una cauzione?', 'Sì, una cauzione di 500 € come preautorizzazione sulla carta, sbloccata 48 h dopo la partenza.')]),
 },
}

import os as _os
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'pages_more.py'), encoding='utf-8').read())
for _k in SLUGS:
    SLUGS[_k].update(SLUGS_MORE[_k]); THEMES[_k].update(THEMES_MORE[_k])
UI.update(UI_MORE)
BOOK = 'https://reservation.etikconciergerie.fr/listings/566686'
_V4 = {
 'fr': ('Réservez vos dates', "Consultez le calendrier et réservez en ligne sur la plateforme sécurisée de notre conciergerie partenaire, jusqu'à 15 % moins cher que sur les plateformes. Une question ? Écrivez-nous ou appelez-nous.", 'Voir les disponibilités'),
 'en': ('Book your dates', "See the calendar and book online on our partner concierge's secure platform, up to 15% cheaper than on booking platforms. Any questions? Email or call us.", 'Check availability'),
 'es': ('Reserve sus fechas', 'Consulte el calendario y reserve en línea en la plataforma segura de nuestra conserjería asociada, hasta un 15 % más barato que en las plataformas. ¿Alguna pregunta? Escríbanos o llámenos.', 'Ver disponibilidad'),
 'it': ('Prenotate le vostre date', 'Consultate il calendario e prenotate online sulla piattaforma sicura del nostro servizio di concierge partner, fino al 15% in meno rispetto alle piattaforme. Domande? Scriveteci o chiamateci.', 'Verifica disponibilità'),
 'de': ('Buchen Sie Ihre Daten', 'Sehen Sie den Kalender ein und buchen Sie online auf der sicheren Plattform unserer Partner-Concierge, bis zu 15 % günstiger als auf den Plattformen. Fragen? Schreiben Sie uns oder rufen Sie an.', 'Verfügbarkeit ansehen'),
 'ru': ('Забронируйте даты', 'Посмотрите календарь и забронируйте онлайн на защищённой платформе нашей партнёрской консьерж-службы, до 15 % дешевле, чем на платформах. Есть вопросы? Напишите или позвоните нам.', 'Посмотреть свободные даты'),
 'hi': ('अपनी तारीखें बुक करें', 'कैलेंडर देखें और हमारी साझेदार कंसीयर्ज सेवा के सुरक्षित प्लेटफ़ॉर्म पर ऑनलाइन बुक करें, प्लेटफ़ॉर्म से 15% तक सस्ता। कोई सवाल? हमें लिखें या कॉल करें।', 'उपलब्धता देखें'),
}
for _l, (_h, _p, _c) in _V4.items():
    UI[_l].update({'contact_h': _h, 'contact_p': _p, 'cta': _c})

CSS = """:root{color-scheme:light;--bg:#f8f3eb;--ink:#2e2a23;--soft:#6c6558;--green:#4d6a43;--deep:#2f3f2b;--sky:#efe5d4;--btnink:#fbf7f0;--clay:#b06f45;--panel:#f0e7d8;--line:#e2d6c2}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16.5px/1.65 Jost,"Noto Sans Devanagari",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Cormorant Garamond","Noto Serif Devanagari",Georgia,serif;font-weight:500;line-height:1.05;letter-spacing:-.01em;text-wrap:balance;margin:0}
h2{font-size:clamp(34px,4.4vw,50px)}
h2::after{content:"";display:block;width:56px;height:2px;margin-top:14px;background:var(--clay);border-radius:2px}
p{margin:0 0 1em}
a{color:var(--green)}
img{max-width:100%}
.band{padding-block:clamp(36px,5vw,72px);padding-left:max(5vw,16px);padding-right:max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 26px;border-radius:999px;background:var(--green);color:var(--btnink);font-weight:500;text-decoration:none;white-space:nowrap}
.btn:hover{background:var(--deep)}
a:focus-visible,.btn:focus-visible{outline:3px solid var(--green);outline-offset:3px}
.nav{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px;padding:10px max(5vw,16px)}
.logo{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:24px;color:var(--green);text-decoration:none;margin-right:auto}
.nav nav.inline{display:flex;flex-wrap:wrap;gap:4px 18px}
.nav nav.inline a{color:var(--soft);text-decoration:none;font-weight:500;padding:8px 0}
.menu{position:relative;display:none}
.menu summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;height:40px;padding:0 16px;border:1px solid var(--line);border-radius:999px;color:var(--green);font-weight:600;background:var(--bg)}
.menu summary::-webkit-details-marker{display:none}
.menu summary svg{width:18px;height:18px}
.menu[open] summary{background:var(--green);color:var(--btnink)}
.menu nav{position:absolute;right:0;top:48px;min-width:250px;background:var(--bg);border:1px solid var(--line);border-radius:18px;box-shadow:0 12px 30px rgba(40,35,25,.18);padding:8px;display:flex;flex-direction:column;z-index:10}
.menu nav a{display:block;padding:11px 14px;border-radius:10px;color:var(--ink);text-decoration:none;font-weight:500}
.menu nav a:hover{background:var(--panel)}
@media(max-width:1199px){.nav nav.inline{display:none}.menu{display:block}}
.nav .btn{min-height:42px;padding:0 18px}
.lang-sel{height:40px;padding:0 28px 0 12px;border:1px solid var(--line);border-radius:999px;background:var(--bg) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M0 0l5 6 5-6z' fill='%234d6a43'/%3E%3C/svg%3E") no-repeat right 11px center;color:var(--green);font:600 16px Jost,"Noto Sans Devanagari",system-ui,sans-serif;-webkit-appearance:none;appearance:none;flex:none}
footer .langs{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:10px}
footer .langs a{font-size:14px}
footer .langs a[aria-current]{color:#fff;text-decoration:none;font-weight:600}
@media(max-width:600px){.menu summary span{display:none}.menu summary{padding:0 11px;width:42px;justify-content:center}.menu summary svg{width:20px;height:20px}.menu nav{position:fixed;left:12px;right:12px;top:62px;min-width:0;max-height:calc(100vh - 80px);overflow:auto}.logo{font-size:19px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1 1 auto}.nav .btn{min-height:40px;padding:0 16px;flex:none}.nav .wrap{flex-wrap:nowrap;gap:10px}}
.hero{background:linear-gradient(var(--sky),var(--bg) 92%);padding-bottom:0}
.crumb{font-size:14px;color:var(--soft);margin-bottom:14px}
.crumb a{color:var(--soft)}
.hero h1{font-size:clamp(40px,5.8vw,70px);line-height:1;max-width:16em}
.hero h1 em{font-style:italic;color:var(--green)}
.lead{font-size:18px;color:var(--soft);max-width:40em;margin-top:16px}
.facts{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 0;padding:0;list-style:none}
.facts li{background:var(--bg);border:1px solid var(--line);border-radius:999px;padding:8px 16px;line-height:1.2;text-align:center}
.facts b{display:block;font-size:24px;font-family:"Cormorant Garamond",serif;font-weight:600;color:var(--green)}
.facts span{font-size:13.5px;color:var(--soft)}
.cta{margin-top:20px}
.scene{display:block;width:calc(100% - 2*max(3vw,12px));max-width:1400px;margin:28px auto 0;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:clamp(40px,7vw,110px) clamp(40px,7vw,110px) 24px 24px}
@media(max-width:700px){.scene{aspect-ratio:4/3}}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:18px;margin-top:28px}
.why div{background:var(--panel);border-radius:24px;padding:22px 24px}
.why h3{font-size:26px;font-weight:600;color:var(--green);margin-bottom:8px}
.why p{margin:0;color:var(--soft)}
.info{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:28px 56px;align-items:start}
.info .txt p{font-size:17px}
@media(max-width:800px){.info{grid-template-columns:minmax(0,1fr)}}
.gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.gal img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:18px;display:block}
.faq{background:var(--panel)}
.faq .list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 24px;margin-top:24px}
.faq details{background:var(--bg);border-radius:18px;padding:4px 20px}
.faq summary{cursor:pointer;font-weight:600;padding:14px 0}
.faq details p{color:var(--soft);margin:0 0 16px}
@media(max-width:760px){.faq .list{grid-template-columns:minmax(0,1fr)}}
.contact{background:var(--deep);color:#f3ede2}
.contact h2{color:#f3ede2}
.contact .wrap{display:grid;grid-template-columns:minmax(0,1.4fr) auto;gap:24px 48px;align-items:center}
.contact p{color:#cfd6c4;font-size:17px;margin:12px 0 0}
.contact .btn{background:#e9dcc6;color:#2f3f2b;min-height:56px;font-size:18px}
.bookc{display:flex;flex-wrap:wrap;gap:12px}
.contact .bookc .btn:not(.main){background:transparent;color:#f3ede2;border:1px solid #9fb092;min-height:48px;font-size:16px}
@media(max-width:700px){.contact .wrap{grid-template-columns:minmax(0,1fr)}}
footer{background:var(--deep);color:#cfd6c4;border-top:1px solid #45573f;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px 32px}
footer b{color:#f3ede2;font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:22px}
footer a{color:#e9dcc6}
footer ul{list-style:none;margin:6px 0 0;padding:0}
footer li{padding:3px 0}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""

E = html.escape

def page(theme, lang):
    t = THEMES[theme]; c = t[lang]; u = UI[lang]; home = HOME[lang]
    slug = SLUGS[theme][lang]; url = f'{DOMAIN}/{slug}'
    alts = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{SLUGS[theme][l]}">' for l in LANGS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{DOMAIN}/{SLUGS[theme]["fr"]}">'
    langs = ''.join(f'<a href="{SLUGS[theme][l]}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{NAMES[l]}</a>' for l in LANGS)
    m = MENU[lang]
    navlinks = ''.join(f'<a href="{href}">{E(lbl)}</a>' for href, lbl in [(f'{home}#appartement', u['back']), (f'{home}#photos', u['photos']), (f'{home}#activites', m[1]), (f'{home}#carte', u['map']), (f'{home}#sejours', m[2]), (f'{home}#actualites', u['news']), (f'{home}#infos', m[3]), ('#contact', u['book'])])
    opts = ''.join(f'<option value="{SLUGS[theme][l]}"' + (' selected' if l == lang else '') + f'>{NAMES[l]}</option>' for l in LANGS)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u['home'], "item": f'{DOMAIN}/{"" if home == "index.html" else home}'},
        {"@type": "ListItem", "position": 2, "name": c['menu'], "item": url}]}
    others = ''.join(f'<li><a href="{SLUGS[k][lang]}">{E(THEMES[k][lang]["menu"])}</a></li>' for k in THEMES if k != theme)
    why = ''.join(f'<div><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in c['why'])
    info = ''.join(f'<p>{E(p)}</p>' for p in c['info'])
    gal = ''.join(f'<img src="photos/{f}.jpg" alt="{E(u["gallery"])}" loading="lazy" width="1200" height="800">' for f in t['gallery'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in c['faq'])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['desc'])}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta property="og:title" content="{E(c['title'])}">
<meta property="og:description" content="{E(c['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/photos/{t['photo']}.jpg">
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@400;500;600&family=Noto+Sans+Devanagari:wght@400;500;600&family=Noto+Serif+Devanagari:wght@500;600&display=swap">
<style>
{CSS}
</style>
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="logo" href="{home}">Appartement Spacieux · Lourdes</a>
  <nav class="inline" aria-label="Sections">{navlinks}</nav>
  <details class="menu" id="menu"><summary><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg><span>{E(MENU[lang][0])}</span></summary><nav aria-label="Sections">{navlinks}</nav></details>
  <select class="lang-sel" id="langSel" aria-label="{E(u['lang'])}" onchange="location.href=this.value">{opts}</select>
  <a class="btn" href="{BOOK}" target="_blank" rel="noopener">{E(u['book'])}</a>
</div></header>

<section class="band hero">
  <div class="wrap">
    <p class="crumb"><a href="{home}">{E(u['home'])}</a> › {E(c['menu'])}</p>
    <h1>{c['h1']}</h1>
    <p class="lead">{E(c['lead'])}</p>
    <ul class="facts">
      <li><b>10</b><span>{E(u['guests'])}</span></li>
      <li><b>3</b><span>{E(u['rooms'])}</span></li>
      <li><b>3</b><span>{E(u['baths'])}</span></li>
      <li><b>120 m²</b><span>{E(u['area'])}</span></li>
    </ul>
    <div class="cta"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">{E(u['cta'])}</a></div>
  </div>
  <img class="scene" src="photos/{t['photo']}.jpg" alt="{E(c['menu'])} – Appartement Spacieux · Lourdes" width="1600" height="1200">
</section>

<section class="band"><div class="wrap">
  <h2>{E(c['why_h'])}</h2>
  <div class="why">{why}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap info">
  <div class="txt"><h2>{E(c['info_h'])}</h2><div style="margin-top:18px">{info}</div><p><a href="{home}">{E(u['see_apt'])} →</a></p></div>
  <div><div class="gal">{gal}</div></div>
</div></section>

<section class="band faq"><div class="wrap">
  <h2>{E(u['faq'])}</h2>
  <div class="list">{faq}</div>
</div></section>

<section class="band contact" id="contact"><div class="wrap">
  <div><h2>{E(u['contact_h'])}</h2><p>{E(u['contact_p'])}</p></div>
  <div class="bookc"><a class="btn main" href="{BOOK}" target="_blank" rel="noopener">{E(u['cta'])}</a><a class="btn" href="mailto:{MAIL}">{E(u['mail'])}</a><a class="btn" href="tel:{TEL}">{E(u['tel'])}</a></div>
</div></section>

<footer class="band" style="padding-block:28px"><div class="wrap">
  <div><b>Appartement Spacieux · Lourdes</b><br>{E(u['foot'])} · {E(u['addr'])}<br>{E(u['hosts'])}<div class="langs" aria-label="{E(u['lang'])}">{langs}</div></div>
  <div>{E(u['more'])}<ul>{others}<li><a href="{home}">{E(u['home'])}</a></li></ul></div>
  <div><a href="mailto:{MAIL}">{MAIL}</a><br><a href="tel:{TEL}">{E(u['tel'])}</a></div>
</div></footer>
<script>{{const m=document.getElementById('menu');m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{{m.open=false}}));document.addEventListener('click',e=>{{if(m.open&&!m.contains(e.target))m.open=false}})}}</script>
</body>
</html>
"""

written = []
for theme in THEMES:
    for lang in LANGS:
        open(f'{OUT}/{SLUGS[theme][lang]}', 'w', encoding='utf-8').write(page(theme, lang))
        written.append(SLUGS[theme][lang])
print('\n'.join(written))

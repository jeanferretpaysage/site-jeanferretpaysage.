"""Blog « Conseils jardin » : la page d'accueil du blog et les articles."""

DATE = "2026-11-12"
BLOG = ("Conseils jardin", "/conseils-jardin/")

ARTICLES = [
    ("/conseils-jardin/quand-tailler-une-haie/", "Quand tailler une haie ?",
     "Les bonnes périodes selon la haie (thuyas, lauriers, photinias, champêtre) et les règles sur les nids d'oiseaux."),
    ("/conseils-jardin/prix-elagage-nantes/", "Prix d'un élagage à Nantes",
     "Ce qui fait varier le prix : hauteur, accès, déchets. Les fourchettes que l'on pratique, sans surprise."),
    ("/conseils-jardin/arbre-du-voisin/", "L'arbre du voisin dépasse chez moi",
     "Distances, branches, racines, feuilles : ce que dit le Code civil et comment régler ça à l'amiable."),
    ("/conseils-jardin/arbre-tombe-tempete/", "Arbre tombé ou abîmé après une tempête",
     "Les bons réflexes, l'assurance, et quand un arbre penché devient dangereux."),
    ("/conseils-jardin/prix-abattage-arbre/", "Prix d'un abattage d'arbre",
     "Petit arbre, grand arbre, arbre collé à la maison : nos prix, ce qui les fait varier, la souche et le bois."),
    ("/conseils-jardin/prix-taille-haie-metre/", "Prix d'une taille de haie au mètre",
     "Combien coûte le mètre de haie selon la hauteur et les faces à tailler, ramassage compris."),
    ("/conseils-jardin/abattage-par-demontage/", "Abattage par démontage : abattre un arbre près d'une maison",
     "Quand un arbre ne peut pas tomber entier : comment on le démonte morceau par morceau, à la nacelle ou en grimpe. Avec un chantier à Saint-Étienne-de-Montluc."),
]
DATE3 = "2026-12-23"
DATE2 = "2026-11-16"

SIDE_BLOG = [(t, u) for u, t, _ in ARTICLES]

PAGES = []

# ---------------------------------------------------------------- accueil du blog
cartes = "".join(
    f'    <h2><a href="{u}">{t}</a></h2>\n    <p>{d} <a href="{u}">Lire l\'article</a></p>\n'
    for u, t, d in ARTICLES)
PAGES.append(dict(
    path="/conseils-jardin/",
    title="Conseils jardin et arbres près de Nantes | Jean Ferret",
    desc="Conseils d'un élagueur nantais : quand tailler une haie, prix d'un élagage, d'un abattage ou d'une haie au mètre, arbre du voisin, arbre tombé.",
    h1="Conseils jardin et arbres",
    intro="Les questions qu'on me pose le plus souvent sur les chantiers, avec des réponses simples. Pour un cas précis, le plus rapide reste d'envoyer une photo.",
    crumbs=[BLOG],
    blog_index=True,
    menu="/conseils-jardin/",
    body=cartes + """
    <div class="inline-cta"><p>Vous ne trouvez pas votre réponse ?</p><a class="btn btn-a" href="/tarifs-devis/">Envoyer une photo</a></div>
    <p>Voir aussi la <a href="/faq/">FAQ</a> et la page des <a href="/tarifs-devis/">tarifs</a>.</p>
""",
    side=[("Élagage à Nantes", "/elagage-nantes/"), ("Taille de haies", "/taille-haie-nantes/"),
          ("Abattage d'arbre", "/abattage-arbre-nantes/"), ("Tarifs et devis", "/tarifs-devis/")],
    side_liens="Nos services",
    band="Une question sur un arbre ou une haie ?",
))

# ---------------------------------------------------------------- 1. quand tailler une haie
PAGES.append(dict(
    path="/conseils-jardin/quand-tailler-une-haie/",
    title="Quand tailler une haie ? Les bonnes périodes | Jean Ferret",
    desc="Thuyas, lauriers, photinias, haie champêtre : à quelle période tailler, ce qu'il faut éviter au printemps et ce que dit la loi sur les nids d'oiseaux.",
    h1="Quand tailler une haie ?",
    intro="Deux périodes reviennent pour presque toutes les haies : la fin de l'hiver et la fin de l'été. Le détail dépend de l'essence, et du printemps, à cause des oiseaux.",
    crumbs=[BLOG, ("Quand tailler une haie", "/conseils-jardin/quand-tailler-une-haie/")],
    article=DATE,
    img=("img/taille-haie-nantes-haie-conifere-taille-haie.webp",
         "Haie de conifères en cours de taille avec un taille-haie posé au sol (photo d'illustration)"),
    body="""
    <h2>La règle simple : fin d'hiver et fin d'été</h2>
    <p>Dans la région nantaise, la plupart des haies se taillent bien à deux moments. En fin d'hiver, de février à la mi-mars, la végétation n'est pas encore repartie et on voit bien la forme de la haie. En fin d'été, de fin août à octobre, la grosse pousse de printemps est faite et la haie reste propre jusqu'à l'hiver.</p>
    <p>Une haie de jardin bien entretenue se contente souvent d'une taille par an, en septembre. Les haies qui poussent vite, comme le laurier-palme ou le photinia, en demandent deux.</p>

    <h2>Haie par haie</h2>
    <h3>Thuyas et cyprès</h3>
    <p>Fin d'hiver et septembre. Le point à retenir : un thuya ne repousse pas sur le bois nu. Si on coupe trop profond, dans la partie brune sans aiguilles, le trou reste. Une haie de thuyas trop haute se reprend donc en hauteur sans problème, mais en épaisseur avec beaucoup de prudence.</p>
    <h3>Laurier-palme</h3>
    <p>Il pousse vite et supporte bien les tailles fortes. Une taille en fin d'hiver pour reprendre la forme, une autre en septembre. Le taille-haie déchiquette les grandes feuilles, ce qui fait jaunir les bords : sur une haie très visible, une finition au sécateur est plus propre.</p>
    <h3>Photinia</h3>
    <p>Après la floraison, puis en septembre. Chaque taille relance les jeunes pousses rouges qui font tout son intérêt.</p>
    <h3>Haie champêtre (charme, noisetier, aubépine, prunellier)</h3>
    <p>Plutôt en hiver, hors gel. On évite de tout couper la même année : une haie champêtre reprise en deux hivers garde des fleurs et des fruits pour les oiseaux et repart mieux.</p>

    <h2>Le printemps et les nids d'oiseaux</h2>
    <p>De la mi-mars à la fin juillet, les oiseaux nichent dans les haies. L'Office français de la biodiversité recommande d'éviter les tailles pendant cette période.</p>
    <p>Pour un particulier, il n'y a pas d'interdiction nationale de tailler sa haie au printemps. En revanche, détruire un nid ou des œufs d'une espèce protégée est interdit toute l'année (article L411-1 du Code de l'environnement), et la plupart des oiseaux des jardins sont protégés : merle, mésange, rouge-gorge, pinson. Un arrêté préfectoral ou municipal peut aussi encadrer les tailles localement.</p>
    <p>Pour les agriculteurs, les règles de la PAC interdisent de tailler les haies du 16 mars au 15 août. C'est souvent de là que vient l'idée d'une interdiction générale.</p>
    <p>En pratique : une petite taille d'entretien au printemps reste possible si on vérifie la haie avant. S'il y a un nid occupé, on attend. Les grosses reprises se gardent pour l'automne et l'hiver.</p>

    <h2>Haie trop haute : jusqu'où peut-on descendre ?</h2>
    <p>Une haie de plus de 2 m plantée à moins de 2 m de la limite peut être réduite à la demande du voisin (article 671 du Code civil). Sur des thuyas de 4 ou 5 m, on peut descendre d'un coup à 2 m, mais le dessus restera dégarni un moment. Sur un laurier, on peut descendre beaucoup plus franchement : il repart du bois.</p>
    <div class="inline-cta"><p>Votre haie est trop haute ou trop large ?</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Combien coûte une taille de haie ?</h2>
    <p>Pour 30 m de haie taillée sur les deux faces et le dessus, avec ramassage et évacuation, comptez environ 500 €. Le prix change surtout avec la hauteur, l'épaisseur et l'accès à l'arrière de la haie. Le détail est sur la page <a href="/taille-haie-nantes/">taille de haies</a>.</p>
    <p>À lire aussi : <a href="/conseils-jardin/arbre-du-voisin/">l'arbre ou la haie du voisin dépasse chez moi</a>.</p>
""",
    faq=[
        ("Peut-on tailler une haie en avril ou en mai ?",
         "Oui pour une taille légère, à condition de vérifier qu'aucun oiseau n'y niche. Les tailles fortes se font plutôt en fin d'été ou en hiver."),
        ("Quand tailler une haie de thuyas ?",
         "En fin d'hiver puis en septembre, sans jamais couper dans le bois sans aiguilles, qui ne repousse pas."),
        ("Le voisin peut-il m'obliger à tailler ma haie ?",
         "Oui si elle dépasse 2 m de haut à moins de 2 m de la limite, ou si ses branches avancent chez lui (articles 671 et 673 du Code civil)."),
    ],
    side=[("Taille de haies près de Nantes", "/taille-haie-nantes/")] + SIDE_BLOG[1:],
    band="Une haie à reprendre ?",
))

# ---------------------------------------------------------------- 2. prix élagage
PAGES.append(dict(
    path="/conseils-jardin/prix-elagage-nantes/",
    title="Prix d'un élagage à Nantes selon la hauteur | Jean Ferret",
    desc="Combien coûte un élagage à Nantes ? Fourchettes selon la hauteur de l'arbre, ce qui fait monter le prix, l'évacuation des branches et comment payer moins.",
    h1="Prix d'un élagage à Nantes",
    intro="Le prix d'un élagage dépend surtout de trois choses : la hauteur de l'arbre, l'accès et ce qu'on fait des branches. Voici nos fourchettes, évacuation comprise.",
    crumbs=[BLOG, ("Prix d'un élagage", "/conseils-jardin/prix-elagage-nantes/")],
    article=DATE,
    img=("img/elagage-nantes-elagueur-encorde-grand-arbre.webp",
         "Élagueur encordé dans un grand arbre (photo d'illustration)"),
    body="""
    <h2>Nos fourchettes de prix</h2>
    <div class="table-wrap"><table class="prices">
      <tr><th>Hauteur de l'arbre</th><th>Prix indicatif, évacuation comprise</th></tr>
      <tr><td>Moins de 5 m</td><td>200 à 650 €</td></tr>
      <tr><td>5 à 10 m</td><td>460 à 1 170 €</td></tr>
      <tr><td>10 à 15 m</td><td>910 à 1 560 €</td></tr>
      <tr><td>Plus de 15 m</td><td>1 560 à 4 550 €</td></tr>
    </table></div>
    <p class="note">Forfait selon le chantier, TVA non applicable (art. 293 B du CGI). Devis gratuit, le prix est fixé avant de commencer.</p>

    <h2>Pourquoi un tel écart dans une même ligne ?</h2>
    <p>Deux arbres de 8 m ne demandent pas le même travail. Un tilleul isolé au milieu d'une pelouse, accessible à la nacelle, se fait vite. Le même tilleul au fond d'un jardin de ville, sans accès, au-dessus d'une véranda, demande de grimper, de descendre chaque branche à la corde et de tout sortir à la main. Le prix suit ce temps de travail.</p>
    <p>Ce qui fait monter le prix :</p>
    <ul>
      <li>pas d'accès pour la nacelle, donc travail en grimpe ;</li>
      <li>une maison, une toiture, une ligne électrique ou une route sous l'arbre ;</li>
      <li>un arbre malade ou du bois mort, qui oblige à plus de précautions ;</li>
      <li>un gros volume de branches à évacuer.</li>
    </ul>

    <h2>Élagage, taille douce, réduction : de quoi parle-t-on ?</h2>
    <p>Un élagage n'est pas forcément une coupe sévère. Le plus souvent, on retire le bois mort, on dégage une toiture ou on éclaircit le houppier pour laisser passer le vent et la lumière. Une réduction de hauteur coûte plus cher qu'un simple nettoyage, parce qu'il y a plus de coupes et plus de branches. L'étêtage, qui coupe tout le haut d'un coup, abîme l'arbre et on le déconseille.</p>

    <h2>Comment payer moins cher</h2>
    <ul>
      <li>Garder le bois : coupé en bûches et laissé sur place, il réduit le volume à évacuer.</li>
      <li>Grouper les travaux : un élagage et une taille de haie le même jour évitent un deuxième déplacement.</li>
      <li>Ne pas attendre : un arbre entretenu tous les 3 à 5 ans coûte moins cher qu'un arbre repris après 20 ans.</li>
      <li>Se mettre d'accord avec le voisin quand l'arbre est en limite : on peut partager le chantier.</li>
    </ul>
    <div class="inline-cta"><p>Le plus simple : une photo de l'arbre.</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Et l'abattage ?</h2>
    <p>Quand un arbre est mort, dangereux ou trop près de la maison, l'abattage coûte à partir de 260 € pour un petit arbre, et jusqu'à 4 550 € pour un grand arbre à démonter morceau par morceau. Le détail est sur la page <a href="/abattage-arbre-nantes/">abattage d'arbre</a>. Tous les prix sont sur la page <a href="/tarifs-devis/">tarifs et devis</a>.</p>
    <p>Pas de crédit d'impôt pour l'élagage : ces travaux n'entrent pas dans les services à la personne.</p>
""",
    faq=[
        ("Combien coûte l'élagage d'un arbre de 10 m ?",
         "Entre 460 et 1 170 € chez nous, évacuation des branches comprise. Le prix exact dépend de l'accès et de ce qu'il y a sous l'arbre."),
        ("L'évacuation des branches est-elle comprise ?",
         "Oui, nos prix comprennent le ramassage et l'évacuation des déchets verts. Si vous gardez le bois, le prix baisse."),
        ("Le devis est-il payant ?",
         "Non. Envoyez une photo de l'arbre, on vous donne une estimation, puis un prix ferme après visite si besoin."),
        ("Combien coûte l'élagage d'un petit arbre ?",
         "Pour un arbre de moins de 5 m, comptez de 200 à 650 €, évacuation comprise. Le bas de la fourchette correspond à un arbre facile d'accès, le haut à un arbre au-dessus d'une maison ou sans accès."),
        ("Le prix change-t-il selon la commune autour de Nantes ?",
         "Non, nos fourchettes sont les mêmes partout dans notre zone, de Savenay à Saint-Julien-de-Concelles et de Sucé-sur-Erdre à Pont-Saint-Martin. Ce qui change le prix, c'est l'arbre et l'accès, pas l'adresse."),
    ],
    side=[("Élagage à Nantes", "/elagage-nantes/"), ("Tous les tarifs", "/tarifs-devis/")] + [SIDE_BLOG[0]] + SIDE_BLOG[2:],
    band="Un arbre à élaguer ?",
))

# ---------------------------------------------------------------- 3. arbre du voisin
PAGES.append(dict(
    path="/conseils-jardin/arbre-du-voisin/",
    title="Arbre du voisin qui dépasse : vos droits | Jean Ferret",
    desc="Branches, racines, feuilles, arbre trop près de la limite : ce que dit le Code civil, qui paie l'élagage et comment régler ça sans conflit avec le voisin.",
    h1="L'arbre du voisin dépasse chez moi : que faire ?",
    intro="C'est l'une des questions qu'on nous pose le plus. Le Code civil est assez clair, et la plupart des cas se règlent par une discussion et un devis partagé.",
    crumbs=[BLOG, ("Arbre du voisin", "/conseils-jardin/arbre-du-voisin/")],
    article=DATE,
    body="""
    <h2>Les distances de plantation</h2>
    <p>Sauf règlement ou usage local différent, l'article 671 du Code civil fixe deux distances par rapport à la limite de propriété :</p>
    <ul>
      <li>2 m minimum pour un arbre ou une haie qui dépasse 2 m de haut ;</li>
      <li>50 cm minimum pour les plantations qui restent sous 2 m.</li>
    </ul>
    <p>La distance se mesure depuis le centre du tronc, la hauteur depuis le sol. Si la règle n'est pas respectée, le voisin peut demander que l'arbre soit réduit à 2 m ou arraché (article 672).</p>

    <h2>L'exception des 30 ans</h2>
    <p>Un arbre trop haut ou trop près de la limite depuis plus de 30 ans ne peut plus être contesté pour sa hauteur ou sa distance : c'est la prescription trentenaire. Les 30 ans se comptent à partir du moment où l'arbre a dépassé la hauteur autorisée, pas à partir de sa plantation. Le propriétaire qui l'invoque doit pouvoir le prouver (photos anciennes, témoignages).</p>
    <p>Attention : cette prescription ne protège pas les branches qui dépassent.</p>

    <h2>Les branches qui dépassent</h2>
    <p>Le voisin peut toujours exiger que les branches qui avancent sur son terrain soient coupées à la limite (article 673). Ce droit ne se perd jamais, même pour un arbre centenaire. Les frais sont à la charge du propriétaire de l'arbre.</p>
    <p>En revanche, on ne coupe pas soi-même les branches du voisin, même celles qui sont chez soi : il faut lui demander, puis passer par un conciliateur ou le juge s'il refuse.</p>

    <h2>Les racines, les ronces et les fruits</h2>
    <p>Les racines, ronces et brindilles qui passent chez vous, vous pouvez les couper vous-même, à la limite. Prudence sur les grosses racines : en couper une peut déstabiliser l'arbre, et c'est le propriétaire qui coupe qui en serait responsable.</p>
    <p>Les fruits tombés naturellement chez vous vous appartiennent. Ceux qui sont encore sur la branche restent au voisin.</p>

    <h2>Et les feuilles ?</h2>
    <p>Les feuilles mortes ne suffisent pas, en général, à obliger un voisin à élaguer. Les juges ne retiennent un trouble anormal du voisinage que dans des cas marqués : gouttières bouchées en permanence, perte importante de lumière, arbre dangereux.</p>
    <div class="inline-cta"><p>Besoin d'un devis à montrer à votre voisin ?</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Comment régler ça sans conflit</h2>
    <ol>
      <li>En parler de vive voix, photo à l'appui. Beaucoup de voisins ne voient pas ce qui dépasse de leur côté.</li>
      <li>Proposer un devis : un élagueur peut travailler des deux côtés le même jour, ce qui coûte moins cher que deux chantiers.</li>
      <li>Si rien ne bouge, envoyer un courrier recommandé qui rappelle l'article 673.</li>
      <li>Ensuite, passer par un conciliateur de justice (gratuit). Cette étape est obligatoire avant de saisir le tribunal pour ce type de litige.</li>
    </ol>

    <h2>Arbre de la commune ou haie au bord de la route</h2>
    <p>Une haie privée qui déborde sur la voie publique doit être taillée par son propriétaire. Le maire peut l'exiger et, après une mise en demeure restée sans effet, faire faire les travaux aux frais du propriétaire. Pour un arbre communal qui dépasse chez vous, adressez-vous d'abord à la mairie.</p>
    <p class="note">Ces informations sont générales. Pour un litige en cours, un conciliateur de justice ou un professionnel du droit vous dira ce qui s'applique à votre cas.</p>
    <p>À lire aussi : <a href="/conseils-jardin/quand-tailler-une-haie/">quand tailler une haie</a>, et la page <a href="/elagage-nantes/">élagage à Nantes</a>.</p>
""",
    faq=[
        ("Puis-je couper moi-même les branches du voisin qui dépassent chez moi ?",
         "Non. Vous pouvez exiger qu'il les coupe (article 673 du Code civil), mais pas les couper vous-même. Les racines, en revanche, vous pouvez les couper à la limite."),
        ("Qui paie l'élagage des branches qui dépassent ?",
         "Le propriétaire de l'arbre. Rien n'empêche de partager les frais à l'amiable, surtout si les deux côtés sont taillés le même jour."),
        ("Mon voisin a un arbre de plus de 2 m à 1 m de la limite, que faire ?",
         "Vous pouvez demander qu'il soit réduit à 2 m ou arraché, sauf s'il dépasse cette hauteur depuis plus de 30 ans."),
    ],
    side=[("Élagage à Nantes", "/elagage-nantes/"), ("Taille de haies", "/taille-haie-nantes/")] + SIDE_BLOG[:2] + [SIDE_BLOG[3]],
    band="Un arbre en limite de propriété ?",
))

# ---------------------------------------------------------------- 4. tempête
PAGES.append(dict(
    path="/conseils-jardin/arbre-tombe-tempete/",
    title="Arbre tombé après une tempête : que faire ? | Jean Ferret",
    desc="Arbre tombé, branche cassée ou arbre penché après un coup de vent près de Nantes : les bons réflexes de sécurité, l'assurance et le dégagement du terrain.",
    h1="Arbre tombé ou abîmé après une tempête",
    intro="Après un gros coup de vent, on reçoit beaucoup d'appels pour des arbres couchés ou des branches suspendues. Voici dans quel ordre faire les choses, et ce qu'il ne faut surtout pas faire seul.",
    crumbs=[BLOG, ("Arbre tombé après une tempête", "/conseils-jardin/arbre-tombe-tempete/")],
    article=DATE,
    img=("img/abattage-arbre-nantes-entaille-tronconneuse.webp",
         "Tronc en cours de découpe à la tronçonneuse (photo d'illustration)"),
    body="""
    <h2>D'abord, la sécurité</h2>
    <ul>
      <li>Éloignez tout le monde de l'arbre et des branches suspendues : une branche cassée peut tomber des heures après le vent.</li>
      <li>Si l'arbre touche un fil électrique ou téléphonique, n'approchez pas et appelez Enedis au 09 726 750 44 (dépannage, 7j/7).</li>
      <li>Si l'arbre bloque la route, prévenez la mairie ou les secours.</li>
      <li>Ne montez pas dans un arbre abîmé et ne tronçonnez pas un tronc sous tension : le bois couché est en contrainte et peut se libérer d'un coup. C'est la cause de nombreux accidents graves chaque hiver.</li>
    </ul>

    <h2>Ensuite, les photos et l'assurance</h2>
    <p>Avant de toucher à quoi que ce soit, photographiez l'arbre, les dégâts et les alentours. Déclarez le sinistre à votre assureur dans les 5 jours ouvrés en général (30 jours si un arrêté de catastrophe naturelle est publié pour votre commune).</p>
    <p>La garantie tempête des contrats habitation couvre en général les dégâts causés aux bâtiments par un arbre tombé. Le dégagement et l'évacuation de l'arbre ne sont pas toujours pris en charge, surtout quand il n'a rien abîmé. Lisez votre contrat ou demandez à votre assureur, et gardez la facture de l'élagueur.</p>
    <p>Si l'arbre du voisin tombe chez vous pendant une tempête, c'est en général votre propre garantie tempête qui couvre vos dégâts : le vent est un événement que personne ne maîtrise. Le propriétaire de l'arbre n'est responsable que s'il était visiblement malade, mort ou mal entretenu avant la tempête. Il faut alors le prouver, d'où l'intérêt des photos.</p>
    <p>Pour faire dégager l'arbre, voir notre page <a href="/arbre-tombe-tempete-nantes/">arbre tombé après une tempête : intervention et prix</a>.</p>

    <h2>Arbre penché, fendu ou déraciné : est-il encore sûr ?</h2>
    <p>Certains signes doivent vous alerter, même si l'arbre est encore debout :</p>
    <ul>
      <li>la terre soulevée d'un côté du pied, ou des racines arrachées ;</li>
      <li>une fente dans le tronc ou à la fourche des grosses branches ;</li>
      <li>un arbre qui penche plus qu'avant la tempête ;</li>
      <li>une grosse branche cassée restée accrochée dans le houppier.</li>
    </ul>
    <p>Dans ces cas, faites-le voir par un élagueur. Selon l'état de l'arbre, une taille de sécurité suffit, ou il faut l'abattre.</p>
    <div class="inline-cta"><p>Un arbre abîmé chez vous ?</p><a class="btn btn-a" href="/tarifs-devis/">Envoyer une photo</a></div>

    <h2>Comment on dégage un arbre tombé</h2>
    <p>On commence par sécuriser les branches suspendues, puis on découpe l'arbre couché en libérant les tensions dans le bon ordre. Sur une toiture, les morceaux sont retenus à la corde et descendus un par un. Le bois peut être coupé en bûches et laissé sur place, le reste est évacué. Il reste ensuite la souche, qu'on peut rogner pour récupérer le terrain.</p>
    <p>Après une grosse tempête, les demandes arrivent toutes en même temps. On traite d'abord les arbres dangereux pour les personnes et les maisons, puis le reste dans l'ordre des appels.</p>

    <h2>Éviter le prochain dégât</h2>
    <p>Les arbres qui tombent sont souvent des arbres jamais entretenus, avec du bois mort ou un houppier trop lourd, ou des arbres aux racines abîmées par des travaux. Un contrôle et un élagage tous les quelques années, avant l'hiver, limitent beaucoup les risques. Sur les bords de Loire et dans l'estuaire, très exposés au vent d'ouest, c'est encore plus utile.</p>
    <p>À lire aussi : <a href="/abattage-arbre-nantes/">abattage d'arbre dangereux</a>, <a href="/dessouchage-nantes/">enlèvement des souches</a> et <a href="/conseils-jardin/prix-elagage-nantes/">prix d'un élagage</a>.</p>
""",
    faq=[
        ("L'assurance paie-t-elle l'évacuation d'un arbre tombé ?",
         "Ça dépend du contrat. Les dégâts aux bâtiments sont en général couverts par la garantie tempête. Le dégagement de l'arbre ne l'est pas toujours : vérifiez auprès de votre assureur."),
        ("Mon arbre est tombé chez le voisin, qui paie ?",
         "Lors d'une tempête, chacun fait en général jouer sa propre garantie tempête : le voisin déclare ses dégâts à son assureur. Votre responsabilité n'est engagée que si l'arbre était malade, mort ou mal entretenu avant. Prévenez votre assureur rapidement, avec des photos."),
        ("Puis-je découper moi-même un arbre tombé ?",
         "Un petit arbre au sol, oui avec prudence. Un gros tronc en tension, un arbre sur une toiture ou près d'un fil électrique, non : faites appel à un professionnel."),
    ],
    side=[("Abattage d'arbre", "/abattage-arbre-nantes/"), ("Élagage à Nantes", "/elagage-nantes/")] + SIDE_BLOG[:3],
    band="Un arbre abîmé par le vent ?",
))


# ---------------------------------------------------------------- 5. prix abattage
PAGES.append(dict(
    path="/conseils-jardin/prix-abattage-arbre/",
    title="Prix d'un abattage d'arbre près de Nantes | Jean Ferret",
    desc="Combien coûte l'abattage d'un arbre ? Nos prix selon la taille, l'arbre collé à la maison, la souche, le bois et les déchets. Devis gratuit sur photo.",
    h1="Prix d'un abattage d'arbre",
    intro="Le prix d'un abattage dépend de la hauteur de l'arbre, mais surtout de la place qu'il y a autour pour le faire tomber. Voici nos prix, évacuation comprise.",
    crumbs=[BLOG, ("Prix d'un abattage", "/conseils-jardin/prix-abattage-arbre/")],
    article=DATE2,
    img=("img/abattage-arbre-nantes-entaille-tronconneuse.webp",
         "Entaille d'abattage à la tronçonneuse au pied d'un arbre (photo d'illustration)"),
    body="""
    <h2>Nos prix d'abattage</h2>
    <div class="table-wrap"><table class="prices">
      <tr><th>Arbre</th><th>Prix indicatif, évacuation comprise</th></tr>
      <tr><td>Petit arbre, moins de 5 m</td><td>à partir de 260 €</td></tr>
      <tr><td>Arbre moyen, 5 à 10 m</td><td>à partir de 650 €</td></tr>
      <tr><td>Grand arbre, plus de 10 m</td><td>à partir de 1 040 €</td></tr>
      <tr><td>Arbre dangereux ou collé à la maison, démonté morceau par morceau</td><td>jusqu'à 4 550 €</td></tr>
    </table></div>
    <p class="note">Forfait selon le chantier, TVA non applicable (art. 293 B du CGI). Si vous gardez le bois et les branches, le prix baisse d'environ 25 %. Devis gratuit, prix fixé avant de commencer.</p>

    <h2>Abattage direct ou démontage : la vraie différence de prix</h2>
    <p>Quand il y a de la place, l'arbre est abattu d'un bloc : on taille une entaille du côté où il doit tomber, puis un trait d'abattage de l'autre côté, et l'arbre se couche dans l'axe prévu. C'est le cas le moins cher.</p>
    <p>Quand l'arbre est près d'une maison, d'une clôture, d'une route ou d'une ligne, il ne peut pas tomber entier. On le démonte du haut vers le bas : chaque morceau est coupé puis descendu à la corde, sans rien lâcher sur le toit ou la pelouse. Ce travail demande plus de temps et plus de monde, et c'est ce qui explique les prix du haut du tableau. Tout est expliqué dans notre article sur l'<a href="/conseils-jardin/abattage-par-demontage/">abattage par démontage</a>.</p>

    <h2>Ce qui fait monter le prix</h2>
    <ul>
      <li>pas d'accès pour la nacelle ou le broyeur, donc tout sort à la main ;</li>
      <li>un arbre mort ou creux, qui casse de façon moins prévisible ;</li>
      <li>un gros volume de bois et de branches à évacuer ;</li>
      <li>une ligne électrique ou téléphonique à proximité, qui impose des démarches avant le chantier.</li>
    </ul>

    <h2>La souche et le bois</h2>
    <p>Après l'abattage, la souche est coupée au ras du sol. Elle peut rester, mais elle fera parfois des rejets et empêche de replanter au même endroit. Pour la faire disparaître, l'<a href="/dessouchage-nantes/">enlèvement de souche</a> commence à 260 € pour une petite souche, et peut aller jusqu'à 2 600 € pour une très grosse.</p>
    <p>Le tronc peut être coupé en bûches et laissé sur place pour votre cheminée : vous payez moins cher et vous gardez du bois de chauffage.</p>
    <div class="inline-cta"><p>Une photo de l'arbre et de ce qu'il y a autour suffit pour un premier prix.</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Faut-il une autorisation ?</h2>
    <p>Dans la plupart des jardins, non. Une démarche en mairie est nécessaire si l'arbre est protégé par le plan local d'urbanisme, par exemple en espace boisé classé, ou situé en secteur protégé. Près d'une ligne électrique, une déclaration de travaux est obligatoire avant d'intervenir. Et on évite d'abattre au printemps, quand les oiseaux nichent, sauf arbre dangereux.</p>
    <p>La meilleure période va de l'automne à la fin de l'hiver. Tous nos prix sont sur la page <a href="/tarifs-devis/">tarifs et devis</a>, et le détail de nos méthodes sur la page <a href="/abattage-arbre-nantes/">abattage d'arbre</a>.</p>
""",
    faq=[
        ("Combien coûte l'abattage d'un arbre de 10 m ?",
         "À partir de 650 € chez nous, évacuation comprise, s'il peut tomber entier. S'il faut le démonter près d'une maison, le prix monte selon le travail."),
        ("L'enlèvement de la souche est-il compris ?",
         "Non, la souche est coupée au ras du sol. Son enlèvement est un travail à part, à partir de 260 € pour une petite souche."),
        ("Peut-on garder le bois après l'abattage ?",
         "Oui. Le tronc est coupé en bûches et laissé sur place, et le prix baisse d'autant."),
    ],
    side=[("Abattage d'arbre", "/abattage-arbre-nantes/"), ("Enlèvement de souches", "/dessouchage-nantes/"),
          ("Tous les tarifs", "/tarifs-devis/")] + [SIDE_BLOG[1], SIDE_BLOG[3]],
    band="Un arbre à abattre ?",
))

# ---------------------------------------------------------------- 6. prix haie au mètre
PAGES.append(dict(
    path="/conseils-jardin/prix-taille-haie-metre/",
    title="Prix d'une taille de haie au mètre | Jean Ferret",
    desc="Combien coûte le mètre de haie à tailler ? Nos prix selon la hauteur et les faces, ramassage compris, et ce qui fait varier le devis. Estimation gratuite.",
    h1="Prix d'une taille de haie au mètre",
    intro="On chiffre une haie au forfait, mais le prix au mètre aide à se faire une idée. Pour une haie de 2 m taillée sur les deux faces et le dessus, comptez autour de 17 € le mètre, ramassage compris.",
    crumbs=[BLOG, ("Prix d'une haie au mètre", "/conseils-jardin/prix-taille-haie-metre/")],
    article=DATE2,
    img=("img/taille-haie-nantes-haie-conifere-taille-haie.webp",
         "Haie de conifères en cours de taille (photo d'illustration)"),
    body="""
    <h2>Notre point de repère</h2>
    <p>Une haie de 30 m, environ 2 m de haut, taillée sur les deux faces et le dessus, avec ramassage et évacuation : environ 500 €. Soit à peu près 17 € le mètre.</p>

    <h2>Prix indicatif au mètre selon la hauteur</h2>
    <div class="table-wrap"><table class="prices">
      <tr><th>Hauteur de la haie</th><th>Deux faces et dessus, ramassage compris</th></tr>
      <tr><td>Jusqu'à 1,50 m</td><td>environ 13 € le mètre</td></tr>
      <tr><td>1,50 à 2,50 m</td><td>environ 17 € le mètre</td></tr>
      <tr><td>2,50 à 3,50 m</td><td>environ 22 € le mètre</td></tr>
      <tr><td>Plus de 3,50 m</td><td>environ 27 € le mètre</td></tr>
    </table></div>
    <p class="note">Ordres de grandeur tirés de notre barème, pour une haie en bon état et accessible. Le prix final est un forfait donné après visite, TVA non applicable (art. 293 B du CGI). Petit chantier : 100 € minimum.</p>

    <h2>Et si on ne taille qu'une partie ?</h2>
    <ul>
      <li><strong>Votre côté et le dessus</strong> : environ 60 % du prix complet. C'est le cas le plus courant quand le voisin s'occupe de sa face.</li>
      <li><strong>Les deux faces sans le dessus</strong> : environ 80 %.</li>
      <li><strong>Le dessus seul</strong>, pour réduire la hauteur : environ un tiers du prix complet, mais une forte réduction sur une vieille haie demande plus de travail.</li>
      <li><strong>Vous gardez les déchets</strong> : le prix baisse d'environ 25 %.</li>
    </ul>

    <h2>Ce qui fait varier le prix</h2>
    <p>La longueur et la hauteur font l'essentiel, mais trois choses changent beaucoup le devis. L'épaisseur : une haie de thuyas qui n'a pas été taillée depuis des années donne deux à trois fois plus de déchets. L'accès à l'arrière : une haie collée à un mur ou à la clôture du voisin se taille plus lentement. Et l'essence : un laurier-palme aux grandes feuilles se finit souvent au sécateur pour rester propre.</p>
    <div class="inline-cta"><p>Donnez la longueur et la hauteur, ajoutez une photo : vous voyez le prix tout de suite.</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Tailler ou arracher ?</h2>
    <p>Une haie trop haute, dégarnie du bas ou malade revient parfois plus cher à rattraper qu'à remplacer. L'arrachage, avec les souches, se chiffre au cas par cas. On peut ensuite replanter ou poser une <a href="/cloture-claustra-nantes/">clôture</a>. Pour la bonne période, voyez <a href="/conseils-jardin/quand-tailler-une-haie/">quand tailler une haie</a>, et pour le service complet la page <a href="/taille-haie-nantes/">taille de haies</a>.</p>
""",
    faq=[
        ("Quel est le prix au mètre d'une taille de haie ?",
         "Autour de 17 € le mètre pour une haie de 2 m taillée sur les deux faces et le dessus, ramassage compris. Moins pour une haie basse, plus pour une haie haute."),
        ("Le ramassage est-il compris ?",
         "Oui, le ramassage et l'évacuation des déchets sont compris. Si vous les gardez, le prix baisse d'environ 25 %."),
        ("Pourquoi un forfait plutôt qu'un prix au mètre ?",
         "Parce que l'épaisseur, l'accès et l'essence changent beaucoup le travail. Le prix au mètre donne une idée, le forfait fixe le prix avant le chantier."),
    ],
    side=[("Taille de haies près de Nantes", "/taille-haie-nantes/"), ("Clôtures et claustras", "/cloture-claustra-nantes/"),
          ("Tous les tarifs", "/tarifs-devis/")] + [SIDE_BLOG[0], SIDE_BLOG[2]],
    band="Une haie à tailler ?",
))

# ---------------------------------------------------------------- 7. abattage par démontage
PAGES.append(dict(
    path="/conseils-jardin/abattage-par-demontage/",
    title="Abattage par démontage près d'une maison | Jean Ferret",
    desc="Arbre trop près de la maison pour tomber entier ? On le démonte morceau par morceau, nacelle ou grimpe. Méthode, prix, exemple près de Nantes.",
    h1="Abattage par démontage : abattre un arbre près d'une maison",
    intro="Quand un arbre n'a pas la place de tomber, on ne le couche pas d'un bloc : on le démonte du haut vers le bas, morceau par morceau. C'est ce qu'on a fait sur ces bouleaux à Saint-Étienne-de-Montluc.",
    crumbs=[BLOG, ("Abattage par démontage", "/conseils-jardin/abattage-par-demontage/")],
    article=DATE3,
    img=("img/elagage-nacelle-saint-etienne-de-montluc.webp",
         "Abattage par démontage de bouleaux à la nacelle par Jean Ferret Paysage, à Saint-Étienne-de-Montluc"),
    body="""
    <p class="note">Photo : un de nos chantiers à Saint-Étienne-de-Montluc. Les bouleaux sont démontés à la nacelle, tronçon par tronçon, à quelques mètres des maisons et des clôtures.</p>

    <h2>Quand faut-il démonter un arbre ?</h2>
    <p>Pour abattre un arbre d'un seul coup, il faut une place libre au moins aussi longue que l'arbre est haut, du côté où il va tomber. Dans un jardin de lotissement ou de bourg, c'est rarement le cas. On démonte quand l'arbre est près :</p>
    <ul>
      <li>d'une maison, d'une véranda ou d'un abri ;</li>
      <li>d'une clôture, d'un mur ou du jardin du voisin ;</li>
      <li>d'une route, d'un trottoir ou d'une ligne électrique ou téléphonique ;</li>
      <li>d'autres arbres qu'on veut garder.</li>
    </ul>
    <p>On démonte aussi les arbres morts ou creux, même quand il y a de la place : leur chute est moins prévisible.</p>

    <h2>Comment se passe un démontage</h2>
    <ol>
      <li><strong>On commence par les branches.</strong> Elles sont coupées une par une, du haut vers le bas, et descendues ou lâchées dans une zone dégagée.</li>
      <li><strong>Puis le tronc, par tronçons.</strong> On le recoupe en morceaux courts depuis le haut. Près d'un toit, chaque morceau est retenu à la corde et descendu doucement : c'est ce qu'on appelle le démontage en rétention.</li>
      <li><strong>On finit au ras du sol.</strong> Il ne reste que la souche, qu'on peut <a href="/dessouchage-nantes/">enlever ensuite</a> si vous voulez replanter ou récupérer la place.</li>
      <li><strong>On range.</strong> Branches broyées ou évacuées, bois coupé en bûches si vous le gardez, terrain nettoyé.</li>
    </ol>

    <h2>Nacelle ou grimpe ?</h2>
    <p>Quand le camion nacelle peut s'approcher, comme sur les bouleaux de la photo, on travaille depuis le panier : c'est plus rapide et plus sûr, et le chantier coûte souvent moins cher. Quand l'arbre est au fond d'un jardin sans accès, l'élagueur monte dans l'arbre, encordé, et fait le même travail depuis le tronc. On vous dit quelle méthode on prévoit lors de la visite, qui est gratuite.</p>
    <div class="inline-cta"><p>Un arbre trop près de la maison ? Envoyez une photo avec ce qu'il y a autour.</p><a class="btn btn-a" href="/tarifs-devis/">Estimer mon prix</a></div>

    <h2>Combien coûte un abattage par démontage ?</h2>
    <p>Plus qu'un abattage direct, parce qu'il y a beaucoup plus de coupes et de manutention. Chez nous, un abattage commence à 260 € pour un petit arbre, et un grand arbre démonté morceau par morceau près d'une maison peut aller jusqu'à 4 550 €, évacuation comprise. Si vous gardez le bois, le prix baisse.</p>
    <p class="note">Forfait selon le chantier, TVA non applicable (art. 293 B du CGI). Le détail est sur la page <a href="/conseils-jardin/prix-abattage-arbre/">prix d'un abattage</a>.</p>

    <h2>Avant le chantier</h2>
    <p>Dans la plupart des jardins, il n'y a pas d'autorisation à demander. Il faut une démarche en mairie si l'arbre est protégé par le plan local d'urbanisme, et une déclaration avant travaux près d'une ligne électrique : on vous le signale lors de la visite. Si des branches passent chez le voisin, prévenez-le : il faudra peut-être passer par son jardin.</p>
    <p>Pour en savoir plus sur nos méthodes, voir la page <a href="/abattage-arbre-nantes/">abattage d'arbre</a> et celle de l'<a href="/abattage-arbre-nantes/abattage-arbre-saint-etienne-de-montluc/">abattage à Saint-Étienne-de-Montluc</a>.</p>
""",
    faq=[
        ("Quelle différence entre abattage et démontage ?",
         "L'abattage direct couche l'arbre entier d'un coup. Le démontage le découpe du haut vers le bas, morceau par morceau, quand il n'a pas la place de tomber."),
        ("Le démontage abîme-t-il la pelouse ou le toit ?",
         "Non, c'est justement fait pour ça : près d'un toit, chaque morceau est retenu à la corde et descendu doucement."),
        ("Faut-il une nacelle pour démonter un arbre ?",
         "Pas toujours. La nacelle va plus vite quand elle peut s'approcher. Sinon, l'élagueur grimpe dans l'arbre, encordé."),
        ("La souche est-elle enlevée ?",
         "Elle est coupée au ras du sol. Son enlèvement est un travail à part, à partir de 260 € pour une petite souche."),
    ],
    side=[("Abattage d'arbre", "/abattage-arbre-nantes/"), ("Prix d'un abattage", "/conseils-jardin/prix-abattage-arbre/"),
          ("Enlèvement de souches", "/dessouchage-nantes/"), ("Arbre tombé après tempête", "/arbre-tombe-tempete-nantes/")],
    band="Un arbre à démonter près de la maison ?",
))

<?php require dirname(__DIR__) . '/lib/devis-lib.php'; ?><!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Conditions générales de vente | Jean Ferret Paysage</title>
<meta name="description" content="Conditions générales de vente de Jean Ferret Paysage : devis, prix, exécution des travaux, paiement, droit de rétractation, assurance et médiation.">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://jeanferretpaysage.fr/conditions-generales/">
<link rel="stylesheet" href="/css/style.css?v=20261118a">
<link rel="icon" href="/img/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
</head>
<body>

<div class="topbar"><div class="in">
  <a href="tel:+33610641947">06 10 64 19 47 · lun.-sam. 9h-19h</a>
  <span>Saint-Étienne-de-Montluc · Nantes et 30 km autour</span>
</div></div>

<header class="site-header"><div class="in">
  <a class="logo" href="/" aria-label="Jean Ferret Paysage, accueil">
    <img src="/img/logo.svg" width="52" height="52" alt="Logo Jean Ferret Paysage">
    <span><b>Jean Ferret</b><small>Paysage · Élagage</small></span>
  </a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav class="menu" id="menu" aria-label="Menu principal"><ul>
    <li><a href="/elagage-nantes/">Élagage</a></li>
    <li><a href="/abattage-arbre-nantes/">Abattage</a></li>
    <li><a href="/taille-haie-nantes/">Haies</a></li>
    <li><a href="/dessouchage-nantes/">Souches</a></li>
    <li><a href="/tonte-entretien-jardin-nantes/">Jardin</a></li>
    <li><a href="/cloture-claustra-nantes/">Clôtures</a></li>
    <li><a href="/arbre-tombe-tempete-nantes/">Tempête</a></li>
    <li><a href="/conseils-jardin/">Conseils</a></li>
    <li><a href="/faq/">FAQ</a></li>
    <li><a class="cta" href="/tarifs-devis/">Estimer mon prix</a></li>
  </ul></nav>
</div></header>

<main>
<section><div class="in prose">
<h1 style="font-size:2rem;margin-bottom:8px">Conditions générales de vente</h1>
<p class="note"><?= CGV_VERSION ?> · Ces conditions sont jointes à chaque devis.</p>
<?php foreach (cgv() as $a): ?>
<h2><?= h($a[0]) ?></h2>
<p><?= h($a[1]) ?></p>
<?php endforeach; ?>
<h2>Formulaire de rétractation</h2>
<p style="white-space:pre-line"><?= h(formulaire_retractation()) ?></p>
</div></section>
</main>

<footer class="site-footer"><div class="in">
  <div class="foot-cols">
    <div><h2>Nos services</h2><ul><li><a href="/elagage-nantes/">Élagage</a></li><li><a href="/abattage-arbre-nantes/">Abattage d'arbre</a></li><li><a href="/arbre-tombe-tempete-nantes/">Arbre tombé après tempête</a></li><li><a href="/taille-haie-nantes/">Taille et abattage de haies</a></li><li><a href="/dessouchage-nantes/">Enlèvement de souches</a></li><li><a href="/tonte-entretien-jardin-nantes/">Tonte et entretien</a></li><li><a href="/creation-pelouse-nantes/">Création de pelouse</a></li><li><a href="/terrassement-nantes/">Terrassement et mise à niveau</a></li><li><a href="/cloture-claustra-nantes/">Clôtures et claustras</a></li></ul></div>
    <div><h2>Élagage près de chez vous</h2><ul><li><a href="/elagage-nantes/elagage-saint-etienne-de-montluc/">Saint-Étienne-de-Montluc</a></li><li><a href="/elagage-nantes/elagage-coueron/">Couëron</a></li><li><a href="/elagage-nantes/elagage-saint-herblain/">Saint-Herblain</a></li><li><a href="/elagage-nantes/elagage-sautron/">Sautron</a></li><li><a href="/elagage-nantes/elagage-orvault/">Orvault</a></li><li><a href="/elagage-nantes/elagage-reze/">Rezé</a></li><li><a href="/elagage-nantes/elagage-savenay/">Savenay</a></li><li><a href="/elagage-nantes/elagage-vigneux-de-bretagne/">Vigneux-de-Bretagne</a></li><li><a href="/elagage-nantes/#communes">Toutes les communes</a></li></ul></div>
    <div><h2>Infos</h2><ul><li><a href="/tarifs-devis/">Tarifs et devis</a></li><li><a href="/contact/">Contact</a></li><li><a href="/faq/">Questions fréquentes</a></li><li><a href="/conseils-jardin/">Conseils jardin</a></li></ul></div>
  </div>
  <div class="foot-bas">
    <span>Jean Ferret Paysage · 4 le Gendre Moreau, 44360 Saint-Étienne-de-Montluc · <a href="tel:+33610641947">06 10 64 19 47</a> · lun.-sam. 9h-19h</span>
    <span><a href="/mentions-legales/">Mentions légales</a> · <a href="/confidentialite/">Confidentialité et cookies</a> · <a href="/conditions-generales/">Conditions générales</a></span>
  </div>
</div></footer>

<nav class="mbar" aria-label="Contact rapide"><a href="tel:+33610641947">Appeler</a><a href="/tarifs-devis/">Devis photo</a></nav>

<script>
(function(){var t=document.querySelector('.menu-toggle'),m=document.getElementById('menu');
t.addEventListener('click',function(){var o=m.classList.toggle('open');t.setAttribute('aria-expanded',o)});})();
</script>
<script src="/js/consentement.js?v=3" defer></script>
</body>
</html>

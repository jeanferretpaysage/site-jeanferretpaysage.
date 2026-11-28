/* Bandeau cookies conforme CNIL + Google Consent Mode v2.
   Tant que GA_ID et ADS_ID sont vides, aucun cookie n'est déposé et aucun bandeau ne s'affiche.
   Pour activer : renseigner l'identifiant Google Analytics (G-XXXX) et/ou Google Ads (AW-XXXX). */
(function () {
  var GA_ID = 'G-TYMT2H2V6Y';
  var ADS_ID = '';  // ex. 'AW-123456789'
  var GTM_ID = 'GTM-MRMPLJ2R';  // Google Tag Manager, ex. 'GTM-ABC1234' (ne pas y remettre GA4, déjà chargé ici)
  var CLARITY_ID = 'zkwgyuwzh1'; // Microsoft Clarity, ex. 'abcd1234ef'
  var CLE = 'jf-cookies', DUREE = 182 * 24 * 3600 * 1000; // choix gardé 6 mois

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' });

  function lire() { try { var c = JSON.parse(localStorage.getItem(CLE)); return c && Date.now() - c.t < DUREE ? c.v : null; } catch (e) { return null; } }
  function ecrire(v) { try { localStorage.setItem(CLE, JSON.stringify({ v: v, t: Date.now() })); } catch (e) {} }
  var charge = false;
  function activer() {
    gtag('consent', 'update', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'denied', analytics_storage: 'granted' });
    if (charge) return; charge = true;
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + (GA_ID || ADS_ID); document.head.appendChild(s);
    gtag('js', new Date()); if (GA_ID) gtag('config', GA_ID); if (ADS_ID) gtag('config', ADS_ID);
    if (GTM_ID) {
      dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
      var g = document.createElement('script'); g.async = true; g.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID; document.head.appendChild(g);
    }
    if (CLARITY_ID) {
      window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
      var c = document.createElement('script'); c.async = true; c.src = 'https://www.clarity.ms/tag/' + CLARITY_ID; document.head.appendChild(c);
      window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
    }
  }
  function bandeau() {
    if (document.getElementById('jf-cookies')) return;
    var b = document.createElement('div'); b.id = 'jf-cookies'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookies');
    b.innerHTML = '<p><strong>Cookies</strong> · Avec votre accord, nous mesurons la fréquentation du site (Google Analytics, Microsoft Clarity) et l’efficacité de nos annonces Google. Aucune donnée n’est vendue. <a href="/confidentialite/#cookies">En savoir plus</a></p>'
      + '<div><button type="button" data-c="non">Refuser</button><button type="button" data-c="oui">Accepter</button></div>';
    b.addEventListener('click', function (e) { var v = e.target.getAttribute('data-c'); if (!v) return; ecrire(v); if (v === 'oui') activer(); else gtag('consent', 'update', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' }); b.remove(); });
    var st = document.createElement('style');
    st.textContent = '#jf-cookies{position:fixed;left:12px;right:12px;bottom:76px;z-index:60;max-width:560px;margin:0 auto;background:#fff;color:#1d2a1f;border:1px solid #dde3dc;border-radius:8px;box-shadow:0 6px 24px rgba(0,0,0,.18);padding:14px 16px;font-size:.88rem}'
      + '#jf-cookies p{margin:0 0 10px}#jf-cookies div{display:flex;gap:8px}#jf-cookies button{flex:1;padding:10px;border-radius:6px;font-weight:700;cursor:pointer;border:2px solid #1f4d2e;background:#fff;color:#1f4d2e}'
      + '#jf-cookies button[data-c=oui]{background:#1f4d2e;color:#fff}@media(min-width:900px){#jf-cookies{bottom:16px}}';
    document.head.appendChild(st); document.body.appendChild(b);
  }
  var actif = GA_ID || ADS_ID || GTM_ID || CLARITY_ID;
  document.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('[data-cookies]')) return;
    e.preventDefault();
    if (actif) bandeau(); else alert('Aucun cookie de mesure n’est utilisé sur ce site pour le moment.');
  });
  if (!actif) return;

  /* Événements clés (envoyés seulement si le visiteur a accepté) :
     clic_telephone, envoi_photos, demande_devis (page merci = demande vraiment partie). */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a) gtag('event', 'clic_telephone', { emplacement: a.closest('.mbar') ? 'barre_mobile' : (a.closest('header') ? 'entete' : (a.closest('footer') ? 'pied' : 'contenu')), page: location.pathname, transport_type: 'beacon' });
  });
  document.addEventListener('submit', function (e) {
    if (e.defaultPrevented) return;
    var n = 0; e.target.querySelectorAll('input[type=file]').forEach(function (f) { n += f.files ? f.files.length : 0; });
    if (n) gtag('event', 'envoi_photos', { nb_photos: n, page: location.pathname, transport_type: 'beacon' });
  });

  var choix = lire();
  if (choix === 'oui') activer(); else if (choix === null) document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', bandeau) : bandeau();
  if (location.pathname === '/merci.html') gtag('event', 'demande_devis', { devis_auto: /devis=1/.test(location.search) ? 'oui' : 'non' });
})();

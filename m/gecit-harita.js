/*
 * Geçit sayfası sürücü kartının küçük haritası (8 Ara 2026; üretici uret.py › gecit_kart).
 * Kaynak sitenin kendi haritası: web tur oluşturucunun MapLibre'si (/m/tur/lib) ve karo ucu (rota.motoseyir-app.com/w/web/k,
 * OpenStreetMap verisi, Protomaps şeması; atıf haritanın köşesinde). Anahtar yok, yeni servis yok.
 * TEMBEL: kütüphane, stil ve karolar yalnız kart ekrana yaklaşınca VE sayfa yüklendikten sonra iner (LCP'ye girmez).
 * Yer önceden ayrılmış (CSS aspect-ratio), harita gelince yerleşim kaymaz. Harita kıpırdamaz (interactive:false): telefonda
 * kaydırma parmağı haritaya takılmaz; geçidin iğnesi kutunun ortasında sabit (CSS), harita da geçide ortalı.
 * Bir şey ters giderse (WebGL yok, ağ hatası) kutu olduğu gibi kalır: zemin + iğne. Hata gösterilmez.
 */
(function () {
  var el = document.querySelector('.surucu-harita');
  if (!el || !('IntersectionObserver' in window) || !window.fetch) return;
  var lat = parseFloat(el.getAttribute('data-lat')), lon = parseFloat(el.getAttribute('data-lon'));
  var dil = el.getAttribute('data-dil') || 'en';
  if (!isFinite(lat) || !isFinite(lon)) return;
  // Harita görünür olunca ~0,5–1 MB iniyor (kütüphane ~270 KB, yazı ~150 KB, Alp karoları 2–4 × 75–130 KB): veri tasarrufu
  // açıksa ya da bağlantı 2G ise hiç yüklenmez, kutu zemin + iğne kalır.
  var bag = navigator.connection;
  if (bag && (bag.saveData || /(^|-)2g$/.test(bag.effectiveType || ''))) return;
  var LIB = '/m/tur/lib/maplibre-gl-5.24.0';
  var basladi = false;

  function webgl() {
    try { var c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; }
  }

  function kur() {
    if (basladi) return;
    basladi = true;
    if (!webgl()) return;
    var css = document.createElement('link');
    css.rel = 'stylesheet'; css.href = LIB + '.css';
    document.head.appendChild(css);
    var js = document.createElement('script');
    js.src = LIB + '.js'; js.async = true;
    js.onload = function () {
      fetch('/m/tur/harita/stil.json?v=k3').then(function (r) { return r.json(); }).then(function (stil) {
        stil.glyphs = location.origin + stil.glyphs;
        stil.sprite = location.origin + stil.sprite;
        if (stil.sources && stil.sources.protomaps) stil.sources.protomaps.attribution = '';
        stil.layers.forEach(function (l) {
          if (l.type === 'background' && l.paint) l.paint['background-color'] = '#e2dfda';
          var tf = dil !== 'tr' && l.layout && l.layout['text-field'];
          if (!tf) return;
          var j = JSON.stringify(tf);
          if (j.indexOf('name:tr') >= 0) l.layout['text-field'] = JSON.parse(j.split('name:tr').join('name:' + dil));
        });
        var azHareket = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
        var harita = new maplibregl.Map({
          container: el, style: stil, center: [lon, lat], zoom: 10.8, interactive: false, attributionControl: false,
          fadeDuration: azHareket ? 0 : 200, refreshExpiredTiles: false
        });
        harita.addControl(new maplibregl.AttributionControl({
          compact: false,
          customAttribution: '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a> · <a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a>'
        }), 'bottom-right');
        harita.once('load', function () { el.classList.add('hazir'); });
        harita.on('error', function () { /* kutu zemin + iğne olarak kalır */ });
        if (window.ResizeObserver) new ResizeObserver(function () { harita.resize(); }).observe(el);
      }).catch(function () { /* sessiz */ });
    };
    document.head.appendChild(js);
  }

  function yuklenince(f) {
    if (document.readyState === 'complete') setTimeout(f, 0);
    else window.addEventListener('load', function () { setTimeout(f, 0); });
  }

  var gozcu = new IntersectionObserver(function (girdiler) {
    for (var i = 0; i < girdiler.length; i++) {
      if (girdiler[i].isIntersecting) { gozcu.disconnect(); yuklenince(kur); return; }
    }
  }, { rootMargin: '200px 0px' });
  gozcu.observe(el);
})();

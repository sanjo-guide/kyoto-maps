/* JRのパスのページ（passes/）: 言語の切り替え。選んだ言語はトップページ・各マップと共通の保存先に書く */
(function () {
  var KEYS = ['kyoto-maps-lang', 'kanazawa-lang'];
  function load() {
    var q = (location.search.match(/[?&]lang=(ja|en)\b/) || [])[1];
    if (q) return q;
    try { var s = localStorage.getItem(KEYS[0]); if (s === 'ja' || s === 'en') return s; } catch (e) {}
    return /^ja\b/i.test((navigator.languages || [navigator.language || ''])[0] || '') ? 'ja' : 'en';
  }
  function apply(lang) {
    document.documentElement.lang = lang;
    document.querySelectorAll('[data-' + lang + ']').forEach(function (el) { el.innerHTML = el.getAttribute('data-' + lang); });
    document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lang === lang)); });
    var t = document.querySelector('meta[name="title-' + lang + '"]');
    if (t) document.title = t.content;
  }
  document.querySelector('.lang').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-lang]'); if (!b) return;
    KEYS.forEach(function (k) { try { localStorage.setItem(k, b.dataset.lang); } catch (err) {} });
    apply(b.dataset.lang);
  });
  apply(load());
})();

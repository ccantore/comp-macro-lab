(function() {
  function setLang(lang) {
    document.body.setAttribute('data-lang', lang);
    try { localStorage.setItem('zuel_lang', lang); } catch (e) {}
    document.querySelectorAll('.lang-switch button').forEach(function(btn) {
      btn.classList.toggle('active', btn.getAttribute('data-set-lang') === lang);
    });
  }
  document.addEventListener('DOMContentLoaded', function() {
    var saved = 'both';
    try { saved = localStorage.getItem('zuel_lang') || 'both'; } catch (e) {}
    setLang(saved);
    document.querySelectorAll('.lang-switch button').forEach(function(btn) {
      btn.addEventListener('click', function() {
        setLang(btn.getAttribute('data-set-lang'));
      });
    });
    var search = document.getElementById('glossary-search');
    if (search) {
      search.addEventListener('input', function() {
        var q = search.value.trim().toLowerCase();
        document.querySelectorAll('#glossary-table tbody tr').forEach(function(row) {
          row.style.display = row.textContent.toLowerCase().indexOf(q) !== -1 ? '' : 'none';
        });
      });
    }
    document.querySelectorAll('[data-copy]').forEach(function(btn) {
      btn.addEventListener('click', function() {
        var target = document.getElementById(btn.getAttribute('data-copy'));
        if (target && navigator.clipboard) {
          navigator.clipboard.writeText(target.textContent);
          var label = btn.textContent;
          btn.textContent = 'Copied';
          setTimeout(function() { btn.textContent = label; }, 1500);
        }
      });
    });
  });
})();

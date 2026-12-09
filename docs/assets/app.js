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
    function selectFallback(el, btn, label) {
      try {
        var range = document.createRange();
        range.selectNodeContents(el);
        var sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
      } catch (e) {}
      var lang = document.body.getAttribute('data-lang') || 'both';
      btn.textContent = lang === 'zh' ? '请按 Ctrl/Cmd+C 复制' : (lang === 'en' ? 'Press Ctrl/Cmd+C' : 'Press Ctrl/Cmd+C · 请手动复制');
      setTimeout(function() { btn.textContent = label; }, 2500);
    }
    document.querySelectorAll('[data-copy]').forEach(function(btn) {
      btn.addEventListener('click', function() {
        var target = document.getElementById(btn.getAttribute('data-copy'));
        if (!target) return;
        var label = btn.textContent;
        var lang = document.body.getAttribute('data-lang') || 'both';
        var okText = lang === 'zh' ? '已复制' : (lang === 'en' ? 'Copied' : 'Copied · 已复制');
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(target.textContent).then(function() {
            btn.textContent = okText;
            setTimeout(function() { btn.textContent = label; }, 1500);
          }).catch(function() {
            selectFallback(target, btn, label);
          });
        } else {
          selectFallback(target, btn, label);
        }
      });
    });
  });
})();

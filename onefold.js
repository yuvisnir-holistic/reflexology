/* פתיחת קופסה מקפלת את כל הקופסאות האחרות בעמוד, וגם את מה שנפתח בתוכן. נשארת רק הקופסה שנפתחה, עם מה שהיא נמצאת בתוכו.
   משותף לכתר ולאתרים של יובל בלבד (נשמה ונשימה, כללי ההשקטה, שביל הפיוס, מפת הגוף, רפלקסולוגיה). לא לדפים של המטופלים ולא לקליניקה. (24.12.2026) */
(function(){
  var DLG = '.overlay,.modal,.viewer,[role="dialog"],.sheet,#nsPick,#pickModal', TG = /toggle\(\s*['"]open['"]\s*\)|toggleCard|toggleStep/;
  function isBox(el){ if(el.tagName === 'DETAILS') return true; var h = el.firstElementChild; return el.matches('.card,.step-card,.acc-card') || !!(h && TG.test(h.getAttribute('onclick') || '')); }
  function isOpen(el){ return el.tagName === 'DETAILS' ? el.open : el.classList.contains('open'); }
  function shut(el){ if(el.tagName === 'DETAILS'){ el.open = false; return; } var k = [].slice.call(el.children, 1); k.forEach(function(x){ x.style.transition = 'none'; }); el.classList.remove('open'); setTimeout(function(){ k.forEach(function(x){ x.style.removeProperty('transition'); }); }, 60); var h = el.firstElementChild, x = h && (h.hasAttribute('aria-expanded') ? h : h.querySelector('[aria-expanded]')); if(x) x.setAttribute('aria-expanded', 'false'); }
  function others(box){ var root = box.closest(DLG); return [].filter.call(document.querySelectorAll('details[open],.open'), function(el){ return el !== box && !el.contains(box) && !box.contains(el) && el.closest(DLG) === root && !el.closest('header,nav') && isBox(el); }); }
  function only(box, head, top){ var l = others(box); if(!l.length) return; l.forEach(shut); var d = head.getBoundingClientRect().top - top; if(Math.abs(d) > 1) window.scrollBy({top:d, behavior:'instant'}); }
  /* הקופסה שהכותרת שלה נלחצה */
  function hit(t){ for(var b = t; b && b !== document.body; b = b.parentElement){ var p = b.parentElement; if(p && p.firstElementChild === b && p.tagName !== 'DETAILS' && isBox(p)) return p; } return null; }
  var was = null, wasOpen = false, wasTop = 0;
  function before(e){ was = e.target.closest ? hit(e.target) : null; if(was){ wasOpen = isOpen(was); wasTop = was.getBoundingClientRect().top; } }
  function after(){ if(was && !wasOpen && isOpen(was)) only(was, was, wasTop); was = null; }
  window.addEventListener('click', before, true);
  window.addEventListener('click', function(e){
    after(); var s = e.target.closest && e.target.closest('summary'), d = s && s.parentElement;
    if(!d || d.tagName !== 'DETAILS' || d.open || e.defaultPrevented || e.target.closest('a,button,input')) return;
    var top = s.getBoundingClientRect().top; e.preventDefault(); d.open = true; only(d, s, top);
  });
  window.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' ') before(e); }, true);
  window.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' ') after(); });
})();

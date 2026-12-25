/* קיפול התפריט הימני במחשב, כמו בקלוד. משותף למפת הגוף ולרפלקסולוגיה.
   הכפתור נשאר תמיד במקום, כך שאפשר לפתוח את התפריט שוב. הבחירה נשמרת. */
(function(){
  var KEY = 'ys-nav-off', off = false;
  try{ off = localStorage.getItem(KEY) === '1'; }catch(e){}
  var IC = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M15 3v18"/></svg>';
  var css = ''
    + '.nf-tgl{display:none}'
    + '@media screen and (min-width:761px){'
    + 'html body .nf-tgl{display:grid;place-items:center;position:fixed;top:14px;right:calc(11.5rem - 46px);z-index:1800;width:36px;height:36px;padding:0;margin:0;border-radius:50%;border:0;background:transparent;color:var(--ds-muted,#5A6762);cursor:pointer;transition:right .22s ease,background .15s}'
    + 'html body .nf-tgl:hover{background:var(--ds-active,#E8F0E5);color:var(--ds-ink,#1F2E29)}'
    + 'html body .nf-tgl:focus-visible{outline:2px solid var(--ds-primary,#1E4744);outline-offset:2px}'
    + 'html body .ds-nav .ds-nav-brand{padding-inline-end:44px}'
    + 'html body .ds-nav{transition:transform .22s ease}'
    + 'html.nf-off{--nav-w:56px}'
    + 'html.nf-off body .ds-nav{transform:translateX(100%);visibility:hidden}'
    + 'html.nf-off body .nf-tgl{right:12px;background:var(--ds-card,#fff);border:1px solid var(--ds-border,#E6E1D5);box-shadow:0 2px 8px rgba(20,35,30,.08)}'
    + '}'
    + '@media print{.nf-tgl{display:none!important}}'
    /* קו תחתון דק ועדין לכל הקישורים (כלל לכל האתרים) */
    + 'html body *:not(#a):not(#b):not(#c){text-decoration-thickness:1px!important;text-underline-offset:.22em!important;text-decoration-color:var(--ds-border,rgba(120,110,95,.45))!important}'
    + '@supports (color: color-mix(in oklab, red 50%, blue)){html body *:not(#a):not(#b):not(#c){text-decoration-color:color-mix(in oklab,currentColor 40%,transparent)!important}}';
  function apply(){
    document.documentElement.classList.toggle('nf-off', off);
    var b = document.getElementById('nfTgl');
    if(b){ var t = off ? 'פתיחת התפריט' : 'קיפול התפריט'; b.setAttribute('aria-expanded', String(!off)); b.setAttribute('aria-label', t); b.title = t; }
  }
  function mk(){
    if(!document.body || document.getElementById('nfTgl') || !document.querySelector('.ds-nav')) return;
    var st = document.createElement('style'); st.id = 'nfCss'; st.textContent = css; document.head.appendChild(st);
    var b = document.createElement('button'); b.type = 'button'; b.id = 'nfTgl'; b.className = 'nf-tgl'; b.innerHTML = IC;
    b.onclick = function(){ off = !off; try{ localStorage.setItem(KEY, off ? '1' : '0'); }catch(e){} apply(); };
    document.body.appendChild(b); apply();
  }
  /* קו תחתון מעוצב לקישורים (ulfade.js), כלל לכל האתרים */
  (function(){ if(window.__ulf || document.getElementById('ulfJs')) return; var s = document.createElement('script'); s.id = 'ulfJs'; s.src = 'ulfade.js?t=' + Math.floor(Date.now()/600000); (document.head || document.documentElement).appendChild(s); })();
  apply();
  /* שם האתר והעץ בראש התפריט מחזירים לדף הבית, הפריט הראשון בתפריט (25.12.2026) */
  document.addEventListener('click', function(e){
    var el = e.target.closest && e.target.closest('.ds-nav-brand, .k-tree'); if(!el) return;
    var nav = document.querySelector('.ds-nav'), first = nav && nav.querySelector('button[data-k]'); if(!first) return;
    e.preventDefault(); first.click(); try{ window.scrollTo({top:0, behavior:'smooth'}); }catch(x){}
  });
  (function(){ var st = document.createElement('style'); st.textContent = '.ds-nav-brand,.k-tree{cursor:pointer}@media (hover:hover){.ds-nav-brand:hover{opacity:.8}}'; (document.head || document.documentElement).appendChild(st); })();
  /* בלי הבזק של המסך הישן: הדף מוצג רק אחרי שהעיצוב החדש מוכן (ysPre בראש הדף) */
  function ready(){ requestAnimationFrame(function(){ requestAnimationFrame(function(){ setTimeout(function(){ document.documentElement.classList.add('ys-ready'); }, 40); }); }); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mk); else mk();
})();

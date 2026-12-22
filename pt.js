/* מעטפת משותפת לדפים שנשלחים למטופלים (שאלון, תרגול, אבחון), בשפת העיצוב של הקליניקה.
   כותרת אחידה, וגלגל הגדרות עם שני דברים בלבד: גודל טקסט ותצוגת יום או לילה.
   הקובץ נטען בראש הדף, לפני fontsize.js. */
(function(){
  if (window.__pt) return; window.__pt = true;
  var de = document.documentElement, KEY = 'pt-theme';
  window.YS_FONT_SIZES = [['0','קטן',0.92],['1','רגיל',1],['2','גדול',1.14]];
  function getT(){ var t; try{ t = localStorage.getItem(KEY); }catch(e){} return t === 'night' ? 'night' : 'day'; }
  function setT(t){ de.setAttribute('data-pt', t); try{ localStorage.setItem(KEY, t); }catch(e){}
    var m = document.querySelector('meta[name="theme-color"]'); if(!m){ m = document.createElement('meta'); m.name = 'theme-color'; document.head.appendChild(m); }
    m.content = t === 'night' ? '#1E4039' : '#FBF8F1'; }
  de.setAttribute('data-pt', getT());

  var css = `
html[data-pt="day"]{--pt-page:#F4F1EA;--pt-head:#FBF8F1;--pt-card:#FFFFFF;--pt-box:#FAF8F3;--pt-field:#FFFFFF;--pt-border:#E0DED5;--pt-ink:#24352F;--pt-muted:#55625C;--pt-primary:#1E3B35;--pt-primary-ink:#FCFBF7;--pt-active:#E4EDE2;--pt-active-ink:#1E3B35;--pt-shadow:0 1px 2px rgba(30,59,53,.05),0 8px 24px -18px rgba(30,59,53,.35)}
html[data-pt="night"]{--pt-page:#16332D;--pt-head:#1E4039;--pt-card:#1E4039;--pt-box:#244A42;--pt-field:#295047;--pt-border:#3F695E;--pt-ink:#F3EFE4;--pt-muted:#C6D4CD;--pt-primary:#BFD8C2;--pt-primary-ink:#12302A;--pt-active:#2B5349;--pt-active-ink:#F3EFE4;--pt-shadow:none;color-scheme:dark}
html[data-pt] body{background:var(--pt-page)!important;color:var(--pt-ink)!important}
/* כותרת אחידה */
html[data-pt] body > header.pt-head{position:relative!important;top:auto!important;background:var(--pt-head)!important;background-image:none!important;color:var(--pt-ink)!important;border-bottom:1px solid var(--pt-border)!important;text-align:center!important;padding:calc(22px + env(safe-area-inset-top,0px)) 56px 22px!important;box-shadow:none!important}
header.pt-head .ys-logo,header.pt-head .ys-tree{display:none!important}
header.pt-head .pt-tree{display:block;width:44px;height:44px;margin:0 auto 8px;background:var(--pt-primary);-webkit-mask:url(tree-mono-dark.png) center/contain no-repeat;mask:url(tree-mono-dark.png) center/contain no-repeat}
header.pt-head .pt-name{display:block;margin:0 0 2px;font:400 14px 'Assistant',system-ui,sans-serif;white-space:nowrap;color:var(--pt-muted);letter-spacing:.01em}
html[data-pt] body > header.pt-head h1{font-family:'Frank Ruhl Libre',Georgia,serif!important;font-weight:500!important;font-size:1.85rem!important;line-height:1.2!important;color:var(--pt-primary)!important;margin:0!important;text-wrap:balance}
header.pt-head .kick{display:none!important}
html[data-pt] body > header.pt-head .when,html[data-pt] body > header.pt-head .sub{display:block;margin:6px 0 0!important;color:var(--pt-muted)!important;font-size:1rem!important;opacity:1!important}
header.pt-head .in{max-width:720px;margin:0 auto}
@media (min-width:761px){ html[data-pt] body > header.pt-head{padding-top:calc(30px + env(safe-area-inset-top,0px))!important;padding-bottom:28px!important} header.pt-head .pt-tree{width:52px;height:52px} html[data-pt] body > header.pt-head h1{font-size:2.5rem!important} }
/* גלגל ההגדרות */
.pt-gear{position:absolute;top:calc(12px + env(safe-area-inset-top,0px));left:12px;z-index:5;width:44px;height:44px;border-radius:50%;border:0;background:transparent;color:var(--pt-muted);display:grid;place-items:center;cursor:pointer;padding:0}
.pt-gear:hover{background:color-mix(in oklab,var(--pt-ink) 7%,transparent)}
.pt-gear:focus-visible{outline:2px solid var(--pt-primary);outline-offset:2px}
.pt-gear svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pt-panel{position:absolute;top:calc(60px + env(safe-area-inset-top,0px));left:12px;z-index:40;width:min(18rem,calc(100vw - 24px));background:var(--pt-card);color:var(--pt-ink);border:1px solid var(--pt-border);border-radius:18px;box-shadow:0 18px 40px -14px rgba(0,0,0,.35);padding:16px;text-align:right;display:none}
.pt-panel.open{display:block}
.pt-panel p{margin:0 0 8px;font:400 .95rem 'Assistant',system-ui,sans-serif;color:var(--pt-ink)}
.pt-seg{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;padding:4px;border:1px solid var(--pt-border);border-radius:999px;background:var(--pt-box);margin:0 0 16px}
.pt-seg:last-child{margin-bottom:0}
.pt-seg button{min-height:42px;border:0;border-radius:999px;background:none;font:400 .95rem 'Assistant',system-ui,sans-serif;color:var(--pt-muted);cursor:pointer;padding:0 10px}
.pt-seg button[aria-pressed="true"]{background:var(--pt-primary);color:var(--pt-primary-ink)}
#ysFontBtn,#ysFontMenu{display:none!important}
@media print{ .pt-gear,.pt-panel{display:none!important} html[data-pt] body{background:#fff!important;color:#000!important} header.pt-head{background:#fff!important;border-bottom:2px solid #1E3B35!important;padding:0 0 10px!important} header.pt-head .pt-tree{background:#1E3B35} header.pt-head h1{color:#1E3B35!important} }
`;
  var st = document.createElement('style'); st.id = 'pt-css'; st.textContent = css;
  (document.head || de).appendChild(st);

  function mount(){
    var h = document.querySelector('body > header'); if(!h || h.classList.contains('pt-head')) return;
    h.classList.add('pt-head');
    var box = h.querySelector('.in') || h, t = h.querySelector('h1');
    var tree = document.createElement('span'); tree.className = 'pt-tree'; tree.setAttribute('aria-hidden', 'true');
    var nm = document.createElement('span'); nm.className = 'pt-name'; nm.textContent = 'יובל שניר · רפלקסולוגיה ועבודה פנימית';
    if(t && t.parentNode){ t.parentNode.insertBefore(tree, t); t.parentNode.insertBefore(nm, t); } else { box.prepend(nm); box.prepend(tree); }
    var g = document.createElement('button'); g.type = 'button'; g.className = 'pt-gear'; g.setAttribute('aria-label', 'הגדרות תצוגה'); g.setAttribute('aria-expanded', 'false');
    g.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>';
    var pn = document.createElement('div'); pn.className = 'pt-panel'; pn.setAttribute('role', 'dialog'); pn.setAttribute('aria-label', 'הגדרות תצוגה');
    h.appendChild(g); h.appendChild(pn);
    var fGet = function(){ return window.ysFontGet ? ysFontGet() : '1'; };
    function seg(lbl, opts, cur, f){ return '<p>' + lbl + '</p><div class="pt-seg" role="group" aria-label="' + lbl + '">' + opts.map(function(o){ return '<button type="button" data-f="' + f + '" data-k="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '">' + o[1] + '</button>'; }).join('') + '</div>'; }
    function paint(){ pn.innerHTML = seg('גודל טקסט', window.YS_FONT_SIZES.map(function(x){ return [x[0], x[1]]; }), fGet(), 'font') + seg('תצוגה', [['day','יום'],['night','לילה']], getT(), 'theme'); }
    function close(){ pn.classList.remove('open'); g.setAttribute('aria-expanded', 'false'); }
    g.addEventListener('click', function(e){ e.stopPropagation(); paint(); var o = pn.classList.toggle('open'); g.setAttribute('aria-expanded', String(o)); });
    pn.addEventListener('click', function(e){ e.stopPropagation(); var b = e.target.closest('button[data-f]'); if(!b) return;
      if(b.dataset.f === 'font'){ if(window.ysFontSet) ysFontSet(b.dataset.k); } else setT(b.dataset.k);
      paint(); });
    document.addEventListener('click', close);
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape') close(); });
    setT(getT());
  }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
})();

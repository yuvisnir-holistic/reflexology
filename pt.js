/* מעטפת משותפת לדפים שנשלחים למטופלים (שאלון, תרגול, אבחון), בשפת העיצוב של הקליניקה.
   כותרת אחידה, וגלגל הגדרות עם שני דברים בלבד: גודל טקסט ותצוגת יום או לילה.
   הקובץ נטען בראש הדף, לפני fontsize.js. */
(function(){
  if (window.__pt) return; window.__pt = true;
  var de = document.documentElement, KEY = 'pt-theme';
  /* לשון פנייה (26.12.2026): זכר, נקבה או רבים. מהלינק מהקליניקה (g=m או g=f), או מהבחירה בהגדרות. נשמר ב־pt-gender, משותף לכל הדפים.
     בטקסט כותבים {זכר|נקבה|רבים}, למשל {כתוב|כתבי|כתבו}, ו־pt.js מחליף לפי הבחירה. בלי בחירה: רבים */
  var GEN = (function(){ var m = (location.hash + '&' + location.search).match(/[#&?]g=(m|f|w)\b/), v = m ? (m[1]==='w' ? 'f' : m[1]) : '';
    try{ if(v) localStorage.setItem('pt-gender', v); else v = localStorage.getItem('pt-gender') || ''; }catch(e){}
    return v==='m' || v==='f' ? v : 'p'; })();
  de.setAttribute('data-g', GEN); if(GEN==='f') de.classList.add('gw');
  var GRE = /\{([^{}|\n]*)\|([^{}|\n]*)\|([^{}|\n]*)\}/g, GHAS = /\{[^{}|\n]*\|[^{}|\n]*\|[^{}|\n]*\}/, GATTR = ['placeholder','aria-label','title'], gUsed = false;
  function gPick(t){ return t.replace(GRE, function(_, m, f, p){ return GEN==='m' ? m : GEN==='f' ? f : p; }); }
  function gNode(n){
    if(n.nodeType === 3){ var o = n.__ptG; if(o == null){ if(!GHAS.test(n.nodeValue)) return; o = n.__ptG = n.nodeValue; } gUsed = true; var v = gPick(o); if(n.nodeValue !== v) n.nodeValue = v; return; }
    if(n.nodeType !== 1 || /^(SCRIPT|STYLE|TEXTAREA|NOSCRIPT)$/.test(n.tagName)) return;
    for(var i = 0; i < GATTR.length; i++){ var at = GATTR[i], k = '__ptG_' + at, o2 = n[k]; if(o2 == null){ var cur = n.getAttribute(at); if(!cur || !GHAS.test(cur)) continue; o2 = n[k] = cur; } gUsed = true; var v2 = gPick(o2); if(n.getAttribute(at) !== v2) n.setAttribute(at, v2); }
    for(var c = n.firstChild; c; c = c.nextSibling) gNode(c); }
  function gAll(){ if(document.body) gNode(document.body); if(document.title && GHAS.test(document.title)) document.title = gPick(document.title); }
  window.ptGender = function(){ return GEN; };
  window.ptGenderSet = function(v){ GEN = v==='m' || v==='f' ? v : 'p'; try{ localStorage.setItem('pt-gender', GEN==='p' ? '' : GEN); }catch(e){} de.setAttribute('data-g', GEN); de.classList.toggle('gw', GEN==='f'); gAll();
    try{ window.dispatchEvent(new CustomEvent('pt-gender', {detail:GEN})); }catch(e){} };
  window.ptG = function(m, f, p){ return GEN==='m' ? m : GEN==='f' ? f : p; };
  /* הבחירה מופיעה בהגדרות רק בדף שכל הטקסט שלו כבר כתוב בשלוש הצורות (window.PT_GENDER_UI = true בראש הדף) */
  window.ptGenderUsed = function(){ return !!window.PT_GENDER_UI; };
  /* טקסט שנכתב בשתי הצורות בגוף ראשון ("אני מחזיק או מחזיקה") הופך לצורה אחת לפי הבחירה */
  var FN = {'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'};
  window.ptPair = function(t){ t = String(t == null ? '' : t); if(!/(^|[^\u05D0-\u05EA])(ש|ו)?(אני|לי|עצמי)([^\u05D0-\u05EA]|$)/.test(t)) return t;
    return t.replace(/(^|[^\u05D0-\u05EA{|])([\u05D0-\u05EA]{2,}) או ([\u05D0-\u05EA]{3,})(?=[^\u05D0-\u05EA|}]|$)/g, function(all, pre, a, b){
      var st = a.slice(0, -1) + (FN[a.slice(-1)] || a.slice(-1));
      var ok = b === a + 'ת' || b === a + 'ה' || (a.slice(-1) === 'ה' && b === a.slice(0, -1) + 'ית') || (FN[a.slice(-1)] && (b === st + 'ת' || b === st + 'ה'));
      return ok ? pre + '{' + a + '|' + b + '|' + a + ' או ' + b + '}' : all; }); };
  /* טקסט שיוצא מהדף (העתקה, שיתוף, וואטסאפ, קובץ, חלונות אישור) עובר באותה בחירה, כדי שלא יופיעו סוגריים */
  window.ptGText = function(t){ return typeof t === 'string' && GHAS.test(t) ? gPick(t) : t; };
  (function(){ var T = window.ptGText;
    try{ var cb = navigator.clipboard; if(cb && cb.writeText){ var w0 = cb.writeText.bind(cb); cb.writeText = function(t){ return w0(T(t)); }; } }catch(e){}
    try{ if(navigator.share){ var s0 = navigator.share.bind(navigator); navigator.share = function(d){ if(d){ d = Object.assign({}, d); ['text','title'].forEach(function(k){ d[k] = T(d[k]); }); } return s0(d); }; } }catch(e){}
    ['alert','confirm','prompt'].forEach(function(k){ var f = window[k]; if(f) window[k] = function(m, d){ return f.call(window, T(m), d); }; });
    var o0 = window.open; window.open = function(u){ var a = [].slice.call(arguments); try{ if(typeof u === 'string' && /%7B[^%]/i.test(u)){ var d = decodeURIComponent(u.replace(/\+/g, '%20')); if(GHAS.test(d)) a[0] = u.replace(/([?&](?:text|body)=)([^&#]*)/g, function(_, k, v){ var x; try{ x = decodeURIComponent(v); }catch(e){ return _; } return k + encodeURIComponent(T(x)); }); } }catch(e){} return o0.apply(window, a); };
    try{ var B0 = window.Blob; if(B0){ var NB = function(parts, o){ return new B0((parts || []).map(function(x){ return T(x); }), o); }; NB.prototype = B0.prototype; window.Blob = NB; } }catch(e){}
    var e0 = document.execCommand; if(e0) document.execCommand = function(c){ try{ if(/^copy$/i.test(c)){ var el = document.activeElement; if(el && /^(TEXTAREA|INPUT)$/.test(el.tagName) && GHAS.test(el.value)){ var a = el.selectionStart, b = el.selectionEnd, all = a === 0 && b === el.value.length; el.value = T(el.value); if(all) el.select(); } } }catch(e){} return e0.apply(document, arguments); };
  })();
  (function gWatch(){ if(!document.body){ document.addEventListener('DOMContentLoaded', gWatch); return; } gAll();
    new MutationObserver(function(ms){ for(var i = 0; i < ms.length; i++){ var m = ms[i];
      if(m.type === 'characterData'){ var t = m.target, tv = t.nodeValue; if(GHAS.test(tv)){ t.__ptG = tv; gNode(t); } else if(t.__ptG != null && tv !== gPick(t.__ptG)) t.__ptG = null; continue; }
      if(m.type === 'attributes'){ var el = m.target, at = m.attributeName, val = el.getAttribute(at) || '', k = '__ptG_' + at; if(GHAS.test(val)){ el[k] = val; gNode(el); } else if(el[k] != null && val !== gPick(el[k])) el[k] = null; continue; }
      for(var j = 0; j < m.addedNodes.length; j++) gNode(m.addedNodes[j]); } }).observe(document.body, {childList:true, subtree:true, characterData:true, attributes:true, attributeFilter:GATTR}); })();
  /* גודל טקסט בלי זום: fontsize.js רק שומר את הבחירה, והגודל עצמו נקבע כאן במשתנה --pt-fs */
  window.YS_FONT_SIZES = [['1','רגיל',1]];
  /* גודל הטקסט כמו בקליניקה, ונשמר בנפרד (pt-font), כדי שבחירה כאן לא תשנה את הגודל באתרים האחרים */
  var mobQ = window.matchMedia ? matchMedia('(max-width:760px)') : {matches:false};
  var FS = function(){ return [['0','קטן'],['1','רגיל'],['2','גדול']]; };
  function getF(){ var v; try{ v = localStorage.getItem('pt-font'); }catch(e){} v = /^[0-3]$/.test(v||'') ? v : '1'; if(mobQ.matches && window.PT_FS_SAME===false && v==='0') v = '1'; if((!mobQ.matches || window.PT_FS_SAME!==false) && v==='3') v = '2'; return v; }
  function setF(v){ try{ localStorage.setItem('pt-font', v); }catch(e){} de.setAttribute('data-pt-fs', v); }
  de.setAttribute('data-pt-fs', getF());
  function getT(){ var t; try{ t = localStorage.getItem(KEY); }catch(e){} return t === 'night' ? 'night' : 'day'; }
  function setT(t){ de.setAttribute('data-pt', t); try{ localStorage.setItem(KEY, t); localStorage.setItem('ys-boker-theme', t); }catch(e){}
    /* דפים עם boker.js (יסודות): אותה תצוגה, בלי הכפתור הנפרד שלהם */
    de.setAttribute('data-theme', t);
    var m = document.querySelector('meta[name="theme-color"]'); if(!m){ m = document.createElement('meta'); m.name = 'theme-color'; document.head.appendChild(m); }
    m.content = t === 'night' ? '#1E4039' : '#FBF8F1'; }
  de.setAttribute('data-pt', getT());

  var css = `
html[data-pt="day"]{--pt-page:#FFFFFF;--pt-head:#E9F2F2;--pt-card:#FFFFFF;--pt-box:#F4F7F8;--pt-field:#FFFFFF;--pt-border:#D5DCE0;--pt-ink:#1F2A2E;--pt-muted:#4F5F66;--pt-primary:#0F5A62;--pt-primary-ink:#FFFFFF;--pt-active:#E1F0F1;--pt-active-ink:#0B4A51;--pt-q:#0F5A62;--pt-shadow:0 1px 2px rgba(15,90,98,.05),0 10px 24px -20px rgba(15,90,98,.45)}
/* פלטה חמה (הירוק והחול של דף התרגול המקורי), לדפים שמסומנים pt-warm */
html.pt-warm[data-pt="day"]{--pt-page:#FAF8F3;--pt-head:#EFE8D9;--pt-card:#FFFFFF;--pt-box:#F4F1EA;--pt-field:#FFFFFF;--pt-border:#E6E1D5;--pt-ink:#1F2E29;--pt-muted:#5A6762;--pt-primary:#1E4744;--pt-primary-ink:#FFFFFF;--pt-active:#E8F0E5;--pt-active-ink:#1E4744;--pt-q:#1E4744;--pt-shadow:0 5px 22px rgba(22,51,45,.06)}
html[data-pt="night"]{--pt-q:#CFE3CF;--pt-page:#16332D;--pt-head:#1E4039;--pt-card:#1E4039;--pt-box:#244A42;--pt-field:#295047;--pt-border:#3F695E;--pt-ink:#F3EFE4;--pt-muted:#C6D4CD;--pt-primary:#BFD8C2;--pt-primary-ink:#12302A;--pt-active:#2B5349;--pt-active-ink:#F3EFE4;--pt-shadow:none;color-scheme:dark}
html[data-pt] body{background:var(--pt-page)!important;color:var(--pt-ink)!important}
/* כותרת אחידה */
html[data-pt] body > header.pt-head{position:relative!important;top:auto!important;background:var(--pt-head)!important;background-image:none!important;color:var(--pt-ink)!important;border-bottom:1px solid var(--pt-border)!important;text-align:center!important;padding:calc(22px + env(safe-area-inset-top,0px)) 56px 22px!important;box-shadow:none!important}
header.pt-head .ys-logo,header.pt-head .ys-tree{display:none!important}
header.pt-head .pt-tree{display:block;width:44px;height:44px;margin:0 auto 8px;background:var(--pt-primary);-webkit-mask:url(tree-mono-dark.png) center/contain no-repeat;mask:url(tree-mono-dark.png) center/contain no-repeat}
header.pt-head .pt-name{display:block;margin:0 0 2px;font:400 14px 'Assistant',system-ui,sans-serif;white-space:nowrap;color:var(--pt-muted);letter-spacing:.01em}
html[data-pt] body > header.pt-head h1{font-family:'Frank Ruhl Libre',Georgia,serif!important;font-weight:500!important;font-size:1.6rem!important;line-height:1.2!important;color:var(--pt-primary)!important;margin:0!important;text-wrap:balance}
header.pt-head .kick{display:none!important}
html[data-pt] body > header.pt-head .when,html[data-pt] body > header.pt-head .sub{display:block;margin:6px 0 0!important;color:var(--pt-muted)!important;font-size:1rem!important;opacity:1!important}
header.pt-head .in{max-width:720px;margin:0 auto}
@media (min-width:761px){ html[data-pt] body > header.pt-head{padding-top:calc(30px + env(safe-area-inset-top,0px))!important;padding-bottom:28px!important} header.pt-head .pt-tree{width:52px;height:52px} html[data-pt] body > header.pt-head h1{font-size:2.5rem!important} }
/* גלגל ההגדרות */
.pt-gear{position:absolute!important;right:auto!important;bottom:auto!important;margin:0!important;top:calc(12px + env(safe-area-inset-top,0px));left:12px;z-index:5;width:44px;height:44px;border-radius:50%;border:0;background:transparent;color:var(--pt-muted);display:grid;place-items:center;cursor:pointer;padding:0}
.pt-gear:hover{background:color-mix(in oklab,var(--pt-ink) 7%,transparent)}
.pt-gear:focus-visible{outline:2px solid var(--pt-primary);outline-offset:2px}
.pt-gear svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pt-panel{position:absolute;font-size:15px;line-height:1.4;top:calc(60px + env(safe-area-inset-top,0px));left:12px;z-index:40;width:min(288px,calc(100vw - 24px));background:var(--pt-card);color:var(--pt-ink);border:1px solid var(--pt-border);border-radius:18px;box-shadow:0 18px 40px -14px rgba(0,0,0,.35);padding:16px;text-align:right;display:none}
.pt-panel.open{display:block}
.pt-panel p{margin:0 0 8px;font:400 15px 'Assistant',system-ui,sans-serif;color:var(--pt-ink)}
.pt-seg{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;padding:4px;border:1px solid var(--pt-border);border-radius:999px;background:var(--pt-box);margin:0 0 16px}
.pt-seg:last-child{margin-bottom:0}.pt-panel .pt-seg.pt-sws{display:flex!important;gap:10px;padding:2px 0!important;border:0!important;background:none!important;justify-content:flex-start}.pt-panel .pt-seg.pt-sws button{flex:none;width:40px;height:40px;min-height:0!important;padding:0!important;border-radius:50%!important;background:none!important;display:grid;place-items:center;box-shadow:none}.pt-sws button i{display:block;width:30px;height:30px;border-radius:50%;background:var(--sw);box-shadow:inset 0 0 0 1px rgba(0,0,0,.14)}.pt-panel .pt-seg.pt-sws button[aria-pressed="true"]{box-shadow:0 0 0 2px var(--swr)!important}.pt-panel .pt-seg.pt-sws button:focus-visible{outline:2px solid var(--swr);outline-offset:2px}.pt-sw-lbl .pt-sw-nm{margin-inline-start:10px;color:var(--pt-muted);font-size:.92em}
.pt-seg button{min-height:42px;border:0;border-radius:999px;background:none;font:400 15px 'Assistant',system-ui,sans-serif;color:var(--pt-muted);cursor:pointer;padding:0 10px}
.pt-seg button[aria-pressed="true"]{background:var(--pt-primary);color:var(--pt-primary-ink)}
#ysFontBtn,#ysFontMenu,html[data-pt] #bkTheme{display:none!important}
@media print{ .pt-gear,.pt-panel{display:none!important} html[data-pt] body{background:#fff!important;color:#000!important} header.pt-head{background:#fff!important;border-bottom:2px solid #1E3B35!important;padding:0 0 10px!important} header.pt-head .pt-tree{background:#1E3B35} header.pt-head h1{color:#1E3B35!important} }
/* גלגל צף שמופיע בגלילה, וכפתור חזרה מינימלי */
.pt-fab{position:fixed!important;top:calc(6px + env(safe-area-inset-top,0px));left:10px;z-index:60;width:42px;height:42px;border-radius:50%;border:1px solid var(--pt-border);background:color-mix(in oklab,var(--pt-card) 92%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:var(--pt-ink);display:grid;place-items:center;cursor:pointer;padding:0;box-shadow:0 6px 18px -10px rgba(0,0,0,.35);opacity:0;transform:translateY(-6px);pointer-events:none;transition:opacity .18s,transform .18s}
.pt-fab.on{opacity:1;transform:none;pointer-events:auto}
.pt-fab svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pt-panel.fixed{position:fixed;top:calc(58px + env(safe-area-inset-top,0px));left:10px}
html[data-pt] body .ys-back.show{display:grid!important}
html[data-pt] body .ys-back{position:fixed!important;left:12px!important;right:auto!important;bottom:calc(var(--pt-navh,0px) + 14px + env(safe-area-inset-bottom,0px))!important;z-index:55!important;width:42px!important;height:42px!important;min-height:0!important;padding:0!important;border-radius:50%!important;place-items:center;background:color-mix(in oklab,var(--pt-card) 92%,transparent)!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:var(--pt-ink)!important;border:1px solid var(--pt-border)!important;box-shadow:0 6px 18px -10px rgba(0,0,0,.35)!important;font-size:0!important;gap:0!important}
html[data-pt] body .ys-back svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
@media print{ .pt-fab{display:none!important} }
/* פס עליון דק שמופיע בגלילה למעלה: הכותרת, ומימינה העץ בקטן */
.pt-bar{position:fixed!important;top:0;inset-inline:0;z-index:50;height:calc(54px + env(safe-area-inset-top,0px));padding:env(safe-area-inset-top,0px) 60px 0;display:flex;align-items:center;justify-content:center;gap:8px;background:color-mix(in oklab,var(--pt-head) 94%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid var(--pt-border);transform:translateY(-100%);transition:transform .22s ease;pointer-events:none}
.pt-bar.on{transform:none;pointer-events:auto}
.pt-bar .pt-tree{width:26px;height:26px;margin:0;flex:none;background:var(--pt-primary);-webkit-mask:url(tree-mono-dark.png) center/contain no-repeat;mask:url(tree-mono-dark.png) center/contain no-repeat}
.pt-bar b{font:500 1.15rem 'Frank Ruhl Libre',Georgia,serif;color:var(--pt-primary);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
html[data-pt] body .bar{display:none!important}
@media (prefers-reduced-motion:reduce){ .pt-bar{transition:none} }
@media print{ .pt-bar{display:none!important} }
/* גודל הטקסט: קטן הוא מה שהיה רגיל, רגיל הוא מה שהיה גדול */
/* אותם יחסים כמו בקליניקה: קטן 0.88, רגיל 1, גדול 1.18, גדול מאוד 1.35 */
html[data-pt]{--pt-fs:1}
html[data-pt][data-pt-fs="0"]{--pt-fs:.8824}
html[data-pt][data-pt-fs="2"]{--pt-fs:1.1765}
html[data-pt][data-pt-fs="3"]{--pt-fs:1.3529}
html[data-pt]{zoom:1!important;width:auto!important}
html[data-pt]:not(.pt-own-fs){font-size:calc(16px * var(--pt-fs))!important}
html[data-pt]:not(.pt-own-fs) body{font-size:calc(17px * var(--pt-fs))!important}
.pt-panel{z-index:1000!important}
/* בלי הבזק של העיצוב הישן: הדף מוצג רק אחרי שהמעטפת מוכנה */
html:not(.pt-ready) body{visibility:hidden}
/* קו תחתון דק ועדין לכל הקישורים (כלל לכל האתרים) */
html body *:not(#a):not(#b):not(#c){text-decoration-thickness:1px!important;text-underline-offset:.22em!important;text-decoration-color:var(--pt-border)!important}
@supports (color: color-mix(in oklab, red 50%, blue)){html body *:not(#a):not(#b):not(#c){text-decoration-color:color-mix(in oklab,currentColor 40%,transparent)!important}}
`;
  /* קו תחתון מעוצב לקישורים (ulfade.js), כלל לכל האתרים */
  (function(){ if(window.__ulf || document.getElementById('ulfJs')) return; var s = document.createElement('script'); s.id = 'ulfJs'; s.src = 'ulfade.js?t=' + Math.floor(Date.now()/600000); (document.head || document.documentElement).appendChild(s); })();
  var st = document.createElement('style'); st.id = 'pt-css'; st.textContent = css;
  (document.head || de).appendChild(st);

  function mount(){
    var h = document.querySelector('body > header'); if(!h || h.classList.contains('pt-head')) return;
    h.classList.add('pt-head');
    var box = h.querySelector('.in') || h, t = h.querySelector('h1');
    var tree = document.createElement('span'); tree.className = 'pt-tree'; tree.setAttribute('role', 'link'); tree.tabIndex = 0; tree.setAttribute('aria-label', 'לדף הבית'); tree.title = 'לדף הבית';
        if(t && t.parentNode){ t.parentNode.insertBefore(tree, t); } else { box.prepend(tree); }
    var g = document.createElement('button'); g.type = 'button'; g.className = 'pt-gear'; g.setAttribute('aria-label', 'הגדרות תצוגה'); g.setAttribute('aria-expanded', 'false');
    g.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>';
    var pn = document.createElement('div'); pn.className = 'pt-panel'; pn.setAttribute('role', 'dialog'); pn.setAttribute('aria-label', 'הגדרות תצוגה');
    h.appendChild(g); h.appendChild(pn);
    var fab = document.createElement('button'); fab.type = 'button'; fab.className = 'pt-fab'; fab.setAttribute('aria-label', 'הגדרות תצוגה'); fab.tabIndex = -1; fab.innerHTML = g.innerHTML;
    document.body.appendChild(fab);
    /* רקע הכותרת בעיגולי צבע במקום מילים, כמו בכתר, והשם של הצבע שנבחר ליד הכותרת (28.12.2026) */
    var SWC = {'חול':['#E9DCC2','#6B5634'],'אפרסק':['#EFCDBD','#8C5A45'],'מרווה':['#CFDDCB','#3D5E4A'],'תכלת':['#C8DAE6','#2F6690'],'לילך':['#D9D0E7','#5B4C82']};
    function sws(){ [].forEach.call(pn.querySelectorAll('.pt-seg[aria-label="רקע הכותרת"]'), function(g){ if(g.classList.contains('pt-sws')) return; g.classList.add('pt-sws');
      var lb = g.previousElementSibling, nm = document.createElement('span'); nm.className = 'pt-sw-nm';
      if(lb && lb.tagName === 'P'){ lb.classList.add('pt-sw-lbl'); lb.textContent = 'רקע הכותרת'; lb.appendChild(nm); }
      [].forEach.call(g.querySelectorAll('button'), function(b){ var t = b.textContent.trim(), c = SWC[t]; if(!c) return; b.setAttribute('aria-label', t); b.title = t; b.style.setProperty('--sw', c[0]); b.style.setProperty('--swr', c[1]); b.innerHTML = '<i aria-hidden="true"></i>'; });
      var upd = function(){ var on = g.querySelector('button[aria-pressed="true"]'); nm.textContent = on ? (on.getAttribute('aria-label') || '') : ''; };
      g.addEventListener('click', function(){ setTimeout(upd, 0); }, true); upd(); }); }
    new MutationObserver(sws).observe(pn, {childList: true});

    var fGet = getF;
    function seg(lbl, opts, cur, f){ return '<p>' + lbl + '</p><div class="pt-seg" role="group" aria-label="' + lbl + '">' + opts.map(function(o){ return '<button type="button" data-f="' + f + '" data-k="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '">' + o[1] + '</button>'; }).join('') + '</div>'; }
    function paint(){ pn.innerHTML = seg('גודל טקסט', FS(), fGet(), 'font') + seg('תצוגה', [['day','יום'],['night','לילה']], getT(), 'theme') + (window.ptGenderUsed && ptGenderUsed() ? seg('פנייה', [['m','אתה'],['f','את'],['p','אתם']], ptGender(), 'gender') : ''); }
    function close(){ pn.classList.remove('open'); g.setAttribute('aria-expanded', 'false'); }
    function openFrom(fixed){ paint(); pn.classList.toggle('fixed', fixed); if(pn.parentNode !== document.body) document.body.appendChild(pn);
      if(fixed){ pn.style.top = ''; pn.style.left = ''; } else { var r = g.getBoundingClientRect(); pn.style.top = (r.bottom + window.scrollY + 8) + 'px'; pn.style.left = Math.max(10, r.left) + 'px'; } var o = !pn.classList.contains('open'); pn.classList.toggle('open', o); g.setAttribute('aria-expanded', String(o)); }
    g.addEventListener('click', function(e){ e.stopPropagation(); openFrom(false); });
    fab.addEventListener('click', function(e){ e.stopPropagation(); openFrom(true); });
    pn.addEventListener('click', function(e){ e.stopPropagation(); var b = e.target.closest('button[data-f]'); if(!b) return;
      if(b.dataset.f === 'font'){ setF(b.dataset.k); } else if(b.dataset.f === 'gender'){ ptGenderSet(b.dataset.k); } else setT(b.dataset.k);
      paint(); });
    document.addEventListener('click', close);
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape') close(); });
    setT(getT());
    /* פס עליון בגלילה למעלה */
    var bar = document.createElement('div'); bar.className = 'pt-bar'; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<span class="pt-tree"></span><b></b>'; document.body.appendChild(bar);
    /* העץ (בכותרת, בפס העליון ובשורת הלשוניות) מחזיר לדף הבית: ללשונית הראשונה, לראש הדף (25.12.2026) */
    function goHome(){
      var tl = [].filter.call(document.querySelectorAll('[role="tablist"]'), function(x){ return !x.closest('.pt-save,.pt-panel'); })[0];
      var first = tl && (tl.querySelector('[role="tab"]') || tl.querySelector('button,a'));
      if(first && first.getAttribute('aria-selected') !== 'true' && !first.classList.contains('active')) first.click();
      try{ window.scrollTo({top:0, behavior:'smooth'}); }catch(e){ window.scrollTo(0,0); }
    }
    var HOME_SEL = '.pt-tree, .pt-bar, .tv-tbt, .ys-tbt';
    document.addEventListener('click', function(e){ var el = e.target.closest && e.target.closest(HOME_SEL); if(!el || el.closest('.pt-panel,.pt-save')) return; e.preventDefault(); e.stopPropagation(); goHome(); }, true);
    document.addEventListener('keydown', function(e){ if((e.key === 'Enter' || e.key === ' ') && e.target.classList && e.target.classList.contains('pt-tree')){ e.preventDefault(); goHome(); } });
    var hcss = document.createElement('style'); hcss.textContent = 'header.pt-head .pt-tree,.pt-bar .pt-tree,.pt-bar b{cursor:pointer}header.pt-head .pt-tree:focus-visible{outline:2px solid var(--pt-primary);outline-offset:4px;border-radius:8px}@media (hover:hover){header.pt-head .pt-tree:hover,.pt-bar .pt-tree:hover{opacity:.8}}'; document.head.appendChild(hcss);
    /* כותרות של קופסאות מקופלות: חצי מודגש (600), 17.5 פיקסלים, כמו ביסודות ובמידות (25.12.2026) */
    var scss = document.createElement('style'); scss.textContent = 'html:not(.pt-doc) body main details > summary .t:not(#x):not(#y):not(#z),html:not(.pt-doc) body main details.tool > summary:not(#x):not(#y):not(#z),html:not(.pt-doc) body main details > summary .title:not(#x):not(#y):not(#z){font-weight:600!important;font-size:calc(17.5px * var(--pt-fs,1))!important}html body main details > summary .t .kicker:not(#x):not(#y):not(#z),html:not(.pt-doc) body main details.tool > summary .wk:not(#x):not(#y):not(#z){font-weight:500!important}'; document.head.appendChild(scss);
    var bt = bar.querySelector('b'), syncT = function(){ bt.textContent = t ? t.textContent : document.title; };
    syncT(); if(t && window.MutationObserver) new MutationObserver(syncT).observe(t, {childList:true, characterData:true, subtree:true});
    /* הפס העליון והגלגל הצף מופיעים כשהכותרת יוצאת מהמסך, ונשארים כל עוד גוללים בדף.
       הבדיקה לפי מיקום הכותרת, בכל גלילה ובבדיקה קבועה, כדי שתעבוד גם באייפון */
    var shown = null;
    /* במחשב, הגלגל הצף ממורכז לגובה הפס שנצמד לראש המסך (שורת הלשוניות או הפס העליון) (25.12.2026) */
    function centerFab(){
      if(innerWidth < 980 || !shown){ fab.style.removeProperty('top'); return; }
      var band = null, els = document.elementsFromPoint ? document.elementsFromPoint(innerWidth / 2, 3) : [];
      for(var i = 0; i < els.length && !band; i++){ for(var e = els[i]; e && e !== document.body && e !== de; e = e.parentElement){
        if(e === fab || e.closest('.pt-panel')) break; var ps = getComputedStyle(e).position;
        if(ps === 'sticky' || ps === 'fixed'){ var rr = e.getBoundingClientRect(); if(rr.top <= 2 && rr.height >= 40 && rr.height < 200){ band = rr; } break; } } }
      if(!band){ fab.style.removeProperty('top'); return; }
      fab.style.setProperty('top', Math.round(band.top + (band.height - fab.offsetHeight) / 2) + 'px', 'important');
    }
    function upd(){ var out = h.getBoundingClientRect().bottom < 2; if(out === shown){ centerFab(); return; } shown = out; centerFab();
      bar.classList.toggle('on', out); fab.classList.toggle('on', out); fab.tabIndex = out ? 0 : -1; de.classList.toggle('pt-bar-on', out);
      if(!out && pn.classList.contains('fixed')) close(); }
    var q = 0, onScroll = function(){ if(q) return; q = 1; requestAnimationFrame(function(){ q = 0; upd(); }); };
    addEventListener('scroll', onScroll, {passive:true}); document.addEventListener('scroll', onScroll, {passive:true, capture:true});
    addEventListener('touchmove', onScroll, {passive:true}); addEventListener('resize', onScroll);
    setInterval(upd, 500); upd();
    var bk = document.getElementById('ysBack'); if(bk){ bk.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'; bk.setAttribute('aria-label', 'חזרה'); }
    var nav = document.getElementById('ysNav'); if(nav){ var fit = function(){ de.style.setProperty('--pt-navh', nav.offsetHeight + 'px'); }; fit(); if(window.ResizeObserver) new ResizeObserver(fit).observe(nav); }
  }
  function ready(){ requestAnimationFrame(function(){ requestAnimationFrame(function(){ setTimeout(function(){ de.classList.add('pt-ready'); }, 40); }); }); }
  /* רשת איטית: הדף נחשף רק אחרי שהמעטפת נבנתה (קובץ התרגילים הגדול יכול לעכב את הטעינה), עם רשת ביטחון של 8 שניות */
  setTimeout(function(){ de.classList.add('pt-ready'); }, 8000);
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function(){ try{ mount(); }finally{ ready(); } }); else { try{ mount(); }finally{ ready(); } }
})();

/* ===== שמירה למסך הבית ושמירה כ־PDF (24.12.2026) =====
   כרטיס שקט לפני הפוטר. בתוכניות (דפים עם footer.ys-sign) נוסף לבד, עם "לא עכשיו" שנזכר בטלפון,
   ונשאר זמין בגלגל ההגדרות. באבחון ובתרגול הדף קורא ל־ptSave.html({pdf:true,...}) בעצמו. במצב אפליקציה (מסך הבית) אין הצעה להוספה. */
(function(){
  if (window.ptSave) return;
  var de = document.documentElement;
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var inApp = /FBAN|FBAV|Instagram|WhatsApp|Line\//i.test(navigator.userAgent);
  var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  var deferred = null;
  addEventListener('beforeinstallprompt', function(e){ e.preventDefault(); deferred = e; });
  var HIDE = 'pt-home-hide:' + location.pathname.replace(/.*\//,'');
  function hidden(){ try{ return localStorage.getItem(HIDE) === '1'; }catch(e){ return false; } }
  var css = document.createElement('style'); css.id = 'pt-save-css';
  css.textContent = `
.pt-save{background:var(--pt-card,#fff);border:1px solid var(--pt-border,#E6E1D5);border-radius:18px;padding:18px 20px;margin:18px 0 10px;text-align:right;font-family:'Assistant',system-ui,sans-serif;color:var(--pt-ink,#1F2E29)}
.pt-save>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:28px}
.pt-save>summary::-webkit-details-marker{display:none}
.pt-save .pt-sv-chev{flex:0 0 auto;color:var(--pt-muted,#5A6762);transition:transform .2s}
.pt-save[open] .pt-sv-chev{transform:rotate(180deg)}
.pt-save .pt-sv-in{padding-top:8px}
.pt-save .pt-sv-b{margin:10px 0 2px!important;font-weight:600;color:var(--pt-ink,#1F2E29)!important}
.pt-save .pt-sv-n{margin:0 0 4px!important;font-size:.92rem}
.pt-save ol + .pt-sv-n{margin-top:10px!important}
.pt-save h3{margin:0;font:600 1.12rem 'Assistant',system-ui,sans-serif;color:var(--pt-ink,#1F2E29)}
.pt-save p{margin:0 0 12px;font-size:.98rem;line-height:1.55;color:var(--pt-muted,#5A6762)}
.pt-save .pt-sv-btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pt-save{--sv:var(--ys-acc,var(--pt-primary,#1E4744))}
.pt-save button{font:600 .98rem 'Assistant',system-ui,sans-serif;min-height:44px;padding:0 20px;border-radius:999px;cursor:pointer;border:1.5px solid var(--sv);background:var(--sv);color:#fff}
.pt-save button.gh{background:transparent;color:var(--sv)}
.pt-save button.tx{border:0;background:none;color:var(--pt-muted,#5A6762);padding:0 10px;font-weight:500}
.pt-save .pt-sv-how{display:none;margin-top:12px;padding:12px 14px;border-radius:14px;background:var(--pt-box,#F4F1EA);font-size:.95rem;line-height:1.6}
.pt-save .pt-sv-how.show{display:block}
.pt-save .pt-sv-how ol{margin:6px 0 0;padding-inline-start:20px}
.pt-save .pt-sv-tabs{display:inline-flex;gap:4px;padding:4px;border-radius:999px;background:var(--pt-card,#fff);border:1px solid var(--pt-border,#E6E1D5);margin:0 0 8px}
.pt-save .pt-sv-tabs button{min-height:36px;padding:0 16px;border:0;border-radius:999px;background:transparent;color:var(--pt-ink,#1F2E29);font-weight:600}
.pt-save .pt-sv-tabs button[aria-selected="true"]{background:var(--sv);color:#fff}
.pt-save .pt-sv-os ol{margin:4px 0 0;padding-inline-start:20px}
.pt-save .pt-sv-os li{margin:0 0 4px}
/* פוטר קטן בשורה אחת בכל הדפים למטופלים (24.12.2026) */
html[data-pt] footer.ys-sign:not(#x):not(#y),html[data-pt] footer.pt-foot1:not(#x):not(#y){display:flex!important;flex-wrap:wrap;justify-content:center;align-items:center;gap:2px 6px;padding:12px 16px calc(12px + env(safe-area-inset-bottom,0px))!important;margin:8px auto 0!important;max-width:852px!important;box-sizing:border-box;font:400 .8rem/1.4 'Assistant',system-ui,sans-serif!important;color:var(--pt-muted,#5A6762)!important;text-align:center;background:linear-gradient(to left,transparent,var(--pt-line,#D9D2C3) 22%,var(--pt-line,#D9D2C3) 78%,transparent) top center/100% 1px no-repeat!important;border-top:0!important}
html[data-pt] footer.ys-sign:not(#x) .ys-sign-name{font:600 .8rem 'Assistant',system-ui,sans-serif!important;color:var(--pt-ink,#1F2E29)!important}
html[data-pt] footer.pt-foot1:not(#x) .ys-sign-social,html[data-pt] footer.ys-sign:not(#x) .ys-sign-social{display:inline-flex!important;gap:4px;margin:0 0 0 0!important;margin-inline-start:6px!important}
html[data-pt] footer.pt-foot1:not(#x) .ys-sign-ic,html[data-pt] footer.ys-sign:not(#x) .ys-sign-ic{width:28px!important;height:28px!important;min-height:0!important}
html[data-pt] footer.pt-foot1:not(#x) .ys-sign-ic svg,html[data-pt] footer.ys-sign:not(#x) .ys-sign-ic svg{width:15px;height:15px}
@media (max-width:520px){html[data-pt] footer.pt-foot1:not(#x):not(#y):not(#z),html[data-pt] footer.ys-sign:not(#x):not(#y):not(#z){flex-wrap:nowrap!important;font-size:.72rem!important;gap:0 4px;padding-inline:10px!important;white-space:nowrap}html[data-pt] footer.ys-sign:not(#x):not(#y) .ys-sign-name{font-size:.72rem!important}html[data-pt] footer.pt-foot1:not(#x):not(#y) .ys-sign-ic,html[data-pt] footer.ys-sign:not(#x):not(#y) .ys-sign-ic{width:24px!important;height:24px!important}html[data-pt] footer.ys-sign:not(#x):not(#y) .ys-sign-ic svg{width:13px;height:13px}html[data-pt] footer.ys-sign:not(#x):not(#y) .ys-sign-social{margin-inline-start:2px!important;gap:2px}}
html[data-pt] footer.ys-sign:not(#x) a,html[data-pt] footer.pt-foot1:not(#x) a{color:inherit!important}
html[data-pt] footer.pt-foot1:not(#x) .ys-sign-name{font-weight:600;color:var(--pt-ink,#1F2E29)}
html[data-pt] footer.pt-foot1:not(#x) .ys-sign-ic{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;border:1px solid var(--pt-border,#E6E1D5);text-decoration:none!important}
html[data-pt] footer.pt-foot1:not(#x):not(#y) .ys-sign-site,html[data-pt] footer.ys-sign:not(#x):not(#y) .ys-sign-site{text-decoration:none!important;border-bottom:0!important;padding-bottom:2px!important;background:linear-gradient(to left,transparent,color-mix(in srgb,currentColor 55%,transparent) 25%,color-mix(in srgb,currentColor 55%,transparent) 75%,transparent) bottom center/100% 1px no-repeat!important}
.pt-home-link{display:block;width:100%;margin-top:10px;min-height:42px;border-radius:999px;border:1.5px solid var(--pt-border,#E6E1D5);background:transparent;color:var(--pt-ink,#1F2E29);font:600 15px 'Assistant',system-ui,sans-serif;cursor:pointer}
.pt-save.pt-save-auto{box-sizing:border-box;width:calc(100% - 32px);max-width:820px;margin:18px auto 12px}
main:has(+ .pt-save-auto),main:has(+ script + .pt-save-auto){padding-bottom:0!important}
html body details.pt-save:not(#x):not(#y){border:1px solid var(--pt-border,#E6E1D5)!important;border-radius:18px!important;background:var(--pt-card,#fff)!important;padding:18px 20px!important;box-shadow:none!important;animation:none!important}
html body details.pt-save:not(#x):not(#y)>summary{padding:0!important;border:0!important;margin:0!important;background:none!important;gap:10px}
html:not([data-pt="night"]) body details.pt-save:not(#x):not(#y):not(#z){background:var(--pt-head,#E4ECE1)!important;border-color:color-mix(in srgb,var(--ys-acc,#3D5E4A) 20%,transparent)!important}
html:not([data-pt="night"]) body details.pt-save:not(#x):not(#y):not(#z)>summary h3{color:var(--ys-acc,#3D5E4A)!important}
html:not([data-pt="night"]) body details.pt-save:not(#x):not(#y):not(#z) .pt-sv-how{background:rgba(255,255,255,.65)!important}
html body details.pt-save:not(#x):not(#y)>summary h3{margin:0!important;font-family:'Assistant',system-ui,sans-serif!important;font-weight:700!important}
html[data-pt] body header .sub:not(#x){font-family:'Assistant',system-ui,sans-serif!important}
@media print{.pt-save,.pt-home-link{display:none!important}}
.pt-save.pt-save-auto[hidden]{display:none!important}
/* הדפסה ושמירה כ־PDF באבחון ובתרגול (24.12.2026): בלי קופסאות, טקסט גדול וקריא, רק הכותרת עם שם המטופל */
@media print{
  @page{size:A4;margin:16mm 16mm 18mm}
  html.pt-doc,html.pt-doc body{background:#fff!important}
  html.pt-doc body:not(#a):not(#b):not(#c){font-size:13.5pt!important;line-height:1.75!important;color:#141414!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header{background:none!important;border:0!important;padding:0 0 6pt!important;margin:0 0 14pt!important;text-align:right!important;box-shadow:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header::before,html.pt-doc body:not(#a):not(#b):not(#c) header::after,html.pt-doc body:not(#a):not(#b):not(#c) header canvas,html.pt-doc body:not(#a):not(#b):not(#c) header svg:not(.keep){display:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header .ys-logo,html.pt-doc body:not(#a):not(#b):not(#c) header .ys-tree,html.pt-doc body:not(#a):not(#b):not(#c) header .pt-tree,html.pt-doc body:not(#a):not(#b):not(#c) header .kick,html.pt-doc body:not(#a):not(#b):not(#c) header img{display:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header h1{font:600 23pt/1.25 'Frank Ruhl Libre',serif!important;color:#1E3B35!important;margin:0 0 3pt!important;text-align:right!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header .when,html.pt-doc body:not(#a):not(#b):not(#c) header #when{font-size:11pt!important;color:#555!important;text-align:right!important;margin:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) header{border-bottom:1.2pt solid #1E3B35!important;padding-bottom:10pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) main{padding:0!important;max-width:none!important;margin:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .grid{display:block!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .grid>*{position:static!important;top:auto!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .card,html.pt-doc body:not(#a):not(#b):not(#c) details.card{border:0!important;box-shadow:none!important;background:none!important;border-radius:0!important;padding:0!important;margin:0 0 14pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .card.note{border-inline-start:2.5pt solid #9DB5A3!important;padding:2pt 12pt 2pt 0!important;margin-bottom:18pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) details.card.ex{border-top:.6pt solid #CFCFCF!important;padding-top:11pt!important;break-inside:avoid}
  html.pt-doc body:not(#a):not(#b):not(#c) details.card.ex summary{display:flex!important;align-items:baseline!important;gap:8pt!important;padding:0!important;margin:0 0 4pt!important;background:none!important;border:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) details.card.ex .num{background:none!important;border:0!important;width:auto!important;height:auto!important;min-width:0!important;color:#1E3B35!important;font:600 14pt 'Assistant',sans-serif!important}
  html.pt-doc body:not(#a):not(#b):not(#c) details.card.ex h2{font:600 15pt/1.35 'Assistant',sans-serif!important;color:#141414!important;margin:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .grid h2:not(.x),html.pt-doc body:not(#a):not(#b):not(#c) main>h2,html.pt-doc body:not(#a):not(#b):not(#c) .sec-h,html.pt-doc body:not(#a):not(#b):not(#c) h2.sec-h{font:600 15pt 'Frank Ruhl Libre',serif!important;color:#1E3B35!important;margin:4pt 0 10pt!important;border:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .card h3,html.pt-doc body:not(#a):not(#b):not(#c) .card h4{font-size:14pt!important;color:#1E3B35!important;margin:10pt 0 3pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .card p{font-size:13.5pt!important;color:#141414!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .why{color:#444!important;font-size:12.5pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .why{background:none!important;border:0!important;padding:0!important;margin:0 0 6pt!important;border-radius:0!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .card.qs .q{padding:0!important;border:0!important;background:none!important;margin:0 0 4pt!important}
  html.pt-doc body:not(#a):not(#b):not(#c) .src,html.pt-doc body:not(#a):not(#b):not(#c) .chev,html.pt-doc body:not(#a):not(#b):not(#c) .days,html.pt-doc body:not(#a):not(#b):not(#c) .dl,html.pt-doc body:not(#a):not(#b):not(#c) .eye,html.pt-doc body:not(#a):not(#b):not(#c) .tg-progs,html.pt-doc body:not(#a):not(#b):not(#c) .tg-prev,html.pt-doc body:not(#a):not(#b):not(#c) .ex-site,html.pt-doc body:not(#a):not(#b):not(#c) .prev,html.pt-doc body:not(#a):not(#b):not(#c) .pt-save,html.pt-doc body:not(#a):not(#b):not(#c) .pt-bar,html.pt-doc body:not(#a):not(#b):not(#c) .pt-fab,html.pt-doc body:not(#a):not(#b):not(#c) .save{display:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) footer.pt-foot1:not(#d){display:block!important;text-align:center!important;margin:26pt 0 0!important;padding:9pt 0 0!important;border-top:.6pt solid #BDBDBD!important;background:none!important;font:400 10.5pt/1.5 'Assistant',sans-serif!important;color:#444!important;white-space:normal!important;break-inside:avoid}
  html.pt-doc body:not(#a):not(#b):not(#c) footer.pt-foot1 .ys-sign-name{font-weight:600!important;color:#1E3B35!important}
  html.pt-doc body:not(#a):not(#b):not(#c) footer.pt-foot1 .ys-sign-social{display:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) footer.pt-foot1 a.ys-sign-site{color:#1E3B35!important;text-decoration:underline!important;background:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) footer:not(.pt-foot1){display:none!important}
  html.pt-doc body:not(#a):not(#b):not(#c) details>*{display:block}
  html.pt-doc body:not(#a):not(#b):not(#c) details .body,html.pt-doc body:not(#a):not(#b):not(#c) details .rd{display:block!important}
  html.pt-doc body:not(#a):not(#b):not(#c) a{color:inherit!important;text-decoration:none!important;background:none!important}
}
`;
  (document.head || de).appendChild(css);
  /* לפני הדפסה: פותחים את כל הקופסאות המקופלות, והשם של הקובץ הוא רק הכותרת עם שם המטופל */
  if(/(^|\/)(tirgul|t|a)\.html$/.test(location.pathname)){ de.classList.add('pt-doc');
    var prOpen = [], prTitle = null;
    addEventListener('beforeprint', function(){ prOpen = [].filter.call(document.querySelectorAll('details'), function(d){ return !d.open; }); prOpen.forEach(function(d){ d.open = true; });
      var h = document.getElementById('ttl'); prTitle = document.title; if(h && h.textContent.trim()) document.title = h.textContent.trim(); });
    addEventListener('afterprint', function(){ prOpen.forEach(function(d){ d.open = false; }); prOpen = []; if(prTitle != null){ document.title = prTitle; prTitle = null; } });
  }
  var IOS_HOW = '<ol><li>פותחים את הדף בספארי. אם הוא נפתח בתוך וואטסאפ, לוחצים על החץ או על "פתיחה בספארי".</li><li>לוחצים על כפתור השיתוף, הריבוע עם החץ למעלה (בתחתית המסך או ליד שורת הכתובת).</li><li>גוללים ובוחרים "הוספה למסך הבית".</li><li>לוחצים "הוספה". האייקון יופיע במסך הבית.</li></ol>';
  var isTg = /(^|\/)(tirgul|t)\.html$/.test(location.pathname);
  IOS_HOW += isTg
    ? '<p class="pt-sv-n">חשוב לדעת באייפון: האייקון שומר את התרגול של השבוע שבו {הוספת|הוספת|הוספתם} אותו. כשמגיע לינק חדש בוואטסאפ, הוא נפתח בספארי ולא באייקון. כדי לראות אותו באייקון: לחיצה ארוכה על הלינק בוואטסאפ, "העתקה", ואז באייקון לוחצים על "פתיחה מהלינק שהעתקתי". אפשר גם פשוט לפתוח את הלינק מהוואטסאפ, כמו תמיד.</p>'
    : '<p class="pt-sv-n">חשוב לדעת באייפון: האייקון והספארי שומרים כל אחד בנפרד את מה {שכתבת וסימנת|שכתבת וסימנת|שכתבתם וסימנתם}. לכן כדאי להוסיף למסך הבית כבר בהתחלה, ומאז לפתוח תמיד מהאייקון.</p>';
  var samsung = /SamsungBrowser/i.test(navigator.userAgent);
  var AND_SAM = '<p class="pt-sv-b">בדפדפן של סמסונג (סמסונג אינטרנט)</p><ol><li>לוחצים על שלושת הקווים בפינה למטה.</li><li>בוחרים "הוסף דף אל" (או "הוספת דף ל").</li><li>בוחרים "מסך הבית" ומאשרים.</li></ol>';
  var AND_CHR = '<p class="pt-sv-b">בכרום</p><ol><li>לוחצים על שלוש הנקודות למעלה.</li><li>בוחרים "הוספה למסך הבית" או "התקנת אפליקציה".</li><li>מאשרים. האייקון יופיע במסך הבית.</li></ol>';
  var AND_HOW = '<p class="pt-sv-n">אם הדף נפתח בתוך וואטסאפ, קודם פותחים אותו בדפדפן: שלוש הנקודות למעלה, ואז "פתיחה בדפדפן".</p>' + (samsung ? AND_SAM + AND_CHR : AND_CHR + AND_SAM);
  function howHTML(){
    return '<div class="pt-sv-how" role="region" aria-label="איך מוסיפים למסך הבית"><div class="pt-sv-tabs" role="tablist">'
      + '<button type="button" role="tab" data-pt-os="ios" aria-selected="' + ios + '">אייפון</button><button type="button" role="tab" data-pt-os="and" aria-selected="' + (!ios) + '">אנדרואיד</button></div>'
      + '<div class="pt-sv-os" data-os="ios"' + (ios ? '' : ' hidden') + '>' + IOS_HOW + '</div><div class="pt-sv-os" data-os="and"' + (ios ? ' hidden' : '') + '>' + AND_HOW + '</div></div>';
  }
  /* o: {title, text, pdf, pdfFirst, dismiss} */
  function html(o){ o = o || {};
    var home = !standalone, pdf = !!o.pdf;
    if(!home && !pdf) return '';
    var hb = home ? '<button type="button" class="' + (o.pdfFirst ? 'gh' : '') + '" data-pt-home>הוספה למסך הבית</button>' : '';
    var pb = pdf ? '<button type="button" class="' + (o.pdfFirst || !home ? '' : 'gh') + '" data-pt-pdf>הדפסה או שמירה כ־PDF</button>' : '';
    var title = o.title || 'שיהיה {קרוב אליך|קרוב אלייך|קרוב אליכם}';
    var text = o.text || (home ? 'כדי לחזור לכאן בקלות, אפשר להוסיף את העמוד למסך הבית.' : '');
    if(pdf) text += (text ? ' ' : '') + 'בשמירה כ־PDF ייפתח חלון הדפסה, ושם אפשר לבחור לשמור כקובץ.';
    return '<details class="pt-save"><summary><h3>' + title + '</h3><svg class="pt-sv-chev" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary><div class="pt-sv-in"><p>' + text + '</p><div class="pt-sv-btns">' + (o.pdfFirst ? pb + hb : hb + pb)
      + (o.dismiss && home ? '<button type="button" class="tx" data-pt-dismiss>לא עכשיו</button>' : '') + '</div>' + (home ? howHTML() : '') + '</div></details>';
  }
  function openHow(card){ if(deferred){ var d = deferred; deferred = null; d.prompt(); return; } var h = card && card.querySelector('.pt-sv-how'); if(h){ h.classList.toggle('show'); if(h.classList.contains('show')) h.scrollIntoView({behavior:'smooth', block:'nearest'}); } }
  document.addEventListener('click', function(ev){
    var tb = ev.target.closest && ev.target.closest('[data-pt-os]'); if(tb){ var hw = tb.closest('.pt-sv-how'), os = tb.getAttribute('data-pt-os');
      hw.querySelectorAll('[data-pt-os]').forEach(function(x){ x.setAttribute('aria-selected', String(x === tb)); }); hw.querySelectorAll('.pt-sv-os').forEach(function(x){ x.hidden = x.getAttribute('data-os') !== os; }); return; }
    var b = ev.target.closest && ev.target.closest('[data-pt-home],[data-pt-pdf],[data-pt-dismiss],.pt-home-link'); if(!b) return;
    var card = b.closest('.pt-save');
    if(b.hasAttribute('data-pt-pdf')){ document.querySelectorAll('details').forEach(function(d){ if(!d.closest('.tg-prev')) d.open = true; }); setTimeout(function(){ window.print(); }, 60); return; }
    if(b.hasAttribute('data-pt-dismiss')){ try{ localStorage.setItem(HIDE, '1'); }catch(e){} if(card) card.remove(); return; }
    if(b.classList.contains('pt-home-link')){ var p = b.closest('.pt-panel'); if(p) p.classList.remove('open');
      card = document.querySelector('.pt-save'); if(!card){ card = insertAuto(true); } if(card){ card.setAttribute('data-force', '1'); card.hidden = false; card.open = true; card.scrollIntoView({behavior:'smooth', block:'center'}); var hw = card.querySelector('.pt-sv-how'); if(deferred) openHow(card); else if(hw) hw.classList.add('show'); } return; }
    openHow(card);
  }, true);
  function insertAuto(force){
    if(standalone || document.querySelector('.pt-save')) return document.querySelector('.pt-save');
    if(!force && (window.PT_SAVE_AUTO === false || hidden())) return null;
    var f = document.querySelector('footer.ys-sign'); if(!f) return null;
    f.insertAdjacentHTML('beforebegin', html({dismiss: !force}).replace('class="pt-save"', 'class="pt-save pt-save-auto"'));
    return document.querySelector('.pt-save');
  }
  window.ptSave = { html: html, insert: insertAuto, standalone: standalone };
  /* קישור קבוע בגלגל ההגדרות */
  if(!standalone){ var mo = new MutationObserver(function(){ document.querySelectorAll('.pt-panel').forEach(function(p){ if(!p.classList.contains('open')) return; var l = p.querySelector('.pt-home-link'); if(l && l === p.lastElementChild) return; if(l) p.appendChild(l); else p.insertAdjacentHTML('beforeend', '<button type="button" class="pt-home-link">הוספה למסך הבית</button>'); }); });
    function watch(){ mo.observe(document.body, {subtree:true, attributes:true, attributeFilter:['class'], childList:true}); }
    if(document.body) watch(); else document.addEventListener('DOMContentLoaded', watch); }
  function auto(){ if(window.PT_SAVE_AUTO === false) return; var n = 0; (function t(){ if(insertAuto() || ++n > 12) return; setTimeout(t, 250); })(); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', auto); else auto();
  /* באתרים עם לשוניות: הכרטיס מופיע רק בלשונית הראשונה (בית), לא ביומן ובשאר הלשוניות (24.12.2026) */
  function onHome(){ var tl = [].filter.call(document.querySelectorAll('[role="tablist"]'), function(x){ return !x.closest('.pt-save,.pt-panel'); })[0]; if(!tl) return true;
    var tabs = [].slice.call(tl.querySelectorAll('[role="tab"]')); if(!tabs.length) tabs = [].slice.call(tl.querySelectorAll('button,a'));
    if(!tabs.length) return true;
    var act = tabs.filter(function(t){ return t.getAttribute('aria-selected') === 'true' || t.classList.contains('on') || t.classList.contains('active'); })[0];
    return !act || act === tabs[0]; }
  function syncTab(){ var c = document.querySelector('.pt-save-auto'); if(!c || c.getAttribute('data-force')) return; var h = !onHome(); if(c.hidden !== h) c.hidden = h; }
  var tmo = new MutationObserver(syncTab);
  function watchTabs(){ tmo.observe(document.body, {subtree:true, attributes:true, attributeFilter:['aria-selected'], childList:true}); syncTab(); }
  if(document.body) watchTabs(); else document.addEventListener('DOMContentLoaded', watchTabs);
  addEventListener('hashchange', function(){ setTimeout(syncTab, 30); });
})();

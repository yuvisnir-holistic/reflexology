/* שלושת האתרים של יובל, עם mine.css: רקע הכותרת בהגדרות, אנימציה עדינה בכותרת, ושם האתר בשורת הלשוניות בגלילה. (23.12.2026) */
(function(){
  var de = document.documentElement, site = (de.className.match(/m-(kl|pi|ne)/)||[])[1] || 'kl', K = 'mine-head-' + site;
  var O = [['sand','חול'],['sage','מרווה'],['sky','תכלת'],['lilac','לילך']], DEF = {kl:'sage', pi:'lilac', ne:'sky'}[site];
  function getH(){ var v; try{ v = localStorage.getItem(K); }catch(e){} return O.some(function(o){ return o[0] === v; }) ? v : DEF; }
  de.setAttribute('data-mhead', getH());
  function add(pn){ if(pn.querySelector('.m-h')) return;
    var p = document.createElement('p'); p.className = 'm-hl'; p.textContent = 'רקע הכותרת';
    var g = document.createElement('div'); g.className = 'pt-seg m-h'; g.setAttribute('role','group'); g.setAttribute('aria-label','רקע הכותרת');
    O.forEach(function(o){ var b = document.createElement('button'); b.type = 'button'; b.textContent = o[1]; b.setAttribute('aria-pressed', String(o[0] === getH()));
      b.onclick = function(e){ e.stopPropagation(); try{ localStorage.setItem(K, o[0]); }catch(x){} de.setAttribute('data-mhead', o[0]); g.querySelectorAll('button').forEach(function(y){ y.setAttribute('aria-pressed', String(y === b)); }); }; g.appendChild(b); });
    pn.appendChild(p); pn.appendChild(g); }
  function panel(){ var pn = document.querySelector('.pt-panel'); if(!pn){ setTimeout(panel, 200); return; } add(pn); new MutationObserver(function(){ add(pn); }).observe(pn, {childList:true}); }
  function scene(){ var h = document.getElementById('hdr'), m = innerWidth < 640, y = m ? 94 : 74, xs = m ? [40,360] : [52,348], s = document.createElement('div'); s.className = 'scene'; s.setAttribute('aria-hidden','true');
    var one = {
      kl: function(x,k){ var o = '<path class="sf" d="M'+(x-52)+' '+y+' C'+(x-30)+' '+(y-3)+' '+(x+30)+' '+(y+3)+' '+(x+52)+' '+y+'"/>'; for(var i=0;i<3;i++) o += '<ellipse class="rp" style="--d:'+(k*5+i*.9)+'s" cx="'+x+'" cy="'+y+'" rx="40" ry="8"/>'; return o; },
      pi: function(x){ return '<circle class="me" cx="'+(x-9)+'" cy="'+y+'" r="15"/><circle class="me b" cx="'+(x+9)+'" cy="'+y+'" r="15"/>'; },
      ne: function(x,k){ var o = ''; [12,20,28].forEach(function(r,i){ o += '<circle class="br" style="--d:'+(i*.35)+'s" cx="'+x+'" cy="'+y+'" r="'+r+'"/>'; }); return o; }
    }[site];
    s.innerHTML = '<svg viewBox="0 0 400 140" preserveAspectRatio="'+(m ? 'xMidYMin meet' : 'xMidYMax slice')+'">'+one(xs[0],0)+one(xs[1],1)+'</svg>'; h.insertBefore(s, h.firstChild); }
  function bar(){ var t = document.getElementById('tabbar'), r = t.querySelector('.row'), n = document.querySelector('#hdr h1').textContent;
    var a = document.createElement('button'); a.type = 'button'; a.className = 'tbt'; a.setAttribute('aria-label', n + ', לראש הדף'); a.innerHTML = '<i aria-hidden="true"></i><span></span>'; a.lastChild.textContent = n; a.onclick = function(){ scrollTo({top:0, behavior:'smooth'}); }; t.insertBefore(a, t.firstChild);
    function fit(){ var on = de.classList.contains('pt-bar-on'); de.classList.remove('pt-bar-on'); de.style.setProperty('--tbh', t.offsetHeight + 'px'); if(on) de.classList.add('pt-bar-on'); de.style.setProperty('--tnw', r.offsetWidth + 'px'); }
    fit(); addEventListener('resize', fit); setTimeout(fit, 600); if(document.fonts && document.fonts.ready) document.fonts.ready.then(fit); if(window.ResizeObserver) new ResizeObserver(fit).observe(r);
    function stk(){ de.classList.toggle('tb-stuck', scrollY > 10 && t.getBoundingClientRect().top <= .5); } addEventListener('scroll', stk, {passive:true}); stk(); }
  function go(){ var st = document.createElement('style'); st.textContent = 'html[data-pt="night"] .pt-panel :is(.m-h,.m-hl){display:none!important}'; document.head.appendChild(st); panel(); scene(); bar(); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();

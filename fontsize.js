/* גודל כתב: קטן, רגיל, גדול (ברירת מחדל רגיל), נשמר בין הדפים של אתר הכלים. מי שהיה על "גדול מאוד" עובר לגדול */
(function(){
  if (window.__ysFont) return; window.__ysFont = true;
  var KEY = window.YS_FONT_KEY || 'ys-font', SIZES = window.YS_FONT_SIZES || [['0','קטן',0.9],['1','רגיל',1],['2','גדול',1.12]];
  function get(){ var v, D = window.YS_FONT_DEFAULT || '1'; try{ v = localStorage.getItem(KEY) || D; }catch(e){ v = D; } return SIZES.some(function(x){ return x[0]===v; }) ? v : (v > SIZES[SIZES.length-1][0] ? SIZES[SIZES.length-1][0] : '1'); }
  function apply(k){
    var s = SIZES.filter(function(x){ return x[0]===k; })[0] || SIZES[0];
    var de = document.documentElement; de.style.zoom = s[2] === 1 ? '' : String(s[2]);
    /* זום מגדיל גם את הרוחב, אז מקטינים את רוחב הדף באותו יחס כדי שלא תהיה גלילה לצד */
    de.style.width = s[2] === 1 ? '' : (100 / s[2]).toFixed(3) + 'vw';
    document.documentElement.setAttribute('data-ys-font', s[0]);
  }
  apply(get());
  window.ysFontGet = get;
  window.ysFontSet = function(k){ try{ localStorage.setItem(KEY, k); }catch(e){} apply(k); };
  function mount(){
    if (document.getElementById('ysFontBtn') || !document.body) return;
    var css = document.createElement('style'); css.id = 'ys-font-css';
    css.textContent =
      '#ysFontBtn{position:fixed;bottom:calc(var(--ysf-b,18px) + env(safe-area-inset-bottom,0px));right:16px;z-index:2147483000;width:44px;height:44px;border-radius:50%;border:2px solid #16332D;background:#fff;color:#16332D;font:800 17px/1 Assistant,Arial,sans-serif;cursor:pointer;box-shadow:0 2px 10px -4px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;padding:0}' +
      '#ysFontBtn small{font-size:10px;margin-inline-start:1px}' +
      '#ysFontMenu{position:fixed;bottom:calc(var(--ysf-b,18px) + 46px + env(safe-area-inset-bottom,0px));right:16px;z-index:2147483001;display:none;gap:4px;background:#fff;border:1px solid rgba(22,51,45,.2);border-radius:14px;padding:6px;box-shadow:0 10px 30px -10px rgba(0,0,0,.35);direction:rtl}' +
      '#ysFontMenu.open{display:flex}' +
      '#ysFontMenu button{min-width:58px;min-height:44px;border:0;border-radius:10px;background:none;color:#16332D;font-family:Assistant,Arial,sans-serif;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:4px 8px}' +
      '#ysFontMenu button b{line-height:1}#ysFontMenu button span{font-size:11px;opacity:.75}' +
      '#ysFontMenu button.on{background:#E9EFE9;font-weight:700}' +
      '@media print{#ysFontBtn,#ysFontMenu{display:none}}';
    document.head.appendChild(css);
    var b = document.createElement('button'); b.id = 'ysFontBtn'; b.type = 'button';
    b.setAttribute('aria-label', 'גודל כתב'); b.title = 'גודל כתב';
    b.innerHTML = 'א<small>א</small>';
    var m = document.createElement('div'); m.id = 'ysFontMenu'; m.setAttribute('role', 'group'); m.setAttribute('aria-label', 'גודל כתב');
    function paint(){
      var k = get(); m.innerHTML = '';
      SIZES.forEach(function(s, i){
        var x = document.createElement('button'); x.type = 'button'; x.className = s[0]===k ? 'on' : '';
        x.setAttribute('aria-pressed', s[0]===k ? 'true' : 'false');
        x.innerHTML = '<b style="font-size:' + [12,15,18,21][i] + 'px">א</b><span>' + s[1] + '</span>';
        x.onclick = function(e){ e.stopPropagation(); try{ localStorage.setItem(KEY, s[0]); }catch(er){} apply(s[0]); paint(); m.classList.remove('open'); };
        m.appendChild(x);
      });
    }
    b.onclick = function(e){ e.stopPropagation(); paint(); m.classList.toggle('open'); };
    document.addEventListener('click', function(){ m.classList.remove('open'); });
    document.body.appendChild(b); document.body.appendChild(m);
    /* אם יש בתחתית המסך משהו קבוע (סרגל ניווט, כפתור), הכפתור עולה מעליו */
    function place(){
      var H = innerHeight, W = innerWidth, lift = 18;
      var all = document.body.getElementsByTagName('*');
      for (var i = 0; i < all.length; i++){
        var el = all[i]; if (el === b || el === m || m.contains(el)) continue;
        var cs = getComputedStyle(el); if (cs.position !== 'fixed' || cs.display === 'none' || cs.visibility === 'hidden') continue;
        var r = el.getBoundingClientRect(); if (!r.width || !r.height || r.height > 160 || r.bottom < H - 140 || r.top > H) continue;
        if (r.right > W - 70 && r.left < W - 10) lift = Math.max(lift, H - r.top + 10);
      }
      document.documentElement.style.setProperty('--ysf-b', Math.min(lift, H/2) + 'px');
    }
    setTimeout(place, 300); setTimeout(place, 1500); addEventListener('resize', function(){ clearTimeout(window.__ysfp); window.__ysfp = setTimeout(place, 200); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
  addEventListener('storage', function(e){ if (e.key === KEY) apply(get()); });
})();

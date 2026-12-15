/* גרסת יום וערב לדפי המטופלים. אוטומטי: ערב משש בערב עד שש בבוקר. הכפתור קובע ידנית ונשמר. */
(function(){
  var KEY='ys-boker-theme';
  function pref(){ try{ return localStorage.getItem(KEY)||'auto'; }catch(e){ return 'auto'; } }
  function now(){ var p=pref(); if(p==='day'||p==='night') return p; var h=new Date().getHours(); return (h>=18||h<6)?'night':'day'; }
  var SUN='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>';
  var MOON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>';
  function apply(){
    var t=now(); document.documentElement.setAttribute('data-theme',t);
    var m=document.querySelector('meta[name="theme-color"]'); if(m) m.setAttribute('content', t==='night'?'#0F221E':'#FBF8F1');
    var b=document.getElementById('bkTheme'); if(b){ b.innerHTML=t==='night'?SUN:MOON; b.setAttribute('aria-label', t==='night'?'מעבר לגרסת יום':'מעבר לגרסת ערב'); }
  }
  apply();
  function mount(){
    var h=document.querySelector('header'); if(!h||document.getElementById('bkTheme')) return;
    var b=document.createElement('button'); b.type='button'; b.id='bkTheme';
    b.onclick=function(){ try{ localStorage.setItem(KEY, now()==='night'?'day':'night'); }catch(e){} apply(); };
    h.appendChild(b); apply();
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',mount); else mount();
  setInterval(function(){ if(pref()==='auto') apply(); },60000);
})();

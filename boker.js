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

/* ===== צבע היסוד, סצנה מונפשת בכותרת וקונפטי ===== */
(function(){
  var EL=['esh','ruach','mayim','afar'];
  var fl=function(x,s,c){ return '<g transform="translate('+x+' '+(140-60*s)+') scale('+s+')"><path class="fl" fill="'+c+'" d="M15 60C3 52 2 38 9 26 12 34 16 36 17 32 15 22 19 9 30 0 29 14 38 22 40 36 42 50 31 60 15 60Z"/></g>'; };
  var lf=function(x,s){ return '<g transform="translate('+x+' '+(140-70*s)+') scale('+s+')"><g class="lf"><path d="M20 70V30" stroke="var(--bk-el)" stroke-width="3" fill="none"/><path fill="var(--bk-el2)" d="M20 40C6 38 0 26 2 14 14 16 22 26 20 40Z"/><path fill="var(--bk-el)" d="M20 32C34 30 40 18 38 6 26 8 18 18 20 32Z"/></g></g>'; };
  var SC={
    esh: '<svg viewBox="0 0 400 140" preserveAspectRatio="xMidYMax slice">'+fl(20,.9,'var(--bk-el2)')+fl(70,1.3,'var(--bk-el)')+fl(310,1.1,'var(--bk-el2)')+fl(355,.8,'var(--bk-el)')+'<circle class="sp" cx="110" cy="70" r="3" fill="var(--bk-el2)"/><circle class="sp" cx="290" cy="60" r="2.5" fill="var(--bk-el)"/><circle class="sp" cx="340" cy="40" r="2" fill="var(--bk-el2)"/><circle class="sp" cx="50" cy="40" r="2" fill="var(--bk-el)"/></svg>',
    ruach:'<svg viewBox="0 0 400 140" preserveAspectRatio="xMidYMid slice" fill="none" stroke="var(--bk-el)" stroke-width="3" stroke-linecap="round"><path class="wd" d="M-20 40C60 20 110 60 190 40S320 20 420 40"/><path class="wd" d="M-20 80C80 60 140 100 220 80S330 60 420 85" stroke="var(--bk-el2)"/><path class="wd" d="M-20 115C70 100 150 130 230 112S350 98 420 118"/></svg>',
    mayim:'<svg viewBox="0 0 400 140" preserveAspectRatio="none"><path class="wv b" fill="var(--bk-el2)" opacity=".5" d="M0 100Q50 85 100 100T200 100T300 100T400 100T500 100T600 100V140H0Z"/><path class="wv" fill="var(--bk-el2)" opacity=".7" d="M0 112Q50 98 100 112T200 112T300 112T400 112T500 112T600 112V140H0Z"/></svg>',
    afar: '<svg viewBox="0 0 400 140" preserveAspectRatio="xMidYMax slice"><path fill="var(--bk-el2)" opacity=".45" d="M0 140V115Q80 92 170 112T400 104V140Z"/>'+lf(40,1)+lf(330,1.2)+lf(368,.75)+'</svg>',
    none: '<svg viewBox="0 0 400 140" preserveAspectRatio="xMidYMid slice"><circle class="sp" cx="40" cy="40" r="3" fill="var(--bk-gold)"/><circle class="sp" cx="360" cy="50" r="2.5" fill="var(--bk-gold)"/><circle class="sp" cx="330" cy="100" r="2" fill="var(--bk-gold)"/><circle class="sp" cx="70" cy="100" r="2" fill="var(--bk-gold)"/></svg>'
  };
  var cur=null;
  window.bkEl=function(id){
    var key=EL.indexOf(id)>=0?id:'none'; if(key===cur) return; cur=key;
    if(key==='none') document.documentElement.removeAttribute('data-el'); else document.documentElement.setAttribute('data-el',key);
    var h=document.querySelector('header'); if(!h) return;
    var s=h.querySelector('.bk-scene'); if(!s){ s=document.createElement('div'); s.className='bk-scene'; s.setAttribute('aria-hidden','true'); h.insertBefore(s,h.firstChild); }
    s.innerHTML=SC[key];
  };
  window.bkConfetti=function(el,many){
    if(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var r=el&&el.getBoundingClientRect?el.getBoundingClientRect():{left:innerWidth/2,top:innerHeight/2,width:0,height:0};
    var cs=getComputedStyle(document.documentElement), cols=[cs.getPropertyValue('--bk-el').trim()||'#2F6358',cs.getPropertyValue('--bk-el2').trim()||'#D9C394',cs.getPropertyValue('--bk-gold').trim()||'#B89A5E'];
    var n=many?60:24;
    for(var i=0;i<n;i++){ (function(){
      var d=document.createElement('i'); d.className='bk-confetti'; d.style.background=cols[i%3];
      var x=r.left+r.width/2, y=r.top+r.height/2; d.style.left=x+'px'; d.style.top=y+'px'; if(i%3===1) d.style.borderRadius='50%';
      document.body.appendChild(d);
      var a=Math.random()*Math.PI*2, v=(many?140:90)+Math.random()*(many?160:80), dx=Math.cos(a)*v, dy=Math.sin(a)*v-(many?120:70), rot=(Math.random()*720-360);
      d.animate([{transform:'translate(0,0) rotate(0)',opacity:1},{transform:'translate('+dx+'px,'+(dy+160)+'px) rotate('+rot+'deg)',opacity:0}],{duration:900+Math.random()*600,easing:'cubic-bezier(.2,.7,.3,1)'}).onfinish=function(){d.remove();};
    })(); }
  };
})();

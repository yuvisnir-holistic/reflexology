/* קו תחתון מעוצב לכל הקישורים: קו דק שמתפוגג בשני הקצוות, רק מתחת לטקסט (לא מתחת לאייקון או לחץ).
   כלל לכל האתרים של יובל. כל קישור שיש לו קו תחתון רגיל מקבל במקומו את הקו הזה. */
(function(){
  if(window.__ulf) return; window.__ulf = true;
  var css = ''
    + '.ulf-t{--ulf-c:currentColor;background-image:linear-gradient(90deg,transparent 0,var(--ulf-c) 25%,var(--ulf-c) 75%,transparent 100%);background-repeat:no-repeat;background-size:100% 1px;background-position:0 100%;padding-bottom:.02em;-webkit-box-decoration-break:clone;box-decoration-break:clone}'
    + '@supports (color: color-mix(in oklab, red 50%, blue)){.ulf-t{--ulf-c:color-mix(in oklab,currentColor 55%,transparent)}}'
    + '@media print{.ulf-t{background:none!important;text-decoration:underline}}';
  function addCss(){ if(document.getElementById('ulfCss')) return; var s = document.createElement('style'); s.id = 'ulfCss'; s.textContent = css; (document.head || document.documentElement).appendChild(s); }
  var SEL = 'a,button,summary,[role="button"],[class*="lnk"],[class*="link"]';
  function wrapText(el){
    for(var i = 0; i < el.childNodes.length; i++){ var n = el.childNodes[i];
      if(n.nodeType === 3 && n.nodeValue.trim()){ var sp = document.createElement('span'); sp.className = 'ulf-t'; el.insertBefore(sp, n); sp.appendChild(n); } }
  }
  function scan(){
    var els = document.querySelectorAll(SEL);
    for(var i = 0; i < els.length; i++){ var el = els[i];
      if(el.__ulf){ if(el.__ulf === 2) wrapText(el); continue; }
      var cs = getComputedStyle(el); if(!/underline/.test(cs.textDecorationLine)) continue;
      el.style.setProperty('text-decoration', 'none', 'important');
      if(cs.display === 'inline'){ el.__ulf = 1; el.classList.add('ulf-t'); }
      else { el.__ulf = 2; wrapText(el); }
    }
  }
  var q = 0;
  function soon(){ if(q) return; q = 1; setTimeout(function(){ q = 0; try{ scan(); }catch(e){} }, 120); }
  function start(){ addCss(); scan(); new MutationObserver(soon).observe(document.body, {childList:true, subtree:true, characterData:true}); setTimeout(scan, 800); setTimeout(scan, 2500); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

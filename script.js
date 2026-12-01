(function(){
  // 轻微淡入（尊重 prefers-reduced-motion；不支持 IntersectionObserver 时直接显示）
  var els=document.querySelectorAll('.reveal');
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce||!('IntersectionObserver' in window)){
    for(var i=0;i<els.length;i++)els[i].classList.add('in');
  }else{
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});
    },{rootMargin:'0px 0px -8% 0px'});
    for(var j=0;j<els.length;j++)io.observe(els[j]);
  }

  // 平滑锚点（兜底：部分微信内置浏览器不支持 CSS scroll-behavior）
  document.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click',function(ev){
      var id=a.getAttribute('href').slice(1);var t=id?document.getElementById(id):null;
      if(!t)return;ev.preventDefault();
      t.scrollIntoView(reduce?undefined:{behavior:'smooth',block:'start'});
      if(history.replaceState)history.replaceState(null,'','#'+id);
    });
  });

  // 一键复制邮箱：优先 Clipboard API，失败则回退 execCommand（兼容微信内置浏览器）
  var btn=document.getElementById('copyEmail'),src=document.getElementById('email');
  if(!btn||!src)return;
  function fallback(text){
    var ta=document.createElement('textarea');
    ta.value=text;ta.setAttribute('readonly','');
    ta.style.cssText='position:fixed;top:0;left:0;opacity:0;font-size:16px';
    document.body.appendChild(ta);ta.focus();ta.select();ta.setSelectionRange(0,text.length);
    var ok=false;try{ok=document.execCommand('copy');}catch(e){}
    document.body.removeChild(ta);return ok;
  }
  function feedback(ok){
    btn.textContent=ok?'已复制':'请长按复制';btn.classList.add('done');
    clearTimeout(btn._t);btn._t=setTimeout(function(){btn.textContent='复制';btn.classList.remove('done');},1800);
  }
  btn.addEventListener('click',function(){
    var text=src.getAttribute('data-email')||src.textContent.trim();
    if(navigator.clipboard&&window.isSecureContext){
      navigator.clipboard.writeText(text).then(function(){feedback(true);},function(){feedback(fallback(text));});
    }else{feedback(fallback(text));}
  });
})();

(function(){var m=function(x){return window.matchMedia&&matchMedia('(display-mode: '+x+')').matches};
if(!(navigator.standalone===true||m('standalone')||m('fullscreen')))return;
var v=document.querySelector('meta[name=viewport]');if(v&&!/viewport-fit/.test(v.content))v.content+=',viewport-fit=cover';
var s=document.createElement('style');s.textContent='body{padding-bottom:calc(60px + env(safe-area-inset-bottom))!important;padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}html{scroll-padding-bottom:72px}.appbar{position:fixed;z-index:50;left:0;right:0;bottom:0;display:flex;gap:0;margin:0;max-width:none;background:var(--bg);border-top:1px solid var(--ln);padding:0 env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}.appbar button{all:unset;box-sizing:border-box;flex:1;min-width:0;height:60px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font:500 15px/1.3 "IBM Plex Sans KR",sans-serif;color:var(--ink);cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}.appbar button:active{background:var(--tint)}.appbar button:focus-visible{outline:3px solid currentColor;outline-offset:-4px}.appbar button:disabled{color:var(--mut);opacity:.5;cursor:default}.appbar svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}@media print{.appbar{display:none}}';
document.head.appendChild(s);
var n=document.createElement('nav');n.className='appbar';n.setAttribute('aria-label','앱 단추');
var b=function(t,p,f){var x=document.createElement('button');x.type='button';x.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+p+'"/></svg><span aria-live="polite">'+t+'</span>';x.onclick=f;n.appendChild(x);return x};
var k=b('뒤로','M15 5l-7 7 7 7',function(){history.back()}),
w=b('앞으로','M9 5l7 7-7 7',function(){history.forward()}),
h=b('공유','M12 15V4M8 7.5L12 3.5l4 4M7 11H5.5v9.5h13V11H17',function(){var u=location.origin+location.pathname,l=h.querySelector('span'),say=function(t){l.textContent=t;setTimeout(function(){l.textContent='공유'},2000)};
if(navigator.share)navigator.share({title:document.title,url:u}).catch(function(){});
else if(navigator.clipboard)navigator.clipboard.writeText(u).then(function(){say('주소 복사됨')},function(){say('복사 안 됨')});else say('복사 안 됨')});
var o=function(){var g=window.navigation;k.disabled=g&&'canGoBack' in g?!g.canGoBack:history.length<2;w.disabled=g&&'canGoForward' in g?!g.canGoForward:false};
o();addEventListener('pageshow',o);addEventListener('popstate',o);addEventListener('hashchange',o);
document.body.appendChild(n)})()

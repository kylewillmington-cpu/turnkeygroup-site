/* Reviews: swaps in the live Airbnb feed (/api/reviews), then sets the two rows gliding.
   Rows are off for reduced motion (they swipe by hand instead). Review text is only ever added as text, never as HTML. */
(function(){var d=document,sec=d.querySelector('.rvs'),rows=[].slice.call(d.querySelectorAll('.rv-w')),list=d.getElementById('ra'),more=d.getElementById('ra-more');if(!sec||!list)return;
var M=['January','February','March','April','May','June','July','August','September','October','November','December'],all=[],shown=0,STEP=18;
function el(t,c,x){var n=d.createElement(t);if(c)n.className=c;if(x)n.textContent=x;return n;}
var star=d.querySelector('.rv-avg svg');
function card(r){var li=el('li','rv'),s=el('span','rv-s');s.setAttribute('role','img');s.setAttribute('aria-label',r.stars+' out of 5 stars');
for(var i=0;i<5;i++){var v=star.cloneNode(true);if(i>=r.stars)v.setAttribute('class','off');s.appendChild(v);}
li.appendChild(s);li.appendChild(el('blockquote','',r.text));
if(r.reply){var a=el('p','rv-a');a.appendChild(el('b','','Our reply'));a.appendChild(d.createTextNode(r.reply));li.appendChild(a);}
var w=el('p','rv-w-o'),m=r.month.split('-');w.appendChild(el('b','',r.name));w.appendChild(el('span','',r.area+' · '+M[m[1]-1]+' '+m[0]));li.appendChild(w);return li;}
function fill(n,rs){n.textContent='';rs.forEach(function(r){n.appendChild(card(r));});}
function live(f){all=f.reviews;d.getElementById('rv-avg').textContent=f.average.toFixed(2);
var top=all.filter(function(r){return r.stars===5&&r.text.length>=60&&r.text.length<=220;}).slice(0,24);
if(top.length>7)rows.forEach(function(w,i){fill(w.firstElementChild,top.filter(function(_,k){return k%2===i;}));});
shown=Math.min(9,all.length);fill(list,all.slice(0,shown));more.hidden=shown>=all.length;}
more.addEventListener('click',function(){var a=all.slice(shown,shown+STEP),first=null;a.forEach(function(r){var c=card(r);first=first||c;list.appendChild(c);});shown+=a.length;more.hidden=shown>=all.length;if(first){first.tabIndex=-1;first.focus({preventScroll:true});}});
function glide(){if(matchMedia('(prefers-reduced-motion: reduce)').matches){rows.forEach(function(w,i){w.tabIndex=0;w.setAttribute('role','region');w.setAttribute('aria-label','Guest reviews, row '+(i+1)+', scroll sideways');});return;}
rows.forEach(function(w){var u=w.firstElementChild,n=u.children.length;[].slice.call(u.children).forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');u.appendChild(k);});w.style.setProperty('--t',n*7+'s');w.classList.add('go');});
var b=d.querySelector('.rv-b'),held=false,off=false;function set(){sec.classList.toggle('held',held||off);}
b.hidden=false;b.addEventListener('click',function(){held=!held;b.textContent=held?'Play':'Pause';b.setAttribute('aria-pressed',held);set();});
if('IntersectionObserver' in window)new IntersectionObserver(function(x){off=!x[0].isIntersecting;set();}).observe(sec);}
fetch('/api/reviews').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(f){if(f&&f.reviews&&f.reviews.length)live(f);}).catch(function(){}).then(glide);
})();

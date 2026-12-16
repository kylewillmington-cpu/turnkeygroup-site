/* Reviews glide: two copies of each row make a seamless loop. Off for reduced motion (rows swipe by hand instead). */
(function(){var d=document,rows=[].slice.call(d.querySelectorAll('.rv-w')),sec=d.querySelector('.rvs'),b=d.querySelector('.rv-b');
if(!sec||matchMedia('(prefers-reduced-motion: reduce)').matches){rows.forEach(function(w){w.tabIndex=0;w.setAttribute('role','region');w.setAttribute('aria-label','Guest reviews, scroll sideways');});return;}
rows.forEach(function(w){var u=w.firstElementChild,n=u.children.length;[].slice.call(u.children).forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');u.appendChild(k);});w.style.setProperty('--t',n*7+'s');w.classList.add('go');});
var held=false,off=false;function set(){sec.classList.toggle('held',held||off);}
b.hidden=false;b.addEventListener('click',function(){held=!held;b.textContent=held?'Play reviews':'Pause reviews';b.setAttribute('aria-pressed',held);set();});
if('IntersectionObserver' in window)new IntersectionObserver(function(x){off=!x[0].isIntersecting;set();}).observe(sec);
})();

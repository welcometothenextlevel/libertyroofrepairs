(function(){
var EMAIL='sales.libertyroofing@gmail.com',PHONE='03 8618 6947',TEL='0386186947';
var b=document.getElementById('navBtn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
function err(f,msg){
 var p=f.querySelector('.form-err');
 if(!p){p=document.createElement('p');p.className='form-err';f.insertBefore(p,f.firstChild)}
 p.textContent=msg;
}
Array.prototype.forEach.call(document.querySelectorAll('form.jsQuote'),function(f){
 f.addEventListener('submit',function(ev){
  ev.preventDefault();
  var g=function(k){var el=f.elements[k];return el?el.value.trim():''};
  var name=g('name'),phone=g('phone');
  if(!name||!phone){err(f,'Please add your name and a phone number so we can call you back.');return}
  var suburb=g('suburb'),svc=g('service'),msg=g('message');
  var body='Name: '+name+'\nPhone: '+phone+'\nSuburb: '+(suburb||'-')+'\nService: '+(svc||'-')+'\n\n'+(msg||'');
  var subject='Free quote request - '+name+(suburb?' ('+suburb+')':'');
  var box=document.createElement('div');
  box.className='sent';
  box.innerHTML='<h3>Thanks '+name.replace(/[<>&]/g,'')+', that is on its way.</h3>'+
   '<p>Your email program should have opened with the details below already filled in. Press send and we will call you back, usually the same day.</p>'+
   '<p class="sent-alt">Nothing opened? Call us on <a href="tel:'+TEL+'">'+PHONE+'</a> or email <a href="mailto:'+EMAIL+'">'+EMAIL+'</a> and quote these details:</p>'+
   '<pre>'+body.replace(/[<>&]/g,'')+'</pre>';
  f.parentNode.replaceChild(box,f);
  window.location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
 })
});
})();
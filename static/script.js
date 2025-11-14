// script.js (client-side interactivity for neon project)

// sidebar toggle
function toggleSidebar(){
  const s = document.getElementById('sidebar');
  if(!s) return;
  s.classList.toggle('open');
}

// feedback popup
function openFeedback(){
  const p = document.getElementById('feedback');
  if(p) p.classList.add('open');
}
function closeFeedback(){
  const p = document.getElementById('feedback');
  if(p) p.classList.remove('open');
}
function submitFeedback(){
  const txt = document.getElementById('fbText');
  const v = txt ? txt.value : '';
  alert("Thanks for the feedback — you'll see it in console.");
  console.log("Feedback:", v);
  closeFeedback();
}

// particles generation (if desired)
(function spawnParticles(){
  const c = document.querySelector('.particles');
  if(!c) return;
  for(let i=0;i<30;i++){
    const el = document.createElement('div');
    el.style.position='fixed';
    el.style.width='6px';
    el.style.height='6px';
    el.style.borderRadius='50%';
    el.style.left = Math.random()*100 + 'vw';
    el.style.top = 100 + Math.random()*80 + 'vh';
    el.style.background = Math.random()>0.5 ? '#5ac8fa' : '#ff3ccf';
    el.style.opacity = 0.08 + Math.random()*0.4;
    el.style.filter = 'blur(4px)';
    el.style.transition = 'transform 12s linear';
    c.appendChild(el);
    setTimeout(()=> el.style.transform = `translateY(-130vh)`, 100);
    setTimeout(()=> el.remove(), 15000 + Math.random()*5000);
  }
  setInterval(()=> spawnParticles(), 5000);
})();

// make sure course module links encode properly (handled server-side)
// nothing more required here

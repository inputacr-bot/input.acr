(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const bar=document.body.appendChild(document.createElement('div'));bar.id='bar';
addEventListener('scroll',()=>bar.style.transform=`scaleX(${scrollY/(document.body.scrollHeight-innerHeight||1)})`,{passive:true});
document.querySelectorAll('article').forEach(c=>{c.onpointermove=e=>{const b=c.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;c.style.setProperty('--x',x+'px');c.style.setProperty('--y',y+'px');
if(!still&&e.pointerType=='mouse')c.style.transform=`perspective(800px) rotateX(${(.5-y/b.height)*8}deg) rotateY(${(x/b.width-.5)*8}deg)`};c.onpointerleave=()=>c.style.transform=''});
if(window.gsap&&!still){gsap.registerPlugin(ScrollTrigger);
gsap.from('.hero>*, main>h1',{y:50,opacity:0,duration:1,stagger:.12,ease:'power4.out'});
gsap.utils.toArray('section, .grid article').forEach(el=>gsap.from(el,{y:60,opacity:0,duration:.9,ease:'power3.out',clearProps:'all',scrollTrigger:{trigger:el,start:'top 90%'}}))}
if(!still){document.querySelectorAll('button,.chip').forEach(el=>el.addEventListener('pointerdown',e=>{const b=el.getBoundingClientRect(),d=el.appendChild(document.createElement('span'));
d.style.cssText=`position:absolute;pointer-events:none;width:12px;height:12px;border-radius:50%;background:#fff8;left:${e.clientX-b.left-6}px;top:${e.clientY-b.top-6}px`;
d.animate([{scale:1,opacity:1},{scale:18,opacity:0}],600).onfinish=()=>d.remove()}));
if(window.gsap){gsap.to('.hero',{yPercent:12,opacity:.3,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
gsap.utils.toArray('section h2').forEach(h=>gsap.fromTo(h,{x:-30},{x:0,ease:'none',scrollTrigger:{trigger:h,start:'top bottom',end:'top 55%',scrub:true}}))}}
if(!window.THREE)return;
let R;try{R=new THREE.WebGLRenderer({alpha:true,antialias:true})}catch(x){return}
R.domElement.id='gl';R.domElement.setAttribute('aria-hidden','true');document.body.prepend(R.domElement);
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(55,1,.1,100);C.position.z=9;
const core=new THREE.Group();S.add(core);
const wire=(g,color,opacity)=>new THREE.Mesh(g,new THREE.MeshBasicMaterial({color,wireframe:true,transparent:true,opacity,blending:THREE.AdditiveBlending}));
const shell=wire(new THREE.IcosahedronGeometry(2.1,1),0x6366f1,.55),heart=wire(new THREE.OctahedronGeometry(1,0),0x06b6d4,.9);core.add(shell,heart);
const rings=[2.8,3.2,3.6].map((r,i)=>{const m=wire(new THREE.TorusGeometry(r,.012,4,120),i%2?0x06b6d4:0x818cf8,.6);m.rotation.set(1.1+i*.7,i*.9,0);core.add(m);return m});
const n=innerWidth<850?600:1800,pos=new Float32Array(n*3).map(()=>(Math.random()-.5)*28),g=new THREE.BufferGeometry();
g.setAttribute('position',new THREE.BufferAttribute(pos,3));
const stars=new THREE.Points(g,new THREE.PointsMaterial({color:0x67e8f9,size:.045,transparent:true,opacity:.75}));S.add(stars);
let mx=0,my=0;const home=!!document.querySelector('.hero');
const draw=t=>{const s=still?0:t/1000;shell.rotation.set(s*.13,s*.19,0);heart.rotation.set(-s*.5,s*.7,0);heart.scale.setScalar(1+Math.sin(s*2)*.08);
rings.forEach((m,i)=>m.rotation.z=s*(.2+i*.12));stars.rotation.y=s*.015;stars.position.y=still?0:scrollY*.0015;
core.rotation.y+=(mx*.6-core.rotation.y)*.05;core.rotation.x+=(my*.4-core.rotation.x)*.05;R.render(S,C)};
const size=()=>{R.setPixelRatio(Math.min(devicePixelRatio,1.75));R.setSize(innerWidth,innerHeight);C.aspect=innerWidth/innerHeight;C.updateProjectionMatrix();
const wide=innerWidth>850,h=Math.tan(C.fov*Math.PI/360)*C.position.z,w=h*C.aspect,k=Math.min(1,(wide?w*.36:w*.8)/3.7,h*.8/3.7);
core.scale.setScalar(k);core.position.set(wide?w-3.8*k:0,wide?0:-h*.35,0);draw(0)};
size();addEventListener('resize',size);
if(!still){addEventListener('pointermove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5});R.setAnimationLoop(draw)}})();
(()=>{const f=document.querySelector('#mail');if(!f)return;const s=f.querySelector('[role=status]'),btn=f.querySelector('button'),start=Date.now();
f.onsubmit=async e=>{e.preventDefault();btn.disabled=true;btn.setAttribute('aria-busy','true');s.textContent='Sending…';
try{const r=await fetch('/api/contact',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({...Object.fromEntries(new FormData(f)),elapsed:Date.now()-start}),signal:AbortSignal.timeout(15000)});
const j=await r.json().catch(()=>({}));if(!r.ok||!j.ok)throw new Error(j.error);f.reset();s.textContent='✓ Message accepted for delivery. Thank you.'}
catch(x){s.textContent='✕ Not sent. '+(x.name=='Error'&&x.message||'The server could not be reached.')+' You can email input.acr@gmail.com instead.'}
btn.disabled=false;btn.removeAttribute('aria-busy');window.turnstile?.reset()}})();

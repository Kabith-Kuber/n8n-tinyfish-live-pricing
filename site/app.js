const details=[
  {tag:'N8N / START',title:'A run starts on demand.',copy:'The manual trigger makes the full sequence easy to inspect during a demo. It can be replaced with a schedule or webhook for production use.',owner:'OWNED BY N8N'},
  {tag:'N8N / INSTRUCTION',title:'Give the browser a precise job.',copy:'The task names the live Notion pricing page and requests a structured list of plans, both billing options, and source URLs. It explicitly asks for no invented prices.',owner:'OWNED BY N8N'},
  {tag:'TINYFISH / LIVE WEB',title:'TinyFish does the web work.',copy:'n8n sends the task to TinyFish. TinyFish navigates the live page, reads the displayed plans, and returns structured data. The API key stays on the n8n server.',owner:'OWNED BY TINYFISH'},
  {tag:'N8N / OUTPUT',title:'Check it before it moves on.',copy:'The final node requires plan names, prices, and a Notion source URL. It formats a compact Markdown report and rejects incomplete responses.',owner:'OWNED BY N8N'}
];
const steps=[...document.querySelectorAll('.step')];
const tour=document.querySelector('#guided-tour');
let tourTimer=null,tourIndex=0;
function selectStep(index){steps.forEach((button,i)=>{button.classList.toggle('selected',i===index);button.setAttribute('aria-current',i===index?'step':'false')});const d=details[index];for(const [id,value] of Object.entries({'#detail-tag':d.tag,'#detail-title':d.title,'#detail-copy':d.copy,'#detail-owner':d.owner}))document.querySelector(id).textContent=value;document.querySelector('#tour-progress').style.width=`${(index+1)*25}%`;tourIndex=index;}
function stopTour(){clearInterval(tourTimer);tourTimer=null;tour.setAttribute('aria-pressed','false');tour.innerHTML='Play guided tour <span>▶</span>';}
steps.forEach((button,i)=>button.addEventListener('click',()=>{stopTour();selectStep(i)}));
tour.addEventListener('click',()=>{if(tourTimer){stopTour();return}selectStep(0);document.querySelector('#workflow').scrollIntoView({behavior:'smooth'});tour.setAttribute('aria-pressed','true');tour.innerHTML='Pause guided tour <span>Ⅱ</span>';tourTimer=setInterval(()=>{if(tourIndex===3){stopTour();document.querySelector('#result').scrollIntoView({behavior:'smooth'});return}selectStep(tourIndex+1)},2300)});
selectStep(0);

const tabs=[...document.querySelectorAll('.view-tab')];
tabs.forEach(tab=>tab.addEventListener('click',()=>{tabs.forEach(t=>{const active=t===tab;t.classList.toggle('active',active);t.setAttribute('aria-selected',String(active))});document.querySelectorAll('.view-panel').forEach(panel=>panel.hidden=panel.dataset.panel!==tab.dataset.view)}));
let savedRun=null,billing='monthly';
function renderPrices(){if(!savedRun)return;document.querySelector('#billing-label').textContent=billing==='monthly'?'Monthly billing':'Annual billing';document.querySelector('#price-cards').innerHTML=savedRun.plans.map((plan,i)=>`<article class="price-card" style="--order:${i}"><span class="price-index">0${i+1} / NOTION PLAN</span><h3>${plan.name}</h3><div class="price-value">${billing==='monthly'?plan.monthly:plan.annual}<span>${plan.name==='Enterprise'?'':' / month'}</span></div><a href="${plan.source}" target="_blank" rel="noopener">View source ↗</a></article>`).join('')}
document.querySelectorAll('.billing-button').forEach(button=>button.addEventListener('click',()=>{billing=button.dataset.billing;document.querySelectorAll('.billing-button').forEach(b=>{const active=b===button;b.classList.toggle('active',active);b.setAttribute('aria-pressed',String(active))});renderPrices()}));
async function copy(text,button){try{await navigator.clipboard.writeText(text);const old=button.innerHTML;button.textContent='Copied ✓';setTimeout(()=>button.innerHTML=old,1800)}catch{button.textContent='Copy unavailable'}}
document.querySelector('#copy-report').addEventListener('click',e=>savedRun&&copy(savedRun.markdown,e.currentTarget));
document.querySelector('#copy-json').addEventListener('click',e=>savedRun&&copy(JSON.stringify(savedRun,null,2),e.currentTarget));
fetch('/live-run.json').then(r=>{if(!r.ok)throw Error('Saved run unavailable');return r.json()}).then(data=>{if(!Array.isArray(data.plans)||!data.markdown)throw Error('Invalid saved run');savedRun=data;document.querySelector('#json-output').textContent=JSON.stringify(data,null,2);renderPrices()}).catch(()=>{document.querySelector('#json-output').textContent='Saved run could not be loaded. Use the GitHub example linked in the repo.';document.querySelector('#price-cards').textContent='Saved run unavailable.'});

const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('in-view');observer.unobserve(entry.target)}}),{threshold:.12});document.querySelectorAll('.section-head,.result-frame,.why article,.explorer,.view-panel').forEach(el=>{el.classList.add('reveal');observer.observe(el)});

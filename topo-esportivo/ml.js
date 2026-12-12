window.__sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.__set=(el,v)=>{el.focus();el.select&&el.select();document.execCommand('selectAll');document.execCommand('insertText',false,v);el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));return el.value};
window.__open=async(title)=>{const h=[...document.querySelectorAll('h3')].find(e=>e.textContent.trim()===title);const c=h.closest('.accordion-container');const t=c.querySelector('.accordion-container__toggle');if(t.getAttribute('aria-expanded')!=='true'){t.click();await __sleep(1500)}return c};
window.__conf=async(c)=>{const b=[...c.querySelectorAll('button')].find(b=>b.textContent.trim()==='Confirmar');b.click();await __sleep(5000);return true};
window.__title=async(t)=>{const c=await __open('Título');const i=[...c.querySelectorAll('input')].find(e=>e.offsetParent&&e.type!=='checkbox');__set(i,t);return __conf(c)};
window.__photos=async(sport)=>{const c=await __open('Fotos');const s=c.querySelector('#task-content-picture_uploader_task');const imgs=()=>[...s.querySelectorAll('img.media-uploader__picture-img')];
const up=async n=>{const u=`https://raw.githubusercontent.com/wpaginas/shopzone-imagens/dd18dd2afaacdbc9e3520ff263b8f5ed906cfa5e/topo-esportivo/${sport}/0${n}.jpg`;const b=await (await fetch(u)).blob();const inp=s.querySelector('input[type=file]');const dt=new DataTransfer();dt.items.add(new File([b],`topo-${sport}-0${n}.jpg`,{type:'image/jpeg'}));inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));for(let k=0;k<25;k++){await __sleep(700);if(imgs().some(i=>i.src.includes('_122026'))&&!imgs().some(i=>i.src.startsWith('blob:')))break}};
for(let i=0;i<6;i++){const b=s.querySelector('button[aria-label^="Excluir foto"]');if(!b)break;b.click();await __sleep(600)}
await up(1);await __sleep(1500);
let tries=0;while(tries++<5){const all=imgs();const fo=all.findIndex(i=>!i.src.includes('_122026'));if(fo<0)break;const n=Math.floor(fo/2)+1;s.querySelector(`button[aria-label="Excluir foto ${n}"]`).click();await __sleep(800)}
for(const n of [2,3,4,5,6]){await up(n);await __sleep(800)}
return imgs().map(i=>i.src.slice(-30)).filter((x,ix)=>ix%2==0)};
window.__desc=(esp,extra)=>`Topo de bolo de ${esp} personalizado com o nome e a idade do aniversariante, ideal para festa de aniversário com tema de ${esp}.
${extra}
O nome e a idade vêm na plaquinha, com acabamento liso, bordas suaves e cores fortes que aparecem bem nas fotos da festa.
Material: plástico PLA leve e firme, com duas hastes de 8 x 3 mm para espetar no bolo e placa de 3 mm.
Medidas: 12 cm de largura e 13 cm de altura (com hastes).
Cor contrastante com a base, para o nome ficar bem legível.
Como personalizar: depois da compra, envie pelo chat da plataforma o nome e a idade. Produzido em até 3 dias úteis após você enviar o nome pelo chat.
Não possui marcas de times ou clubes.
Também temos topo de bolo de outros esportes na loja: futebol, basquete, beach tennis, natação e vôlei.`;
window.__rest=async(esp,extra,tipo,withPhotos)=>{const out=[];let c;
if(withPhotos){c=[...document.querySelectorAll('h3')].find(e=>e.textContent.trim()==='Fotos').closest('.accordion-container');out.push(await __conf(c));}
c=await __open('Descrição');__set(c.querySelector('textarea'),__desc(esp,extra));out.push(await __conf(c));
c=await __open('Características principais');const lab=[...c.querySelectorAll('*')].find(e=>e.children.length==0&&e.textContent.trim().startsWith('Tipo de topo'));let p=lab,inp;while(p&&!(inp=p.querySelector('input')))p=p.parentElement;out.push(inp.value);__set(inp,tipo);out.push(await __conf(c));return out};
window.__check=()=>[[...document.querySelectorAll('input')].filter(e=>e.type=='text'&&e.value).map(e=>e.value).slice(0,8),document.querySelector('textarea')?.value.slice(0,60),[...document.querySelectorAll('img.media-uploader__picture-img')].map(i=>i.src.slice(-26)).filter((x,i)=>i%2==0)];
'ok'

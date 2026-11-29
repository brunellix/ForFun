import re, json, os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def rd(p): return open(R+p,encoding='utf8').read()
def rep(s,a,b,count=1):
    assert s.count(a)>=1, ('MISSING',a[:80])
    return s.replace(a,b) if count==0 else s.replace(a,b,count)

# ---------- tracker ----------
t=rd('tracker/tracker-combattimento.html')
t=rep(t,'function queue(items){S.pending=(S.pending||[]).concat(items); save(); location.hash="#combattimento";',
        'function queue(items){S.pending=(S.pending||[]).concat(items); save(); go("combattimento");')
t=rep(t,'''function route(){
  const v=(location.hash||"#combattimento").slice(1);''','''let VIEW="combattimento";
function go(v){VIEW=v; route(); scrollTo(0,0)}
window.dmproView=go;
document.addEventListener("click",e=>{const a=e.target.closest("a[data-view]"); if(a){e.preventDefault(); go(a.dataset.view)}});
function route(){
  const v=VIEW;''')
t=rep(t,'window.addEventListener("hashchange",route);','')
t=rep(t,'<a href="#gruppo">Gruppo</a>','<a href="#gruppo" data-view="gruppo">Gruppo</a>')
# bestiario nel costruttore di incontri
t=rep(t,'<button class="btn small" id="encAdd">Aggiungi mostro</button>',
 '<select id="encBest" aria-label="Aggiungi dal bestiario" style="width:auto;min-height:34px;padding:2px 8px;font-size:14px"></select><button class="btn small" id="encAdd">Aggiungi mostro a mano</button>')
t=rep(t,'''function renderEnc(){
  const tb=document.getElementById("encBody");''','''function bestiary(){try{const d=JSON.parse(localStorage.getItem("dmpro-pngmostri-v1")); return d&&Array.isArray(d.mon)?d.mon:null}catch(e){return null}}
function renderBest(){
  const sel=document.getElementById("encBest"); const mons=bestiary();
  if(!mons){sel.innerHTML=`<option value="">Bestiario non disponibile</option>`; sel.disabled=true; return}
  const crn=c=>{const [a,b]=String(c).split("/");return b?a/b:+a};
  sel.disabled=!mons.length;
  sel.innerHTML=`<option value="">${mons.length?"+ Dal bestiario…":"Bestiario vuoto"}</option>`+[...mons].sort((a,b)=>crn(a.cr)-crn(b.cr)||a.name.localeCompare(b.name)).map(m=>`<option value="${m.id}">${esc(m.name)} (GS ${m.cr})</option>`).join("");
}
function fromBest(id){
  const m=(bestiary()||[]).find(x=>x.id===id); if(!m) return;
  const bonus=m.init??Math.floor((m.ab.des-10)/2);
  const ex=E.list.find(x=>x.bestId===m.id);
  if(ex) ex.qty=Math.min(20,ex.qty+1); else E.list.push({id:uid(),bestId:m.id,name:m.name,cr:m.cr,qty:1,ac:m.ac,hp:m.hp,bonus});
  saveEnc(); renderEnc(); toast(`${m.name} aggiunto all'incontro`);
}
function renderEnc(){
  renderBest();
  const tb=document.getElementById("encBody");''')
t=rep(t,'''document.getElementById("view-incontro").addEventListener("click",e=>{''','''document.getElementById("encBest").addEventListener("change",e=>{if(e.target.value){fromBest(e.target.value); e.target.value=""}});
document.getElementById("view-incontro").addEventListener("click",e=>{''')
# gruppo sincronizzato con la campagna attiva
t=rep(t,'function saveParty(){try{localStorage.setItem(PKEY,JSON.stringify(P))}catch(e){}}','''function saveParty(){try{localStorage.setItem(PKEY,JSON.stringify(P))}catch(e){}}
const CKEY="dmpro-campagna-v1";
function activeCamp(){try{const d=JSON.parse(localStorage.getItem(CKEY)); if(!d||!d.camps) return null; return {d,c:d.camps.find(x=>x.id===d.cur)||d.camps[0]}}catch(e){return null}}
function syncCampaign(){
  const a=activeCamp(); if(!a||!a.c) return; const c=a.c;
  P.campName=c.name;
  if(!c.players.length){saveParty(); return}
  const old=P.sample?P.list:[]; if(P.sample) P={sample:false,list:[],campName:c.name};
  const ids=new Set(c.players.map(p=>p.id));
  P.list=P.list.filter(m=>!m.campPid||ids.has(m.campPid));
  for(const pl of c.players){
    let m=P.list.find(x=>x.campPid===pl.id);
    if(!m){const nm=(pl.pc||pl.player||"PG").trim(); const tpl=old.find(o=>o.name.replace(/ \\(es\\.\\)$/,"")===nm);
      m={id:uid(),campPid:pl.id,ac:tpl?tpl.ac:12,hpMax:tpl?tpl.hpMax:10,hp:tpl?tpl.hp:10,bonus:tpl?tpl.bonus:0}; P.list.push(m)}
    m.name=(pl.pc||pl.player||"PG").trim(); m.level=Math.min(20,Math.max(1,pl.lvl|0||1));
  }
  saveParty();
}
function writeBack(p){
  if(!p.campPid) return; const a=activeCamp(); if(!a) return;
  const pl=a.c.players.find(x=>x.id===p.campPid); if(!pl) return;
  pl.pc=p.name; pl.lvl=p.level; try{localStorage.setItem(CKEY,JSON.stringify(a.d))}catch(e){}
}''')
t=rep(t,'''  if(p.hp>p.hpMax) p.hp=p.hpMax;
  saveParty(); renderParty(); renderDiff();''','''  if(p.hp>p.hpMax) p.hp=p.hpMax;
  if(f==="name"||f==="level") writeBack(p);
  saveParty(); renderParty(); renderDiff();''')
t=rep(t,'''<p class="hint">Il gruppo resta salvato tra un combattimento e l'altro.''','''<p class="hint" id="campLink"></p>
      <p class="hint">Il gruppo resta salvato tra un combattimento e l'altro.''')
t=rep(t,'''function renderParty(){
  document.getElementById("partyCount").textContent=P.list.length;''','''function renderParty(){
  document.getElementById("partyCount").textContent=P.list.length;
  document.getElementById("campLink").textContent=P.campName?`Nomi e livelli sono gli stessi del gruppo della campagna “${P.campName}”: se li cambi qui, cambiano anche lì. CA, PF e bonus di iniziativa si gestiscono qui.`:"";''')
t=rep(t,'load(); loadParty(); loadEnc();','load(); loadParty(); syncCampaign(); loadEnc();')
open(R+'app/moduli/tracker.html','w').write(t)

# ---------- png e mostri ----------
p=rd('png-mostri/png-mostri.html')
p=rep(p,'''<div class="quick" style="margin-top:12px"><span class="label">Per il tracker</span><span class="num">CA ${m.ac}</span><span class="num">PF max ${m.hp}</span><span class="num">Bonus iniz. ${sg(initOf(m))}</span></div>''',
'''<div class="quick" style="margin-top:12px"><span class="label">Combattimento</span><span class="num">CA ${m.ac}</span><span class="num">PF max ${m.hp}</span><span class="num">Bonus iniz. ${sg(initOf(m))}</span>
    <span class="group" style="margin-left:auto"><button class="btn small" data-act="toenc">Aggiungi all'incontro</button>${window.parent!==window&&parent.dmproGo?`<button class="btn small ghost" data-act="openenc">Apri l'incontro</button>`:""}</span></div>''')
p=rep(p,'''  const a=t.dataset.act, x=cur();
  if(a==="edit"){editing=true;renderDetail()}''','''  const a=t.dataset.act, x=cur();
  if(a==="toenc"&&x){
    let E; try{E=JSON.parse(localStorage.getItem("dmpro-encounter-v1"))}catch(e){} if(!E||!Array.isArray(E.list)) E={list:[]};
    const ex=E.list.find(r=>r.bestId===x.id);
    if(ex) ex.qty=Math.min(20,ex.qty+1); else E.list.push({id:uid(),bestId:x.id,name:x.name,cr:x.cr,qty:1,ac:x.ac,hp:x.hp,bonus:initOf(x)});
    try{localStorage.setItem("dmpro-encounter-v1",JSON.stringify(E))}catch(e){}
    const q=E.list.find(r=>r.bestId===x.id).qty; toast(`${x.name} nell'incontro: ${q}`); return}
  if(a==="openenc"){try{parent.dmproGo("combattimento","incontro")}catch(e){} return}
  if(a==="edit"){editing=true;renderDetail()}''')
open(R+'app/moduli/png-mostri.html','w').write(p)

# ---------- campagna, note ----------
c=rd('campagna/campagna.html')
c=rep(c,'''${fs("s.status","Stato",''','''${fs("s.status","Stato",''')
c=rep(c,'''${ft("s.encounters","Incontri",s.encounters,"c3","Mostri e difficoltà (dal costruttore del tracker)")}''','''${ft("s.encounters","Incontri",s.encounters,"c3","Mostri e difficoltà (dal costruttore di incontri)")}''')
open(R+'app/moduli/campagna.html','w').write(c)
open(R+'app/moduli/personaggi.html','w').write(rd('personaggi/personaggi.html'))
n=rd('note-trame/note-trame.html')
open(R+'app/moduli/note-trame.html','w').write(n)

# ---------- guscio ----------
mods=[("campagna","Campagna","campagna.html"),("personaggi","Personaggi","personaggi.html"),("combattimento","Combattimento","tracker.html"),("png-mostri","PNG e mostri","png-mostri.html"),("note-trame","Note e trame","note-trame.html")]
shell=open(R+'app/shell.html',encoding='utf8').read()
tpls="\n".join(f'<template id="m-{k}">\n{open(R+"app/moduli/"+f,encoding="utf8").read()}\n</template>' for k,_,f in mods)
shell=shell.replace('<!--TEMPLATES-->',tpls)
open(R+'app/dungeon-master-pro.html','w').write(shell)
print('ok',len(shell))

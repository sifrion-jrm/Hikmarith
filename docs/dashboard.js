'use strict';
const $=id=>document.getElementById(id), repo='https://github.com/sifrion-jrm/Hikmarith', raw='https://raw.githubusercontent.com/sifrion-jrm/Hikmarith/dashboard-data/docs/dashboard-data.json';
let data=null,mode='archive',activity='archive',page=0,filtered=[],loading=false;
const size=25, fmt=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Dhaka',year:'numeric',month:'2-digit',day:'2-digit'});
function dayOf(d){const p=Object.fromEntries(fmt.formatToParts(d).map(x=>[x.type,x.value]));return p.year+'-'+p.month+'-'+p.day}
function addDay(s,n){const d=new Date(s+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)}
function element(tag,text,cls){const e=document.createElement(tag);if(text!==undefined)e.textContent=String(text);if(cls)e.className=cls;return e}
function link(text,url){const a=element('a',text);a.href=url;return a}
function problemURL(p){return p.contestId&&p.index?'https://codeforces.com/problemset/problem/'+encodeURIComponent(p.contestId)+'/'+encodeURIComponent(p.index):null}
function sourceURL(p){return p.path?repo+'/blob/main/'+p.path.split('/').map(encodeURIComponent).join('/'):null}
function group(items,fn){const m=new Map();for(const p of items){const keys=fn(p);for(const k of keys){if(k!==null&&k!==undefined)m.set(k,(m.get(k)||0)+1)}}return m}
function cf(){return data?.codeforces}
function list(which){return which==='archive'?data?.archive||[]:cf()?.solved||[]}
function metric(name,val,note){const e=element('div',undefined,'metric');e.append(element('span',name),element('strong',val),element('small',note));return e}
function renderMetrics(){const c=cf(),p=c?.profile, a=list('archive');$('metrics').replaceChildren(metric('ARCHIVED FILES',a.length,'GitHub repository'),metric('ACCEPTED PROBLEMS',c?c.solved.length+(c.truncated?'+':''):'—','Unique Codeforces problems'),metric('CURRENT RATING',p?.rating??'—',p?.rank||'Not rated / unavailable'),metric('PEAK RATING',p?.maxRating??'—',p?.maxRank||'Not rated / unavailable'),metric('SUBMISSIONS',c?c.submissions+(c.truncated?'+':''):'—','Public submission history'),metric('CONTESTS',c?c.history.length:'—','Rated contests'),metric('MATCHED ARCHIVE',a.filter(x=>x.id).length,'Known problem IDs'),metric('TOPICS',group(a,p=>p.tags).size,'Archived topic coverage'))}
function bar(n,max,cls){const t=element('div',undefined,'bar-track'), f=element('div',undefined,'fill '+cls);f.style.width=(Math.min(1,n/Math.max(1,max))*100)+'%';t.append(f);return t}
function renderRatings(){const a=group(list('archive'),p=>[p.rating]),b=group(list('solved'),p=>[p.rating]),goal=data.config.target_per_rating,rs=[...new Set([...data.config.ratings,...a.keys(),...b.keys()])].sort((x,y)=>x-y);$('ratings').replaceChildren();for(const r of rs){const n=a.get(r)||0,m=b.get(r)||0,e=element('div',undefined,'bar-row'),t=element('div');t.append(bar(n,Math.max(goal,n,m),'gold'),bar(m,Math.max(goal,n,m),'mint'));e.append(element('span',r),t,element('span',n+'/'+goal+' · '+(cf()?m:'—')));$('ratings').append(e)}}
function renderCalendar(){const items=list(activity),counts=group(items,p=>[p.date]),today=dayOf(new Date()),start=addDay(today,-111);let best=0,current=0,run=0,prev=null;for(const d of [...counts.keys()].sort()){run=prev&&addDay(prev,1)===d?run+1:1;best=Math.max(best,run);prev=d}let d=counts.has(today)?today:addDay(today,-1);while(counts.has(d)){current++;d=addDay(d,-1)}$('calendar').replaceChildren();$('streak').textContent=activity==='solved'&&!cf()?'Codeforces data unavailable':current+' day current streak · '+best+' day best streak · '+counts.size+' active days';for(let i=0;i<112;i++){const day=addDay(start,i),n=counts.get(day)||0,b=element('button',undefined,'day l'+Math.min(n,4));b.title=day+': '+n;b.setAttribute('aria-label',b.title);b.onclick=()=>{$('dayDetail').textContent=day+' · '+n+' '+(activity==='archive'?'new archived files':'first accepted problems')+(n?' · '+items.filter(p=>p.date===day).map(p=>p.name).join(', '):'')};$('calendar').append(b)}$('dayDetail').textContent='Select a day to see its problems.'}
function renderTopics(){const g=[...group(list(mode),p=>p.tags)].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));$('topics').replaceChildren();if(!g.length)$('topics').append(element('p','No matched topics available.','muted'));for(const [tag,n] of g){const b=element('button',undefined,'topic');b.append(element('span',tag),element('span',n+' problems'),bar(n,g[0][1],'mint'));b.onclick=()=>{$('tagFilter').value=tag;page=0;renderRows();$('library').scrollIntoView({behavior:'smooth'})};$('topics').append(b)}}
function renderSubmissions(){const root=$('submissions');root.replaceChildren();if(!cf()?.recent.length){root.append(element('p',cf()?'No submissions yet.':'Waiting for Codeforces synchronization.','muted'));return}for(const s of cf().recent.slice(0,12)){const d=element('div',undefined,'submission'),t=element('div');const u=problemURL(s);t.append(u?link(s.name,u):element('span',s.name),element('div',dayOf(new Date(s.time*1000)),'muted'));d.append(t,element('span',s.verdict,s.verdict==='OK'?'ok':'muted'));root.append(d)}}
function renderContest(){const h=cf()?.history||[],root=$('contests');root.replaceChildren();$('ratingSummary').textContent=h.length?h.length+' rated contests · latest '+h.at(-1).newRating:cf()?'No rated contests yet.':'Waiting for Codeforces synchronization.';const table=element('table');for(const x of h.slice().reverse()){const row=element('tr');row.append(element('td',dayOf(new Date(x.ratingUpdateTimeSeconds*1000))),element('td',x.contestName),element('td',x.newRating+' ('+(x.newRating-x.oldRating>=0?'+':'')+(x.newRating-x.oldRating)+')'));table.append(row)}root.append(table);drawChart()}
function drawChart(){const canvas=$('ratingChart'),h=cf()?.history||[],w=Math.max(200,canvas.clientWidth),height=240,dpr=window.devicePixelRatio||1;canvas.width=w*dpr;canvas.height=height*dpr;const c=canvas.getContext('2d');c.scale(dpr,dpr);c.clearRect(0,0,w,height);c.font='12px system-ui';c.fillStyle='#a9b7ac';if(!h.length){c.fillText('Rating history will appear here.',16,120);canvas.onmousemove=null;return}const min=Math.min(...h.map(x=>x.newRating))-50,max=Math.max(...h.map(x=>x.newRating))+50, left=42,right=w-18,top=16,bottom=210;const x=i=>h.length===1?(left+right)/2:left+i*(right-left)/(h.length-1),y=v=>bottom-(v-min)/(max-min)*(bottom-top);for(let i=0;i<5;i++){const v=min+(max-min)*i/4,yy=y(v);c.strokeStyle='#30463b';c.beginPath();c.moveTo(left,yy);c.lineTo(right,yy);c.stroke();c.fillText(Math.round(v),3,yy+4)}c.strokeStyle='#c9af73';c.lineWidth=2;c.beginPath();h.forEach((p,i)=>i?c.lineTo(x(i),y(p.newRating)):c.moveTo(x(i),y(p.newRating)));c.stroke();for(let i=0;i<h.length;i++){c.fillStyle='#c9af73';c.beginPath();c.arc(x(i),y(h[i].newRating),3,0,2*Math.PI);c.fill()}canvas.onmousemove=e=>{const i=h.length===1?0:Math.max(0,Math.min(h.length-1,Math.round((e.clientX-canvas.getBoundingClientRect().left-left)/(right-left)*(h.length-1))));$('ratingDetail').textContent=h[i].contestName+' · '+h[i].newRating+' · '+dayOf(new Date(h[i].ratingUpdateTimeSeconds*1000))}}
function options(id,values,label){const select=$(id),old=select.value;select.replaceChildren(new Option(label,''));for(const v of values)select.add(new Option(String(v),String(v)));if([...select.options].some(o=>o.value===old))select.value=old}
function renderFilters(){const a=list(mode);options('ratingFilter',[...new Set(a.map(p=>p.rating??'Unrated'))].sort((a,b)=>(Number(a)||99999)-(Number(b)||99999)),'All ratings');options('tagFilter',[...new Set(a.flatMap(p=>p.tags))].sort(),'All topics')}
function renderRows(){const q=$('search').value.toLowerCase(),r=$('ratingFilter').value,t=$('tagFilter').value,sort=$('sort').value;filtered=list(mode).filter(p=>(!q||[p.name,p.id,p.path,...p.tags].join(' ').toLowerCase().includes(q))&&(!r||String(p.rating??'Unrated')===r)&&(!t||p.tags.includes(t)));const cmp={id:(a,b)=>(a.contestId??Infinity)-(b.contestId??Infinity)||String(a.index||'').localeCompare(String(b.index||''))||a.name.localeCompare(b.name),recent:(a,b)=>(b.date||'').localeCompare(a.date||''),rating:(a,b)=>(a.rating??Infinity)-(b.rating??Infinity),name:(a,b)=>a.name.localeCompare(b.name)};filtered.sort(cmp[sort]);page=Math.min(page,Math.max(0,Math.ceil(filtered.length/size)-1));$('results').textContent=filtered.length+' matching '+(mode==='archive'?'source files':'accepted problems');$('rows').replaceChildren();for(const [i,p] of filtered.slice(page*size,(page+1)*size).entries()){const tr=element('tr'),links=element('td');if(problemURL(p))links.append(link('Problem ↗',problemURL(p)));if(sourceURL(p))links.append(link('C++ ↗',sourceURL(p)));tr.append(element('td',page*size+i+1),element('td',p.name+(p.id?' · '+p.id:'')),element('td',p.rating??'Unrated'),element('td',p.tags.join(', ')||'—'),element('td',p.date||'—'),links);$('rows').append(tr)}$('page').textContent=(page+1)+' / '+Math.max(1,Math.ceil(filtered.length/size));$('prev').disabled=page===0;$('next').disabled=(page+1)*size>=filtered.length}
function render(){const c=cf();$('status').textContent='Archive: '+(data.archiveUpdatedAt?new Date(data.archiveUpdatedAt).toLocaleString():'initial snapshot')+' · Codeforces: '+(c?new Date(c.updatedAt).toLocaleString():'pending')+(data.cfError?' · '+data.cfError:'')+(c?.truncated?' · Submission history capped at 10,000.':'');renderMetrics();renderRatings();renderCalendar();renderContest();renderSubmissions();renderFilters();renderTopics();renderRows()}
const snapshotKey='hikmarith-dashboard-snapshot-v1';
const apiBranch='https://api.github.com/repos/sifrion-jrm/Hikmarith/branches/dashboard-data';
const rawBase='https://raw.githubusercontent.com/sifrion-jrm/Hikmarith/';
function validSnapshot(s){return s?.version===1&&Array.isArray(s.archive)&&s.config&&Number.isFinite(Date.parse(s.archiveUpdatedAt))}
function freshness(s){return Date.parse(s?.archiveUpdatedAt)||0}
async function getJSON(url){const res=await fetch(url,{cache:'no-store',signal:AbortSignal.timeout(12000)});if(!res.ok)throw Error('HTTP '+res.status);return res.json()}
async function load(){
  if(loading)return;
  loading=true;$('refresh').disabled=true;
  try{
    let best=data,source='previously loaded data',verified=false;
    function consider(candidate,label){
      if(!validSnapshot(candidate))return;
      if(!best||freshness(candidate)>=freshness(best)){best=candidate;source=label;}
    }
    try{const saved=JSON.parse(localStorage.getItem(snapshotKey)||'null');if(!best)consider(saved,'saved browser snapshot')}catch(e){}
    // Resolve the current branch to an immutable commit, bypassing stale branch CDN content.
    try{
      const branch=await getJSON(apiBranch+'?t='+Date.now());
      const sha=branch?.commit?.sha;
      if(!/^[0-9a-f]{40}$/i.test(sha||''))throw Error('Invalid branch SHA');
      const latest=await getJSON(rawBase+sha+'/docs/dashboard-data.json');
      if(!validSnapshot(latest))throw Error('Invalid snapshot');
      consider(latest,'verified GitHub data');verified=freshness(latest)===freshness(best);
    }catch(e){
      try{consider(await getJSON(raw+'?t='+Date.now()),'branch snapshot')}catch(e){}
    }
    if(!best){try{consider(await getJSON('dashboard-data.json?t='+Date.now()),'bundled fallback')}catch(e){}}
    if(!best)throw Error('No valid snapshot');
    data=best;try{localStorage.setItem(snapshotKey,JSON.stringify(data))}catch(e){}
    render();
    const age=Math.max(0,Math.floor((Date.now()-freshness(data))/60000));
    $('status').textContent+=' · '+source+' · '+age+' min old'+(!verified?' · Latest branch verification unavailable; displayed counts may lag.':'')+(age>60?' · Snapshot delayed; check GitHub Actions.':'');
  }catch(e){$('status').textContent='Unable to load dashboard snapshot. '+(data?'Keeping previously loaded data.':'Try Refresh data again.')}
  finally{loading=false;$('refresh').disabled=false}
}
for(const b of document.querySelectorAll('[data-mode]'))b.onclick=()=>{mode=b.dataset.mode;document.querySelectorAll('[data-mode]').forEach(x=>x.classList.toggle('active',x===b));page=0;renderFilters();renderTopics();renderRows()};
for(const b of document.querySelectorAll('[data-activity]'))b.onclick=()=>{activity=b.dataset.activity;document.querySelectorAll('[data-activity]').forEach(x=>x.classList.toggle('active',x===b));renderCalendar()};
for(const id of ['search','ratingFilter','tagFilter','sort'])$(id).addEventListener(id==='search'?'input':'change',()=>{page=0;renderRows()});
$('prev').onclick=()=>{page--;renderRows()};$('next').onclick=()=>{page++;renderRows()};$('refresh').onclick=load;
$('export').onclick=()=>{const csv=v=>'"'+String(v??'').replace(/^[=+\-@\t\r]/,"'$&").replaceAll('"','""')+'"';const rows=[['Problem','ID','Rating','Tags','Date','Source'],...filtered.map(p=>[p.name,p.id,p.rating,p.tags.join('; '),p.date,sourceURL(p)])].map(r=>r.map(csv).join(',')).join('\n');const u=URL.createObjectURL(new Blob([rows],{type:'text/csv;charset=utf-8'}));const a=element('a');a.href=u;a.download='hikmarith-'+mode+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
window.addEventListener('resize',()=>{if(data)drawChart()});load();setInterval(()=>{if(!document.hidden)load()},60000);

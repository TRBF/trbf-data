// Generic data explorer. Config comes from window.TABLE (written by build.py from dataset.json).
(function(){
const C=window.TABLE, $=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const usd=n=>n>=1e9?'$'+(n/1e9).toFixed(n%1e9?1:0)+'B':n>=1e6?'$'+(n/1e6).toFixed(n>=1e7||n%1e6===0?0:1)+'M':'$'+Math.round(n/1e3)+'K';
let D=[],key=C.sort.key,dir=C.sort.dir==='desc'?-1:1,page=0;
function cell(c,x){
  const v=x[c.key];let h;
  if(v===''||v==null)h='<span style="opacity:.35">–</span>';
  else if(c.type==='usd')h=usd(v);
  else if(c.type==='int')h=Number(v).toLocaleString('en');
  else if(c.type==='flag')h=v===1?(c.yes||'yes'):(c.no||'no');
  else if(c.type==='tag')h='<span class="tag">'+esc(c.map&&c.map[v]||v)+'</span>';
  else h=esc(v);
  if(c.link&&x[c.link]){const u=String(x[c.link]).split('; ')[0];if(/^https?:\/\//.test(u))h='<a href="'+esc(u)+'" target="_blank" rel="noopener">'+h+'</a>';}
  if(c.sub&&x[c.sub]){let s=String(x[c.sub]);if(s.length>140)s=s.slice(0,137)+'…';h+='<span class="s">'+esc(s)+'</span>';}
  const cls=['usd','int','date','code'].includes(c.type)?(c.type==='date'||c.type==='code'?'num':'r'):'';
  return '<td'+(cls?' class="'+cls+'"':'')+'>'+h+'</td>';
}
function render(){
  const q=$('q').value.toLowerCase().trim(),f=C.filter?$('f').value:'';
  let r=D.filter(x=>(!f||String(x[C.filter.key])===f)&&(!q||x._s.includes(q)));
  r.sort((a,b)=>{let va=a[key],vb=b[key];if(va===''||va==null)return 1;if(vb===''||vb==null)return -1;return (va>vb?1:va<vb?-1:0)*dir});
  const n=C.page||100,pages=Math.max(1,Math.ceil(r.length/n));if(page>=pages)page=0;
  $('count').textContent=r.length.toLocaleString('en')+' of '+D.length.toLocaleString('en')+' rows';
  $('tb').innerHTML=r.slice(page*n,page*n+n).map(x=>'<tr>'+C.columns.map(c=>cell(c,x)).join('')+'</tr>').join('');
  $('pg').textContent='Page '+(page+1)+' of '+pages;$('prev').disabled=page===0;$('next').disabled=page>=pages-1;
  document.querySelectorAll('th[data-k]').forEach(th=>{th.classList.toggle('on',th.dataset.k===key);th.classList.toggle('desc',th.dataset.k===key&&dir<0)});
}
document.querySelectorAll('th[data-k]').forEach(th=>th.onclick=()=>{const k=th.dataset.k;if(key===k)dir=-dir;else{key=k;dir=th.classList.contains('r')?-1:1}page=0;render()});
$('q').oninput=()=>{page=0;render()};if(C.filter)$('f').onchange=()=>{page=0;render()};
$('prev').onclick=()=>{page--;render()};$('next').onclick=()=>{page++;render();};
fetch('data.json').then(r=>r.json()).then(d=>{D=d;D.forEach(x=>{x._s=C.search.map(k=>x[k]).join(' ').toLowerCase()});
  if(C.filter){const m={};D.forEach(x=>{const v=x[C.filter.key];if(v!=='')m[v]=(m[v]||0)+1});
    $('f').innerHTML='<option value="">'+esc(C.filter.all)+'</option>'+Object.entries(m).sort((a,b)=>b[1]-a[1]).map(([v,c])=>'<option value="'+esc(v)+'">'+esc(C.filter.names&&C.filter.names[v]||v)+' ('+c+')</option>').join('');}
  render()}).catch(()=>{$('count').textContent='Could not load data.json'});
})();

/* Data is generated alongside the HTML. A list is shared by the three languages.
   The key is the full category/model pair, never just a gallery number or SKU. */
(function () {
  "use strict";
  const own = (obj, k) => Object.prototype.hasOwnProperty.call(obj, k);
  const units = ["pieces", "metres", "area"];
  const clean = text => String(text).normalize("NFD").toLowerCase()
    .replace(/[\u0300-\u036f]/g,"").replace(/[^\p{L}\p{N}]+/gu," ").trim();
  function quantity(value, unit) {
    const n = Number(String(value).trim().replace(",","."));
    if (!Number.isFinite(n) || n <= 0) return 1;
    return Math.max(unit==="pieces"?1:0.01, Math.min(99999, unit==="pieces"?Math.round(n):Math.round(n*100)/100));
  }
  function unpack(raw, items) {
    const list = new Map();
    try {
      const lines = JSON.parse(raw || "[]");
      if (Array.isArray(lines)) for(const entry of lines) {
        if (!entry || typeof entry.id!=="string" || !own(items,entry.id)) continue;
        const unit = units.includes(entry.unit) ? entry.unit : "pieces";
        list.set(entry.id,{id:entry.id,unit,qty:quantity(entry.qty,unit)});
      }
    } catch { /* Inaccessible or damaged storage leaves an empty list. */ }
    return list;
  }
  function match(data, query, order="standard", group="") {
    const q=clean(query);
    const parts = q.split(" ").filter(Boolean);
    const skuOnly=parts.some(t=>["code","код","კოდი","sku"].includes(t));
    const exactGroup=Object.keys(data.categories).find(c=>clean(data.categories[c].name)===q);
    const scored = [];
    for (const [id,p] of Object.entries(data.items)) {
      if((group && p.category!==group)||(exactGroup && p.category!==exactGroup))continue;
      const c=data.categories[p.category];
      const matchName=clean(p.name+" "+c.name);
      const other=clean(c.tags+" "+p.design+" "+id+" eps "+data.words.code+" "+data.words.model+" "+data.words.skulabel+" code код კოდი sku");
      let score=0;
      for (const part of parts) {
        if (/^\d+$/.test(part)) {
          const key=String(Number(part));
          if (p.code===key)score+=80;
          else if (!skuOnly && p.num===key)score+=60;
          else if (!skuOnly && matchName.split(" ").includes(key))score+=15;
          else if (!skuOnly && p.code.startsWith(key))score+=2;
          else {score=-1;break;}
        } else if(matchName.includes(part))score+=12;
        else if(other.includes(part))score+=2;
        else {score=-1;break;}
      }
      if(score>=0)scored.push({id,score,code:Number(p.code||p.num)});
    }
    scored.sort((a,b)=>order==="asc"?a.code-b.code:order==="desc"?b.code-a.code:b.score-a.score);
    return scored.map(v=>v.id);
  }
  function compose(data, list, note) {
    const words=data.words;
    const n = new Intl.NumberFormat(data.lang,{maximumFractionDigits:2,useGrouping:false});
    const lines = [...list.values()].map(({id,qty,unit})=>{
      const p = data.items[id];
      const code=p.code?' ('+words.code+' '+p.code+')':'';
      const unitName=(data.lang==='en' && unit==='pieces' && qty===1)?'pc':words[unit];
      return p.name+code+' × '+n.format(qty)+' '+unitName+(p.shared?'\n'+data.base+'/'+data.lang+'/products/'+id+'/':'');
    });
    return [words.hello,...lines,note.trim()].filter(Boolean).join("\n");
  }
  function links(data, text) {
    const body=encodeURIComponent(text);
    const email='mailto:'+data.email+'?subject='+encodeURIComponent(data.words.subject)+'&body=';
    const whats=data.wa+'?text=';
    const long=body.length+Math.max(email.length,whats.length)>1900;
    return {long,whats:long?data.wa:whats+body,email:long?email:email+body};
  }
  if(typeof document==="undefined"){
    if(typeof module!=="undefined")module.exports={clean,quantity,unpack,match,compose,links};
    return;
  }

  const data=window.ShopData, {lang,items,words:s}=data;
  const $=(key,el=document)=>el.querySelector(key);
  const $$=(key,el=document)=>Array.from(el.querySelectorAll(key));
  const element=(tag,cls="",text="")=>{
    const node=document.createElement(tag);
    if(cls)node.className=cls;
    if(text)node.textContent=text;
    return node;
  };
  const quote=$("#request"),photo=$("#photo"),toast=$(".toast"),note=$("#note");
  const menu=$(".catalogue-menu"),language=$(".language"),form=$(".search"),search=$("input",form),suggestions=$("#suggestions");
  const key="thermoplast.quote.v1";
  let storage=true, list=new Map(),timer;
  const noteKey=key+".draft";
  try {note.value=sessionStorage.getItem(noteKey)||"";}catch{}
  function restore() {
    try {list=unpack(localStorage.getItem(key),items);}
    catch {storage=false;}
  }
  restore();
  function persist(){
    try {localStorage.setItem(key,JSON.stringify([...list.values()]));}
    catch{storage=false;}
    reflect();
  }
  function reflect(){
    $$("[data-count]").forEach(el=>el.textContent=list.size);
    $$(".add[data-add]").forEach(el=>{
      const exists=list.has(el.dataset.add);
      el.classList.toggle("chosen",exists);
      $("span",el).textContent=exists?s.added:s.add;
      el.setAttribute("aria-label",(exists?s.edit:s.add)+" · "+items[el.dataset.add].name);
      const path=$("path",el);
      if(path)path.setAttribute("d",exists?"m4 12 5 5L20 6":"M5 12h14M12 5v14");
    });
    $(".privacy").textContent=storage?s.private:s.memory;
  }
  function closeMenus(){
    menu.open=false;
    language.open=false;
    hideResults();
  }
  function modal(node){
    closeMenus();
    toast.hidden=true;
    if(!node.open)node.showModal();
  }
  function notify(){
    clearTimeout(timer);
    toast.hidden=false;
    timer=setTimeout(()=>toast.hidden=true,4000);
  }
  function draft(){
    const text=compose(data,list,note.value);
    const result=links(data,text);
    $("#send-wa").href=result.whats;
    $("#send-email").href=result.email;
    $("#draft-info").textContent=result.long?s.long:s.draft;
    $("#copy-text").value=text;
    $("#copy-text").hidden=!result.long;
    $("#copy-request span").textContent=s.copy;
  }
  function itemLink(id){
    const a=element("a");
    a.href="/"+lang+"/products/"+id+"/";
    return a;
  }
  function image(id){
    const img=element("img");
    img.src=items[id].image;
    img.alt="";
    return img;
  }
  function tool(text,title,fn) {
    const btn=element("button","icon-btn",text);
    btn.type="button";
    btn.setAttribute("aria-label",title);
    btn.addEventListener("click",fn);
    return btn;
  }
  function draw(){
    const box=$("#quote-lines");
    box.replaceChildren();
    $(".quote-tip").hidden=!list.size;
    if(!list.size)box.append(element("p","",s.empty));
    list.forEach(entry=>{
      const {id}=entry, product=items[id];
      const row=element("article","quote-line"), content=element("div");
      const link=itemLink(id);
      link.append(element("strong","",product.name));
      content.append(link);
      if(product.code)content.append(element("small","",s.skulabel+" "+product.code));
      const controls=element("div","qty"),count=element("div","counter");
      const input=element("input");
      input.type="text";
      input.inputMode="decimal";
      input.maxLength=8;
      input.value=entry.qty;
      input.setAttribute("aria-label",s.quantity+" · "+product.name);
      function set(n){
        entry.qty=quantity(n,entry.unit);
        input.value=entry.qty;
        persist();draft();
      }
      input.addEventListener("change",()=>set(input.value));
      input.addEventListener("keydown",event=>{
        if(event.key==="Enter"){event.preventDefault();input.blur();}
      });
      const minus=tool("−",s.minus,()=>set(Math.max(entry.unit==="pieces"?1:0.01,entry.qty-1)));
      const plus=tool("+",s.plus,()=>set(entry.qty+1));
      count.append(minus,input,plus);
      const group=element("div","unit"),select=element("select");
      select.setAttribute("aria-label",s.unit+" · "+product.name);
      units.forEach(u=>select.add(new Option(s[u],u,false,u===entry.unit)));
      select.onchange=()=>{entry.unit=select.value;set(entry.qty);};
      group.append(select,$(".language .i-down").cloneNode(true));
      controls.append(count,group);content.append(controls);
      const remove=tool("",s.remove+" · "+product.name,()=>{
        list.delete(id);persist();draw();
        const next=$(".quote-line>.icon-btn")||$(".shop-link");
        next.focus();
      });
      remove.append($("[data-close] .ic").cloneNode(true));
      row.append(image(id),content,remove);box.append(row);
    });
    draft();
  }
  function showList(){
    draw();modal(quote);quote.scrollTop=0;
  }
  note.addEventListener("input",()=>{
    try{sessionStorage.setItem(noteKey,note.value);}catch{}
    draft();
  });
  $("#copy-request").onclick=async()=>{
    const text=$("#copy-text");
    try{
      await navigator.clipboard.writeText(text.value);
      $("#copy-request span").textContent=s.copied;
    }catch{ text.hidden=false;text.focus();text.select(); }
  };
  $$("[data-direct]").forEach(a=>{
    const id=a.dataset.direct;
    const p=items[id];
    const product=p.name+(p.code?" ("+s.code+" "+p.code+")":"");
    a.href=links(data,[s.hello,product,data.base+"/"+lang+"/products/"+id+"/"].join("\n")).whats;
  });

  let active=-1;
  function hideResults(){
    suggestions.hidden=true;
    search.setAttribute("aria-expanded","false");
    search.removeAttribute("aria-activedescendant");
    active=-1;
  }
  function showResults(){
    const value=search.value.trim();
    if(!value){hideResults();return;}
    hideResults();suggestions.replaceChildren();
    const ids=match(data,value);
    for(const [idx,id] of ids.slice(0,5).entries()){
      const row=itemLink(id), p=items[id], text=element("span","",p.name);
      row.className="suggestion";row.id="suggest-"+idx;
      text.append(element("small","",p.code?s.skulabel+" "+p.code:data.categories[p.category].name));
      row.append(image(id),text);
      suggestions.append(row);
    }
    if(!ids.length)suggestions.append(element("p","",s.none));
    const all=element("a","textlink",ids.length?s.allResults+" ("+ids.length+")":s.all);
    all.href="/"+lang+"/products/"+(ids.length?"?q="+encodeURIComponent(value):"");
    suggestions.append(all);
    suggestions.hidden=false;
    search.setAttribute("aria-expanded","true");
  }
  search.addEventListener("focus",()=>{menu.open=false;language.open=false;showResults();});
  search.addEventListener("input",showResults);
  search.addEventListener("keydown",ev=>{
    const matches=$$(".suggestion",suggestions);
    if(suggestions.hidden || !matches.length)return;
    if(ev.key==="ArrowDown"||ev.key==="ArrowUp"){
      ev.preventDefault();
      active=(active+(ev.key==="ArrowDown"?1:active===-1?0:-1)+matches.length)%matches.length;
      matches.forEach((r,i)=>r.classList.toggle("active",active===i));
      search.setAttribute("aria-activedescendant",matches[active].id);
      matches[active].scrollIntoView({block:"nearest"});
    }
    if(ev.key==="Enter"&&active!==-1){ev.preventDefault();matches[active].click();}
  });
  form.addEventListener("focusout",ev=>{
    if(ev.relatedTarget&&!form.contains(ev.relatedTarget))hideResults();
  });
  for(const [a,b] of [[menu,language],[language,menu]])a.addEventListener("toggle",()=>{
    if(a.open){b.open=false;hideResults();}
  });
  document.addEventListener("keydown",ev=>{
    if(ev.key==="Escape"){closeMenus();toast.hidden=true;}
    if(ev.key==="/"&&!ev.ctrlKey&&!ev.metaKey&&!ev.altKey&&!$("dialog[open]")&&!ev.target.matches("textarea,input,select,[contenteditable]")){
      ev.preventDefault();search.focus();
    }
  });
  document.addEventListener("click",event=>{
    const el=event.target;
    if(!menu.contains(el))menu.open=false;
    if(!language.contains(el))language.open=false;
    if(!form.contains(el))hideResults();
    if(el.closest("[data-quote]"))showList();
    if(el.closest("[data-close]")){
      const modal=el.closest("dialog");
      if(modal)modal.close();else toast.hidden=true;
    }
    const button=el.closest("[data-add]");
    if(button){
      const id=button.dataset.add;
      if(list.has(id))showList();
      else{
        list.set(id,{id,qty:1,unit:"pieces"});
        persist();
        if(button.closest(".buy")||!storage)showList();else notify();
      }
    }
    const view=el.closest("[data-photo]");
    if(view){
      event.preventDefault();
      const main=$(".main-photo");
      main.href=view.href;$("img",main).alt=$("img",view).alt;$("img",main).src=view.href;
      $$("[data-photo]").forEach(a=>a.setAttribute("aria-pressed",String(a===view)));
    }
    const zoom=el.closest("[data-zoom]");
    if(zoom){
      event.preventDefault();
      const img=$("img",photo);
      img.src=zoom.href;
      img.alt=$("img",zoom).alt;
      modal(photo);
    }
    if(el.matches("dialog")){
      const r=el.getBoundingClientRect();
      if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)el.close();
    }
  });
  function catalogue(){
    const root=$(".listing");
    if(!root)return;
    const groups=$(".filters details");
    const compact=matchMedia("(max-width:920px)");
    groups.open=!compact.matches;
    compact.addEventListener?.("change",()=>groups.open=!compact.matches);
    const params=new URLSearchParams(location.search);
    const query=(params.get("q")||"").slice(0,100).trim();
    const group=root.dataset.group;
    const grid=$("#items .product-grid"),sort=$("#sort"),more=$("#more-items");
    const cards=new Map($$("[data-item]",grid).map(el=>[el.dataset.item,el]));
    const originals=$(".originals"),refs=originals?$$("a",originals):[];
    const refMap=new Map(refs.map(a=>[a.getAttribute("href").split("/products/")[1].slice(0,-1),a]));
    let limit=group?Infinity:24;
    let total=0;
    if(query){
      search.value=query;
      $("#search-tag").hidden=false;
      $("#search-tag span").textContent=s.results+" · "+query;
      $$("[data-language]").forEach(a=>a.search="?q="+encodeURIComponent(query));
    }
    function update(){
      const ids=match(data,query,sort.value,group);
      total=ids.length;
      let shown=0;
      const visible=ids.filter(id=>cards.has(id)).slice(0,limit);
      grid.replaceChildren(...visible.map(id=>cards.get(id)));
      shown+=visible.length;
      if(originals){
        const current=ids.filter(id=>refMap.has(id));
        $("div",originals).replaceChildren(...current.map(id=>refMap.get(id)));
        originals.hidden=!current.length;
        shown+=current.length;
      }
      $("#match-count").textContent=s.matches+" ("+total+")";
      $(".empty-results").hidden=total>0;
      more.hidden=shown>=total;
      more.textContent=s.next+" ("+(total-shown)+")";
      reflect();
    }
    sort.onchange=()=>{limit=group?Infinity:24;update();};
    more.onclick=()=>{
      const pos=grid.children.length;
      limit+=24;update();
      grid.children[pos]?.querySelector("a").focus({preventScroll:true});
    };
    update();
  }
  window.addEventListener("storage",ev=>{
    if(ev.key===key||ev.key===null){restore();reflect();if(quote.open)draw();}
  });
  window.addEventListener("pageshow",e=>{
    if(e.persisted&&storage){
      restore();reflect();
      try {note.value=sessionStorage.getItem(noteKey)||"";}catch{}
      if(quote.open)draw();
    }
  });
  catalogue();reflect();
})();

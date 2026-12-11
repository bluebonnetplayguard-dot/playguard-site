/* Bluebonnet PlayGuard site script. No libraries. Every effect is optional:
   the page reads fully without JavaScript, and motion is skipped when the
   visitor's device asks for reduced motion. */
(function(){
  "use strict";
  var d=document, w=window;
  var reduce = w.matchMedia && w.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function $(s,c){return (c||d).querySelector(s)}
  function $$(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))}
  function track(name,data){ // conversion events; picked up by Google Analytics 4 or Tag Manager if added later
    try{(w.dataLayer=w.dataLayer||[]).push(Object.assign({event:name},data||{})); if(typeof w.gtag==="function"){w.gtag("event",name,data||{})}}catch(e){}
  }

  /* Header shadow and mobile call bar */
  var hdr=$(".hdr"), mcta=$(".mobile-cta");
  function onScroll(){var y=w.scrollY||0; if(hdr)hdr.classList.toggle("scrolled",y>8); if(mcta)mcta.classList.toggle("show",y>520)}
  w.addEventListener("scroll",onScroll,{passive:true}); onScroll();

  /* Mega menus */
  $$(".nav button.top").forEach(function(b){
    var menu=d.getElementById(b.getAttribute("aria-controls")); if(!menu)return;
    var li=b.parentNode, t;
    function open(){closeAll(b);b.setAttribute("aria-expanded","true");menu.classList.add("open")}
    function close(){b.setAttribute("aria-expanded","false");menu.classList.remove("open")}
    b.addEventListener("click",function(){b.getAttribute("aria-expanded")==="true"?close():open()});
    li.addEventListener("mouseenter",function(){if(w.matchMedia("(hover:hover)").matches){clearTimeout(t);open()}});
    li.addEventListener("mouseleave",function(){if(w.matchMedia("(hover:hover)").matches){t=setTimeout(close,180)}});
    li.addEventListener("keydown",function(e){if(e.key==="Escape"){close();b.focus()}});
    li.addEventListener("focusout",function(e){if(!li.contains(e.relatedTarget))close()});
  });
  function closeAll(except){$$(".nav button.top").forEach(function(o){if(o!==except){o.setAttribute("aria-expanded","false");var m=d.getElementById(o.getAttribute("aria-controls"));m&&m.classList.remove("open")}})}
  d.addEventListener("click",function(e){if(!e.target.closest(".nav li"))closeAll()});

  /* Mobile drawer */
  var drawer=$("#drawer"), burger=$(".burger");
  if(drawer&&burger){
    var closeBtn=$(".drawer-close",drawer);
    function openD(){drawer.classList.add("open");drawer.removeAttribute("inert");burger.setAttribute("aria-expanded","true");d.body.style.overflow="hidden";setTimeout(function(){closeBtn&&closeBtn.focus()},50)}
    function closeD(){drawer.classList.remove("open");drawer.setAttribute("inert","");burger.setAttribute("aria-expanded","false");d.body.style.overflow="";burger.focus()}
    burger.addEventListener("click",openD); closeBtn&&closeBtn.addEventListener("click",closeD);
    drawer.addEventListener("click",function(e){if(e.target===drawer)closeD()});
    d.addEventListener("keydown",function(e){if(e.key==="Escape"&&drawer.classList.contains("open"))closeD()});
  }

  /* Reveal on scroll, timeline, counters, map line */
  var io = ("IntersectionObserver" in w) ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if(!e.isIntersecting)return; var el=e.target; el.classList.add("in"); io.unobserve(el);
      if(el.hasAttribute("data-count"))countUp(el);
    });
  },{rootMargin:"0px 0px -10% 0px",threshold:.12}) : null;
  $$("[data-reveal],.process,.map-stage,[data-count]").forEach(function(el){ if(io&&!reduce) io.observe(el); else {el.classList.add("in"); if(el.hasAttribute("data-count"))el.textContent=el.getAttribute("data-count")} });
  function countUp(el){
    var end=parseFloat(el.getAttribute("data-count")), fmt=el.getAttribute("data-format")||"", start=null, dur=1600;
    function step(ts){ if(!start)start=ts; var p=Math.min((ts-start)/dur,1), v=end*(1-Math.pow(1-p,3));
      el.textContent = fmt==="comma" ? Math.round(v).toLocaleString("en-US") : (end%1? v.toFixed(1): Math.round(v));
      if(p<1)requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }

  /* Draw-in lengths for blueprint art */
  if(!reduce){$$(".draw").forEach(function(svg){ $$("path,line,rect,circle,polyline,ellipse",svg).forEach(function(p){ try{var L=Math.ceil(p.getTotalLength())+2; p.style.setProperty("--len",L)}catch(e){} }) })}

  /* Tabs (service selector) */
  $$("[role=tablist]").forEach(function(list){
    var tabs=$$("[role=tab]",list);
    function sel(t,focus){tabs.forEach(function(o){var on=o===t;o.setAttribute("aria-selected",on);o.tabIndex=on?0:-1;var p=d.getElementById(o.getAttribute("aria-controls"));if(p)p.hidden=!on});if(focus)t.focus();track("service_tab",{tab:t.id})}
    tabs.forEach(function(t,i){t.addEventListener("click",function(){sel(t)});t.addEventListener("keydown",function(e){var k=e.key,n=null;if(k==="ArrowDown"||k==="ArrowRight")n=tabs[(i+1)%tabs.length];if(k==="ArrowUp"||k==="ArrowLeft")n=tabs[(i-1+tabs.length)%tabs.length];if(n){e.preventDefault();sel(n,true)}})});
  });

  /* Interactive safety diagram */
  var dg=$("[data-diagram]");
  if(dg){
    var data={}; try{data=JSON.parse($("#diagram-data").textContent)}catch(e){}
    var info=$(".diagram-info",dg), svg=$("svg",dg);
    function show(key){ var it=data[key]; if(!it||!info)return;
      $$(".hot",dg).forEach(function(h){h.classList.toggle("active",h.getAttribute("data-key")===key);h.setAttribute("aria-pressed",h.getAttribute("data-key")===key)});
      $$(".diagram-chips button",dg).forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-key")===key)});
      if(it.view)setView(it.view);
      info.innerHTML='<span class="tag">'+it.tag+'</span><h3>'+it.title+'</h3><p>'+it.body+'</p><ul class="facts">'+it.facts.map(function(f){return '<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span>'+f+'</span></li>'}).join("")+'</ul><p class="src">'+it.src+'</p>';
      track("diagram_select",{part:key});
    }
    function setView(v){svg.classList.toggle("view-section",v==="section");svg.classList.toggle("view-plan",v!=="section");$$(".diagram-toggle button",dg).forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-view")===v)})}
    $$(".hot",dg).forEach(function(h){h.addEventListener("click",function(){show(h.getAttribute("data-key"))});h.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();show(h.getAttribute("data-key"))}})});
    $$(".diagram-chips button",dg).forEach(function(b){b.addEventListener("click",function(){show(b.getAttribute("data-key"))})});
    $$(".diagram-toggle button",dg).forEach(function(b){b.addEventListener("click",function(){setView(b.getAttribute("data-view"))})});
    setView("plan");
  }

  /* Owner pledge: words light up as it scrolls into view */
  var pq=$(".pledge blockquote");
  if(pq){ var words=$$(".w",pq);
    if(reduce||!("IntersectionObserver" in w)){words.forEach(function(x){x.classList.add("on")})}
    else{ var fired=false; new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!fired){fired=true;words.forEach(function(x,i){setTimeout(function(){x.classList.add("on")},i*70)})}})},{threshold:.4}).observe(pq) }
  }

  /* Before/after slider */
  $$(".compare").forEach(function(c){var r=$("input",c);function set(){c.style.setProperty("--pos",r.value+"%")}r.addEventListener("input",set);set()});

  /* Lightbox */
  var lb=$("#lightbox");
  if(lb&&lb.showModal){
    $$("[data-zoom]").forEach(function(b){b.addEventListener("click",function(){$("img",lb).src=b.getAttribute("data-zoom");$("img",lb).alt=b.getAttribute("data-alt")||"";$("p",lb).textContent=b.getAttribute("data-alt")||"";lb.showModal()})});
    $("button",lb).addEventListener("click",function(){lb.close()});
    lb.addEventListener("click",function(e){if(e.target===lb)lb.close()});
  }

  /* Service area map: tooltips and ZIP check */
  var ms=$(".map-stage");
  if(ms){ var tip=$(".map-tip",ms);
    $$(".cty",ms).forEach(function(p){p.addEventListener("mousemove",function(e){var r=ms.getBoundingClientRect();tip.textContent=p.getAttribute("data-name");tip.style.left=(e.clientX-r.left+12)+"px";tip.style.top=(e.clientY-r.top-30)+"px";tip.style.opacity=1});p.addEventListener("mouseleave",function(){tip.style.opacity=0})});
  }
  var zf=$("#zip-form");
  if(zf){ var zdata={}; try{zdata=JSON.parse($("#zip-data").textContent)}catch(e){}
    var out=$("#zip-result");
    zf.addEventListener("submit",function(e){ e.preventDefault(); var z=(zf.zip.value||"").replace(/\D/g,"").slice(0,5);
      $$(".map-stage .cty.hl").forEach(function(p){p.classList.remove("hl")});
      if(z.length!==5){out.className="zip-result show no";out.innerHTML="<b>Please enter a 5-digit ZIP code.</b>";return}
      var r=zipLookup(z,zdata); out.className="zip-result show "+r.cls; out.innerHTML=r.html;
      if(r.fips){var p=$('.map-stage .cty[data-fips="'+r.fips+'"]');p&&p.classList.add("hl")}
      track("zip_check",{zip3:z.slice(0,3),result:r.cls});
    });
  }
  function zipLookup(z,data){
    var hit=data.zips&&data.zips[z], q='<p style="margin:8px 0 0"><a class="textlink" href="/instant-quote/?zip='+z+'">Start your quote →</a></p>';
    if(hit){var a=data.areas[hit[1]]||{}; return {cls:a.tier===1?"ok":"maybe",fips:a.fips,html:"<b>"+hit[0]+", "+a.label+"</b>"+(a.tier===1?"Yes, this is in our regular service area. Send the details and we'll confirm the date and any trip charge on your quote.":"Yes, we cover this area on scheduled trips. Send the details and we'll confirm the date and any trip charge on your quote.")+q}}
    var p3=z.slice(0,3), pre=data.prefixes&&data.prefixes[p3];
    if(pre){return {cls:"maybe",html:"<b>"+pre+"</b>This ZIP looks like it's in or near our area. We'll check the exact location and confirm on your quote."+q}}
    return {cls:"no",html:"<b>Outside our current area</b>We focus on Greater Houston, Southeast Texas and Southwest Louisiana. For commercial work, inspections and impact testing farther away, call or send the details and we'll tell you honestly whether we can help."+q}
  }

  /* Forms: validation, spam trap, then send to the form service if one is set, otherwise open the visitor's email with everything filled in */
  $$("form[data-lead]").forEach(function(f){
    var msg=$(".form-msg",f);
    f.setAttribute("novalidate","");
    var params=new URLSearchParams(w.location.search);
    $$("[data-prefill]",f).forEach(function(i){var v=params.get(i.getAttribute("data-prefill"));if(v)i.value=v});
    f.addEventListener("submit",function(e){
      e.preventDefault(); var ok=true, first=null;
      $$("[required]",f).forEach(function(i){var bad=!i.value.trim()||(i.type==="email"&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(i.value))||(i.pattern&&i.value&&!new RegExp("^"+i.pattern+"$").test(i.value));i.setAttribute("aria-invalid",bad?"true":"false");if(bad&&!first)first=i;if(bad)ok=false});
      if(!ok){first.focus();return}
      if(f.querySelector(".hp input")&&f.querySelector(".hp input").value){return} // bot
      var fd=new FormData(f), lines=[], subj=f.getAttribute("data-subject")||"Website inquiry";
      fd.forEach(function(v,k){ if(k==="_gotcha"||k==="files"||!String(v).trim())return; lines.push(k+": "+v) });
      lines.push("Page: "+w.location.href);
      var src=(params.get("utm_source")||d.referrer||"direct"); lines.push("Came from: "+src);
      var endpoint=f.getAttribute("data-endpoint");
      track("lead_submit",{form:f.getAttribute("data-lead")});
      function mailto(){ var to=f.getAttribute("data-mailto"); var body=lines.join("\n");
        w.location.href="mailto:"+to+"?subject="+encodeURIComponent(subj+(fd.get("Name")?" from "+fd.get("Name"):""))+"&body="+encodeURIComponent(body);
        if(msg){msg.className="form-msg show ok";msg.innerHTML="<b>Almost done.</b> Your email program should open with your request filled in. Press <b>Send</b> there to reach us. If nothing opened, call <a href='tel:"+f.getAttribute("data-tel")+"'>"+f.getAttribute("data-tel-display")+"</a> or email <a href='mailto:"+to+"'>"+to+"</a>."}
      }
      if(endpoint){
        fetch(endpoint,{method:"POST",body:fd,headers:{Accept:"application/json"}}).then(function(r){
          if(!r.ok)throw 0; f.reset(); if(msg){msg.className="form-msg show ok";msg.innerHTML="<b>Thank you. Your request is in.</b> We usually reply within one business day. For anything urgent, call "+f.getAttribute("data-tel-display")+"."}
        }).catch(mailto);
      } else mailto();
    });
  });

  /* Instant quote wizard. The pricing engine can plug in with:
     window.PlayGuardQuote.register(function(answers){ return {status:"estimate"|"review", html:"..."} }) */
  var wz=$("[data-wizard]");
  if(wz){
    var panes=$$(".wiz-pane",wz), stepsUl=$$(".wiz-steps li",wz), cur=0, prev=$("[data-prev]",wz), next=$("[data-next]",wz), estimator=null;
    w.PlayGuardQuote={register:function(fn){estimator=fn},answers:function(){return Object.fromEntries(new FormData(wz))}};
    function go(i){ cur=Math.max(0,Math.min(i,panes.length-1)); panes.forEach(function(p,j){p.hidden=j!==cur});
      stepsUl.forEach(function(s,j){s.classList.toggle("on",j===cur);s.classList.toggle("done",j<cur)});
      prev.hidden=cur===0; next.hidden=cur===panes.length-1; var sub=$("[data-submit]",wz); if(sub)sub.hidden=cur!==panes.length-1;
      if(cur===panes.length-1)summary(); var h=$("h2,h3",panes[cur]); if(h){h.setAttribute("tabindex","-1");h.focus({preventScroll:true})}
      wz.scrollIntoView({behavior:reduce?"auto":"smooth",block:"start"}); }
    function valid(){var ok=true,first=null;$$("[required]",panes[cur]).forEach(function(i){var bad;if(i.type==="radio"){bad=!wz.querySelector('input[name="'+i.name+'"]:checked')}else{bad=!i.value.trim()||(i.pattern&&!new RegExp("^"+i.pattern+"$").test(i.value))}i.setAttribute("aria-invalid",bad?"true":"false");if(bad&&!first)first=i;if(bad)ok=false});if(first)first.focus();return ok}
    function summary(){ var a=w.PlayGuardQuote.answers(), box=$("#quote-estimate",wz); if(!box)return;
      var res=estimator?estimator(a):null;
      box.innerHTML = res&&res.html ? res.html : "<b>Your request will be reviewed by a person.</b> We'll confirm the price, the trip charge for your ZIP and the first open date by phone or email, usually within one business day. There's no charge for the quote.";
    }
    next.addEventListener("click",function(){if(valid())go(cur+1)});
    prev.addEventListener("click",function(){go(cur-1)});
    var zp=new URLSearchParams(w.location.search).get("zip"); if(zp&&wz.zip)wz.zip.value=zp;
    var cat=new URLSearchParams(w.location.search).get("service"); if(cat){var r=wz.querySelector('input[name="Category"][value="'+cat+'"]');if(r)r.checked=true}
    ["Brand","Model"].forEach(function(k){var v=new URLSearchParams(w.location.search).get(k.toLowerCase());if(v&&wz[k])wz[k].value=v.slice(0,120)});
    go(0);
  }
})();

// Historical Figma Plugin API construction aid; not an idempotent replay script.
const C=COMPONENTS;
const screens={},links=[],notes=[];
let screenIndex=0;
async function inst(p,key,values={},name){return instance(p,C[key],values,name);}
async function button(p,label,to,type="Primary"){const n=await inst(p,"Button/Type="+type+", State=Default",{Label:label},"Action / "+label);if(to)links.push({from:n.id,to});return n;}
async function screen(s){
 const n=box(s.id+" · "+s.title,390,12,16,"surface/base");n.resize(390,844);n.layoutSizingVertical="FIXED";n.clipsContent=true;n.x=120+(screenIndex%5)*470;n.y=120+Math.floor(screenIndex/5)*1160;screenIndex++;
 const top=box("App header",358,0,0);top.layoutMode="HORIZONTAL";top.layoutSizingVertical="HUG";await txt(top,"UFROSafe","Label","action/primary");const ctx=await txt(top,s.demo?"PROTOTIPO · EJEMPLO":"PREVENCIÓN EN CAMPUS","Caption","text/secondary");ctx.textAlignHorizontal="RIGHT";add(n,top);
 if(s.back){const b=await inst(n,"AppBar/State=Default");links.push({from:b.id,to:s.back});}
 const body=box("Contenido",358,16);add(n,body);body.layoutSizingVertical="FILL";
 if(s.step)await inst(body,"Progress/Step="+s.step);
 if(s.kicker)await txt(body,s.kicker,"Caption","status/success");
 await txt(body,s.title,s.id==="H00"?"Display":"Title");
 if(s.intro)await txt(body,s.intro,"Body","text/secondary");
 for(const block of s.blocks||[]){
  if(block.type==="text"){await txt(body,block.text,block.style||"Body",block.color||"text/primary");}
  else if(block.type==="brand"){
   const source=await figma.getNodeByIdAsync("34:16");if(source){const clone=source.clone();body.appendChild(clone);clone.name="Bandurria / existing UFROSafe asset";clone.resize(72,70);}
  }
  else if(block.type==="row"){
   const row=box("Resumen / "+block.label,358,4);await txt(row,block.label,"Caption","text/secondary");await txt(row,block.value,"Body");if(block.to)await button(row,"Cambiar "+block.label.toLowerCase(),block.to,"Text");add(body,row);
  }
  else{
   const values={Label:block.label||"",Detail:block.detail||"",Value:block.value||"",Help:block.help||""};
   const x=await inst(body,block.component,values,block.name||block.label);if(block.to)links.push({from:x.id,to:block.to});
  }
 }
 const footer=box("Acciones",358,8);add(n,footer);
 for(const a of s.actions||[])await button(footer,a.label,a.to,a.type||"Primary");
 if(s.nav){const nav=await inst(footer,"BottomNav/Active="+s.nav);for(const t of nav.children){links.push({from:t.id,to:{"Inicio":"H00","Seguimiento":"C01","Mapa":"B01"}[t.name]});}}
 screens[s.id]=n.id;
 const annotation=box("HD rationale / "+s.id,390,8,16,"surface/raised");annotation.x=n.x;annotation.y=n.y+868;
 await txt(annotation,s.id+" · Evidence & decision","Label");
 await txt(annotation,"Source: "+s.source+" · Reference Board A/C.\nNeed: "+s.need+"\nUX: "+s.law+"\nTradeoff: "+(s.tradeoff||"Stepwise clarity over information density.")+"\nHuman review: PENDING · AI-20261021T025813Z-2eb665194d6e","Caption","text/secondary");
 notes.push(annotation.id);
 return n;
}

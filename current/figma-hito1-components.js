// Execute after helpers and F configuration; not a browser or Node script.
const page=await figma.getNodeByIdAsync(F.pages["03_Foundations_Components"]);await figma.setCurrentPageAsync(page);
const components={},sets={};let gridY=120;
async function register(name,entries){
 const list=[];for(const e of entries){const c=await e.build();c.name=e.variant;list.push(c);components[name+"/"+e.variant]=c.id;}
 const s=figma.combineAsVariants(list,page);s.name="UFROSafe/"+name;s.description="Hito 1 HD. Spanish UI. UFRO blue + proposed campus accent. Human navigation and CJM inputs. Human review pending.";
 s.x=120;s.y=gridY;let x=24,y=48;for(let i=0;i<list.length;i++){if(i&&i%4===0){x=24;y+=200;}list[i].x=x;list[i].y=y;x+=398;}s.resize(1640,y+200);gridY+=s.height+80;sets[name]=s.id;
}
const buttonEntries=[];
for(const type of ["Primary","Secondary","Text"]){
 for(const state of ["Default","Pressed","Focused","Disabled","Loading"]){
  buttonEntries.push({variant:"Type="+type+", State="+state,build:async()=>{
   const c=component("",358,16,0,type==="Primary"?(state==="Pressed"?"action/secondary":"action/primary"):"surface/raised");c.resize(358,56);c.layoutSizingVertical="FIXED";c.primaryAxisAlignItems="CENTER";if(type==="Secondary")stroke(c,"action/primary");if(state==="Focused"){stroke(c,"border/focus");c.strokeWeight=3;}if(state==="Disabled")c.opacity=.48;
   const t=await txt(c,state==="Loading"?"Enviando…":"Continuar","Label",type==="Primary"?"text/inverse":"action/primary","Label");t.textAlignHorizontal="CENTER";
   const prop=c.addComponentProperty("Label","TEXT",t.characters);t.componentPropertyReferences={characters:prop};return c;
  }});
 }
}
await register("Button",buttonEntries);
for(const family of ["Choice","Location","Category","Filter"]){
 await register(family,["Default","Selected","Focused","Error"].map(state=>({variant:"State="+state,build:async()=>{
 const c=component("",358,16,8,state==="Selected"?"surface/selected":"surface/raised");stroke(c,state==="Error"?"status/error":state==="Default"?"border/default":"border/focus");if(state==="Focused")c.strokeWeight=3;
 await txt(c,state==="Selected"?"Seleccionado · Opción":"Opción","Label","text/primary","Label");await txt(c,"Descripción de la opción","Caption","text/secondary","Detail");return c;
 }})));
}
await register("Input",["Default","Focused","Error","Filled","Disabled"].map(state=>({variant:"State="+state,build:async()=>{
 const c=component("",358,16,8);stroke(c,state==="Error"?"status/error":state==="Focused"?"border/focus":"border/default");await txt(c,"Etiqueta","Label","text/primary","Label");await txt(c,state==="Filled"?"Dato de ejemplo":"Escribe aquí","Body","text/secondary","Value");if(state==="Error")await txt(c,"Revisa este campo.","Caption","status/error","Help");if(state==="Disabled")c.opacity=.48;return c;
}})));
await register("Notice",["Info","Warning","Error","Success"].map(type=>({variant:"Tone="+type,build:async()=>{
const bg={Info:"surface/info",Warning:"surface/warning",Error:"surface/critical",Success:"surface/success"}[type];const c=component("",358,16,8,bg);await txt(c,"Información","Label","text/primary","Label");await txt(c,"Detalle y siguiente paso.","Body","text/primary","Detail");return c;
}})));
await register("Evidence",["Default","Attached","Error"].map(state=>({variant:"State="+state,build:async()=>{
 const c=component("",358,16,8);stroke(c,state==="Error"?"status/error":"border/default");await txt(c,state==="Attached"?"Foto agregada · ejemplo":state==="Error"?"No se pudo agregar la foto":"Agregar foto (opcional)","Label","action/primary","Label");await txt(c,"Evita rostros, credenciales u otros datos personales.","Caption","text/secondary","Detail");return c;
}})));
await register("Progress",[1,2,3,4,5].map(step=>({variant:"Step="+step,build:async()=>{
 const c=component("",358,0,8,"surface/base");await txt(c,"REPORTE · "+step+" DE 5","Caption","action/primary","Label");const line=box("Progreso",358,0);line.layoutMode="HORIZONTAL";line.resize(358,4);line.layoutSizingVertical="FIXED";fill(line,"surface/selected");const r=figma.createRectangle();r.resize(358*step/5,4);fill(r,"action/primary");line.appendChild(r);add(c,line);return c;
}})));
await register("Status",["Received","Unavailable"].map(state=>({variant:"State="+state,build:async()=>{
 const c=component("",358,16,8,state==="Received"?"surface/success":"surface/info");await txt(c,state==="Received"?"Reporte recibido":"Sin actualización disponible","Heading","text/primary","Label");await txt(c,"Recibido no significa que el riesgo esté resuelto.","Body","text/primary","Detail");return c;
}})));
for(const name of ["TrackingCode","Empty","Loading","AppBar","IconButton","MapMarker"]){
 await register(name,[{variant:"State=Default",build:async()=>{
 const c=component("",name==="IconButton"?48:358,name==="IconButton"?8:16,8);
 if(name==="AppBar"){await txt(c,"‹  Volver","Label","action/primary","Label");c.resize(358,48);c.layoutSizingVertical="FIXED";}
 else if(name==="IconButton"){await txt(c,"‹","Heading","action/primary","Label");c.resize(48,48);c.layoutSizingVertical="FIXED";}
 else if(name==="TrackingCode"){fill(c,"surface/selected");await txt(c,"CÓDIGO DE SEGUIMIENTO","Caption","action/primary","Label");await txt(c,"UF-DEMO-24","Title","action/secondary","Value");await txt(c,"Ejemplo del prototipo","Caption","text/secondary","Detail");}
 else if(name==="MapMarker"){await txt(c,"Ubicación aproximada","Label","action/primary","Label");await txt(c,"Sin personas ni datos identificatorios","Caption","text/secondary","Detail");}
 else{await txt(c,name==="Empty"?"Sin información disponible":"Cargando…","Heading","text/primary","Label");await txt(c,name==="Empty"?"Puedes volver a intentarlo.":"Espera mientras comprobamos la información.","Body","text/secondary","Detail");}
 return c;
 }}]);
}
await register("BottomNav",["Inicio","Seguimiento","Mapa"].map(active=>({variant:"Active="+active,build:async()=>{
 const c=component("",358,0,0);c.layoutMode="HORIZONTAL";c.resize(358,64);c.layoutSizingVertical="FIXED";for(const label of ["Inicio","Seguimiento","Mapa"]){const tab=box(label,119,0,8,label===active?"surface/selected":"surface/raised");tab.resize(119,64);tab.layoutSizingVertical="FIXED";tab.primaryAxisAlignItems="CENTER";const t=await txt(tab,label,"Caption",label===active?"action/primary":"text/secondary");t.textAlignHorizontal="CENTER";c.appendChild(tab);}return c;
}})));
return {components,sets,createdNodeIds:page.findAll(()=>true).map(n=>n.id),componentCount:Object.keys(components).length};

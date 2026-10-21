// Figma Plugin API helpers. Inject F from figma-hito1-state.json before execution.
await Promise.all(["Regular","Medium","SemiBold","Bold"].map(style=>figma.loadFontAsync({family:"Montserrat",style})));
const vars={}; for(const [k,id] of Object.entries(F.tokens)) vars[k]=await figma.variables.getVariableByIdAsync(id);
const paint=k=>figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",vars[k]);
function fill(n,k){n.fills=[paint(k)];}
function stroke(n,k){n.strokes=[paint(k)];n.strokeWeight=1;}
function spacing(n,key,value){n[key]=value;if(vars["space/"+value])n.setBoundVariable(key,vars["space/"+value]);}
function box(name,w=358,gap=16,pad=0,color=null){const n=figma.createAutoLayout("VERTICAL");n.name=name;n.resize(w,1);n.layoutSizingVertical="HUG";n.layoutSizingHorizontal="FIXED";spacing(n,"itemSpacing",gap);for(const k of ["paddingTop","paddingBottom","paddingLeft","paddingRight"])spacing(n,k,pad);n.fills=[];if(color)fill(n,color);return n;}
function add(p,n){p.appendChild(n);n.layoutSizingHorizontal="FILL";return n;}
async function txt(p,text,style="Body",color="text/primary",name="Text"){const t=figma.createText();t.name=name;t.fontName={family:"Montserrat",style:"Regular"};await t.setTextStyleIdAsync(F.styles[style]);t.characters=text;t.resize(Math.max(1,p.width-p.paddingLeft-p.paddingRight),24);p.appendChild(t);t.layoutSizingHorizontal="FILL";t.textAutoResize="HEIGHT";t.layoutSizingVertical="HUG";fill(t,color);return t;}
function component(name,w=358,pad=16,gap=8,bg="surface/raised"){const c=figma.createComponent();c.name=name;c.layoutMode="VERTICAL";c.resize(w,1);c.layoutSizingVertical="HUG";c.itemSpacing=gap;for(const k of ["paddingTop","paddingBottom","paddingLeft","paddingRight"])spacing(c,k,pad);fill(c,bg);c.cornerRadius=8;c.setBoundVariable("topLeftRadius",vars["radius/8"]);c.setBoundVariable("topRightRadius",vars["radius/8"]);c.setBoundVariable("bottomLeftRadius",vars["radius/8"]);c.setBoundVariable("bottomRightRadius",vars["radius/8"]);return c;}
function descendants(n){return [n.id,...("findAll" in n?n.findAll(()=>true).map(x=>x.id):[])];}
async function instance(p,id,values={},name){const c=await figma.getNodeByIdAsync(id);const n=c.createInstance();if(name)n.name=name;add(p,n);for(const t of n.findAllWithCriteria({types:["TEXT"]})){if(values[t.name]!==undefined)t.characters=values[t.name];}return n;}

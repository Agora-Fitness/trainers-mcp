# Report template

The complete HTML page for the client report. Copy everything inside the fence below, from `<!DOCTYPE html>` to `</html>`, and fill in the two placeholders as SKILL.md step 4 says. Change nothing else.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Client report</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--ink:#16181d;--muted:#626a76;--line:#e3e6eb;--soft:#eef1f4;
--accent:#0f766e;--accent-2:#99d5cf;--good:#15803d;--ok:#b45309;--bad:#b91c1c;--info:#1d4ed8;
--good-bg:#e8f5ec;--ok-bg:#fdf3e4;--bad-bg:#fbeaea;--info-bg:#e9effd}
@media (prefers-color-scheme:dark){:root{--bg:#121418;--card:#1b1e24;--ink:#e8eaee;--muted:#9aa3ae;--line:#2c313a;--soft:#242830;
--accent:#2dd4bf;--accent-2:#1f5f59;--good:#4ade80;--ok:#fbbf24;--bad:#f87171;--info:#93b4ff;
--good-bg:#173323;--ok-bg:#3a2c12;--bad-bg:#3d1c1c;--info-bg:#1b2643}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
main{max-width:1080px;margin:0 auto;padding:28px 20px 48px}
h1{font-size:28px;line-height:1.2;margin:0 0 4px;letter-spacing:-.01em}
h2{font-size:17px;margin:0 0 14px}
h3{font-size:13px;margin:0 0 8px;color:var(--muted);text-transform:uppercase;letter-spacing:.05em;font-weight:600}
p{margin:0 0 8px}
.sub{color:var(--muted)}
.pills{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.pill{display:inline-block;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:600;background:var(--soft);color:var(--muted)}
.pill.good{background:var(--good-bg);color:var(--good)}.pill.ok{background:var(--ok-bg);color:var(--ok)}
.pill.bad{background:var(--bad-bg);color:var(--bad)}.pill.info{background:var(--info-bg);color:var(--info)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin-top:16px;break-inside:avoid}
.grid{display:grid;gap:16px}
.g2{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.g3{grid-template-columns:2fr 1fr}
@media (max-width:760px){.g3{grid-template-columns:1fr}}
.grid>.card{margin-top:0}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:16px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;border-top:3px solid var(--line)}
.tile.good{border-top-color:var(--good)}.tile.ok{border-top-color:var(--ok)}.tile.bad{border-top-color:var(--bad)}
.tile .k{font-size:12px;color:var(--muted);font-weight:600}
.tile .v{font-size:26px;font-weight:700;margin:2px 0;font-variant-numeric:tabular-nums}
.tile .s{font-size:12px;color:var(--muted)}
.read{border-left:4px solid var(--accent)}
.read .headline{font-size:18px;font-weight:650;margin-bottom:8px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-top:14px}
ul.clean{margin:0;padding-left:18px}ul.clean li{margin:3px 0}
.highlights li{margin:4px 0}
.msg{margin-top:14px;padding:12px 14px;background:var(--soft);border-radius:10px;white-space:pre-wrap}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th{text-align:left;font-size:12px;color:var(--muted);font-weight:600;padding:6px 8px;border-bottom:1px solid var(--line)}
td{padding:7px 8px;border-bottom:1px solid var(--soft);vertical-align:top}
td.n,th.n{text-align:right}
.up{color:var(--good);font-weight:600}.down{color:var(--bad);font-weight:600}
.chart{width:100%;height:auto;display:block}
.chart text{fill:var(--muted);font-size:11px}
.chart .grid-l{stroke:var(--soft)}.chart .ref{stroke:var(--ink);stroke-dasharray:4 4;opacity:.55}
.chart .b1{fill:var(--accent)}.chart .b2{fill:var(--accent-2)}.chart .b0{fill:var(--soft)}
.chart .tick{stroke:var(--ink);stroke-width:2;opacity:.7}
.chart .line{fill:none;stroke:var(--accent);stroke-width:2.5}.chart .dot{fill:var(--accent)}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin-top:8px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.meter{margin:10px 0}.meter .row{display:flex;justify-content:space-between;font-size:13px}
.bar{position:relative;height:10px;background:var(--soft);border-radius:6px;margin-top:4px;overflow:visible}
.bar>span{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:var(--accent)}
.bar>b{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--ink);opacity:.6}
.stack{display:flex;height:12px;border-radius:6px;overflow:hidden;background:var(--soft);margin:8px 0}
.stack span{height:100%}
.kv{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;font-size:13px}.kv dt{color:var(--muted)}.kv dd{margin:0}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chip{padding:2px 9px;border-radius:999px;background:var(--soft);font-size:12px}
.warn{background:var(--ok-bg);color:var(--ink);border-radius:10px;padding:10px 12px;font-size:13px;margin-top:10px}
.conv{border-left:2px solid var(--line);padding:0 0 14px 14px;margin-left:4px;position:relative}
.conv:before{content:"";position:absolute;left:-6px;top:4px;width:10px;height:10px;border-radius:50%;background:var(--accent)}
.conv .meta{font-size:12px;color:var(--muted);margin-bottom:2px}
.conv dl{margin:6px 0 0;font-size:13px}.conv dt{font-weight:600;margin-top:4px}.conv dd{margin:0 0 0 0}
.empty{color:var(--muted);font-style:italic}
footer{margin-top:28px;font-size:12px;color:var(--muted)}
footer ul{padding-left:18px}
@media print{body{background:#fff}main{padding:0}.card,.tile{border-color:#ddd}}
</style>
</head>
<body>
<main id="app"></main>
<script id="report-data" type="application/json">__REPORT_DATA__</script>
<script id="coach-notes" type="application/json">__COACH_NOTES__</script>
<script>
(function(){
"use strict";
var app=document.getElementById("app");
function readJSON(id){try{return JSON.parse(document.getElementById(id).textContent)}catch(e){return null}}
var D=readJSON("report-data"),N=readJSON("coach-notes");
if(!D||!D.client){app.innerHTML="<p class='empty'>No report data in this page.</p>";return}
var lang=(N&&N.lang)||"en";
var LABELS={
en:{overview:"Overview",read:"Coach's read",wins:"Going well",concerns:"Watch",next:"For the next check-in",draft:"Draft message to the client",
highlights:"Highlights",training:"Training",nutrition:"Nutrition",body:"Body",conv:"Conversations with the coach",profile:"Profile",
adherence:"Training adherence",gap:"Longest gap",logging:"Food logging",cal:"Calories vs target",prot:"Protein vs target",weight:"Weight change",
of:"of",planned:"planned",completed:"completed",perweek:" / week",days:"days",lastWorkout:"last workout",noWorkout:"no workouts",
weekly:"Sessions per week",doneL:"Completed",partL:"Logged, not completed",planL:"Planned",program:"Program",week:"Week",
exercises:"Strength trends",exercise:"Exercise",sessions:"Sessions",first:"First top",last:"Last top",best:"Best",change:"Change",
sessionLog:"Sessions",date:"Date",session:"Session",done:"Done",min:"Min",feeling:"Feeling",setsReps:"Sets × reps",volume:"Volume",skipped:"Skipped",
totals:"Totals",sets:"sets",reps:"reps",minutes:"min",plan:"Nutrition plan",macros:"Average on logged days",meals:"Planned meals",
mealsLogged:"logged",mealsSkipped:"skipped",mealsMissed:"left unlogged",daily:"Calories by day",weeklyCal:"Calories by week (% of target)",
eatenL:"Eaten",targetL:"Target",noLog:"No log",onTarget:"days within ±10% of calories",activities:"Other activities",
checkins:"Check-ins",weightL:"Weight",bodyFat:"Body fat",notes:"Notes",goal:"Goal",noCheckins:"No body check-ins in this period.",
noTraining:"No workouts logged in this period.",noNutrition:"No food logged in this period.",noConv:"No conversation summaries in this period.",
decisions:"Decisions",open:"Open items",constraints:"Circumstances",commitments:"Coach committed to",prefs:"Preferences",question:"Unanswered question",
age:"Age",gender:"Gender",height:"Height",level:"Level",goalP:"Primary goal",daysWk:"Training days",sessionLen:"Session length",time:"Preferred time",
equipment:"Equipment",types:"Workout types",diet:"Diet",injuries:"Injuries / limitations",patterns:"Patterns noticed",goals:"Goals",
since:"Client since",paid:"Paid through",lastChat:"Last chat",daysAgo:"days ago",dayAgo:"day ago",today:"today",never:"Never chatted with this coach",
checkinDue:"Check-in due",overdue:"Check-in overdue",cancels:"Cancels at period end",active:"Active",trialing:"Trial",lapsed:"Not active",
dataNotes:"About the data",privacy:"Contains the client's private health data. Share it only with the client or people they agreed to.",
phase:"Phase",weekShort:"wk",current:"Current",target:"Target",start:"Start",yes:"Yes",no:"No"},
es:{overview:"Resumen",read:"Lectura del entrenador",wins:"Va bien",concerns:"Vigilar",next:"Para el próximo check-in",draft:"Borrador de mensaje al cliente",
highlights:"Puntos clave",training:"Entrenamiento",nutrition:"Nutrición",body:"Cuerpo",conv:"Conversaciones con el coach",profile:"Perfil",
adherence:"Adherencia al plan",gap:"Mayor pausa",logging:"Registro de comidas",cal:"Calorías vs objetivo",prot:"Proteína vs objetivo",weight:"Cambio de peso",
of:"de",planned:"planificadas",completed:"completadas",perweek:" / semana",days:"días",lastWorkout:"último entreno",noWorkout:"sin entrenos",
weekly:"Sesiones por semana",doneL:"Completadas",partL:"Registradas, sin completar",planL:"Planificadas",program:"Programa",week:"Semana",
exercises:"Evolución de fuerza",exercise:"Ejercicio",sessions:"Sesiones",first:"Primer máx.",last:"Último máx.",best:"Mejor",change:"Cambio",
sessionLog:"Sesiones",date:"Fecha",session:"Sesión",done:"Hecha",min:"Min",feeling:"Sensación",setsReps:"Series × reps",volume:"Volumen",skipped:"Saltados",
totals:"Totales",sets:"series",reps:"reps",minutes:"min",plan:"Plan nutricional",macros:"Media en días registrados",meals:"Comidas planificadas",
mealsLogged:"registradas",mealsSkipped:"saltadas",mealsMissed:"sin registrar",daily:"Calorías por día",weeklyCal:"Calorías por semana (% del objetivo)",
eatenL:"Consumido",targetL:"Objetivo",noLog:"Sin registro",onTarget:"días a ±10% de las calorías",activities:"Otras actividades",
checkins:"Check-ins",weightL:"Peso",bodyFat:"Grasa corporal",notes:"Notas",goal:"Objetivo",noCheckins:"Sin check-ins corporales en este periodo.",
noTraining:"Sin entrenos registrados en este periodo.",noNutrition:"Sin comidas registradas en este periodo.",noConv:"Sin resúmenes de conversación en este periodo.",
decisions:"Decisiones",open:"Pendientes",constraints:"Circunstancias",commitments:"El coach se comprometió a",prefs:"Preferencias",question:"Pregunta sin responder",
age:"Edad",gender:"Género",height:"Altura",level:"Nivel",goalP:"Objetivo principal",daysWk:"Días de entreno",sessionLen:"Duración de sesión",time:"Hora preferida",
equipment:"Material",types:"Tipos de entreno",diet:"Dieta",injuries:"Lesiones / limitaciones",patterns:"Patrones detectados",goals:"Objetivos",
since:"Cliente desde",paid:"Pagado hasta",lastChat:"Última conversación",daysAgo:"días",dayAgo:"día",today:"hoy",never:"Nunca ha hablado con este coach",
checkinDue:"Check-in previsto",overdue:"Check-in atrasado",cancels:"Cancela al final del periodo",active:"Activo",trialing:"Prueba",lapsed:"No activo",
dataNotes:"Sobre los datos",privacy:"Contiene datos de salud privados del cliente. Compártelo solo con el cliente o con quien él haya autorizado.",
phase:"Fase",weekShort:"sem",current:"Actual",target:"Objetivo",start:"Inicio",yes:"Sí",no:"No"}};
var L=LABELS[lang]||LABELS.en;
function t(k){return L[k]||LABELS.en[k]||k}
document.documentElement.lang=lang;

// Escaped text only ever goes between tags, never into an attribute: the
// browser's own text escaping is enough.
var escBox=document.createElement("div");
function esc(s){escBox.textContent=s==null?"":String(s);return escBox.innerHTML}
var nf=new Intl.NumberFormat(lang,{maximumFractionDigits:1});
function num(v){return v==null||isNaN(v)?"–":nf.format(v)}
function signed(v){return v==null?"–":(v>0?"+":"")+nf.format(v)}
function d8(s){var p=String(s).slice(0,10).split("-");return new Date(Date.UTC(+p[0],+p[1]-1,+p[2]))}
var dfShort=new Intl.DateTimeFormat(lang,{day:"numeric",month:"short",timeZone:"UTC"});
var dfLong=new Intl.DateTimeFormat(lang,{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});
function ds(s){return s?dfShort.format(d8(s)):"–"}
function dl(s){return s?dfLong.format(d8(s)):"–"}
function nice(s){return String(s||"").replace(/_/g," ").replace(/^./,function(c){return c.toUpperCase()})}
function has(a){return Array.isArray(a)&&a.length>0}
function list(a,cls){return has(a)?"<ul class='clean "+(cls||"")+"'>"+a.map(function(x){return"<li>"+esc(x)+"</li>"}).join("")+"</ul>":""}
function card(title,body,cls){return"<section class='card "+(cls||"")+"'>"+(title?"<h2>"+esc(title)+"</h2>":"")+body+"</section>"}
function grade(v,good,ok){return v==null?"":v>=good?"good":v>=ok?"ok":"bad"}
function band(v){return v==null?"":(v>=90&&v<=110)?"good":(v>=80&&v<=120)?"ok":"bad"}

var C=D.client||{},P=D.period||{},Pr=D.profile||{},Tr=D.training||{},Nu=D.nutrition||{},B=D.body||{},CS=D.coach_state;
var todayISO=new Date().toISOString().slice(0,10);
var html="";

/* ---- header ---- */
var name=Pr.name||C.name||"Client";
var subBits=[esc(C.coach_name)];if(C.phase_label||C.phase)subBits.push(esc(C.phase_label||nice(C.phase)));
var pills=[];
if(C.active)pills.push("<span class='pill "+(C.subscription_status==="trialing"?"info":"good")+"'>"+t(C.subscription_status==="trialing"?"trialing":"active")+"</span>");
else pills.push("<span class='pill bad'>"+t("lapsed")+(C.subscription_status?" · "+esc(C.subscription_status):"")+"</span>");
if(C.cancels_at_period_end)pills.push("<span class='pill ok'>"+t("cancels")+(C.paid_through?" · "+ds(C.paid_through):"")+"</span>");
if(C.checkin_due)pills.push("<span class='pill "+(C.checkin_due<todayISO?"bad":"")+"'>"+t(C.checkin_due<todayISO?"overdue":"checkinDue")+" · "+ds(C.checkin_due)+"</span>");
if(C.last_active)pills.push("<span class='pill'>"+t("lastChat")+" · "+(C.days_since_active===0?t("today"):C.days_since_active!=null?C.days_since_active+" "+t(C.days_since_active===1?"dayAgo":"daysAgo"):ds(C.last_active))+"</span>");
else pills.push("<span class='pill'>"+t("never")+"</span>");
if(C.subscribed_since)pills.push("<span class='pill'>"+t("since")+" "+dl(C.subscribed_since)+"</span>");
html+="<header><h1>"+esc(name)+"</h1><div class='sub'>"+subBits.join(" · ")+"</div>"+
"<div class='sub'>"+dl(P.from)+" – "+dl(P.to)+" · "+esc(P.days)+" "+t("days")+(P.timezone?" · "+esc(P.timezone):"")+"</div>"+
"<div class='pills'>"+pills.join("")+"</div></header>";

/* ---- coach's read (written by Claude) ---- */
if(N&&(N.headline||N.summary)){
  var cols="";
  if(has(N.wins))cols+="<div><h3>"+t("wins")+"</h3>"+list(N.wins)+"</div>";
  if(has(N.concerns))cols+="<div><h3>"+t("concerns")+"</h3>"+list(N.concerns)+"</div>";
  if(has(N.next_steps))cols+="<div><h3>"+t("next")+"</h3>"+list(N.next_steps)+"</div>";
  html+=card(t("read"),(N.headline?"<div class='headline'>"+esc(N.headline)+"</div>":"")+(N.summary?"<p>"+esc(N.summary)+"</p>":"")+
    (cols?"<div class='cols'>"+cols+"</div>":"")+
    (N.message_draft?"<h3 style='margin-top:16px'>"+t("draft")+"</h3><div class='msg'>"+esc(N.message_draft)+"</div>":""),"read");
}

/* ---- tiles ---- */
var tiles=[];
function tile(k,v,s,g){tiles.push("<div class='tile "+(g||"")+"'><div class='k'>"+k+"</div><div class='v'>"+v+"</div><div class='s'>"+s+"</div></div>")}
var plannedTotal=Tr.planned_per_week?Math.round(Tr.planned_per_week*P.days/7):null;
if(Tr.adherence_pct!=null)tile(t("adherence"),Tr.adherence_pct+"%",Tr.sessions_completed+" "+t("of")+" "+plannedTotal+" "+t("planned"),grade(Tr.adherence_pct,80,50));
else tile(t("sessions"),num(Tr.sessions_completed),num(Tr.sessions_per_week)+t("perweek"),"");
tile(t("gap"),num(Tr.longest_gap_days)+" "+t("days"),Tr.last_workout?t("lastWorkout")+" "+ds(Tr.last_workout):t("noWorkout"),Tr.longest_gap_days>=10?"bad":Tr.longest_gap_days>=6?"ok":"good");
tile(t("logging"),num(Nu.logging_rate_pct)+"%",Nu.days_with_food+" "+t("of")+" "+P.days+" "+t("days"),grade(Nu.logging_rate_pct,70,40));
if(Nu.pct_of_target){
  tile(t("cal"),Nu.pct_of_target.calories+"%",num(Nu.avg_eaten.calories)+" "+t("of")+" "+num(Nu.avg_target.calories)+" kcal",band(Nu.pct_of_target.calories));
  tile(t("prot"),Nu.pct_of_target.protein+"%",num(Nu.avg_eaten.protein)+" "+t("of")+" "+num(Nu.avg_target.protein)+" g",grade(Nu.pct_of_target.protein,90,75));
}
if(B.weight_change!=null)tile(t("weight"),signed(B.weight_change)+" "+esc(B.unit||""),num(B.start_weight)+" → "+num(B.end_weight)+(B.weight_change_per_week!=null?" · "+signed(B.weight_change_per_week)+t("perweek"):""),"");
html+="<div class='tiles'>"+tiles.join("")+"</div>";

/* ---- highlights ---- */
if(has(D.highlights))html+=card(t("highlights"),list(D.highlights,"highlights"));

/* ---- charts ---- */
function bars(items,o){
  o=o||{};var W=640,H=o.h||190,l=38,r=8,tp=10,bt=24,pw=W-l-r,ph=H-tp-bt,n=items.length||1;
  var mx=o.max||0;items.forEach(function(it){var s=0;(it.parts||[]).forEach(function(p){s+=p.v||0});mx=Math.max(mx,s,it.ref||0)});
  if(o.ref)mx=Math.max(mx,o.ref);mx=mx>0?mx*1.12:1;
  var step=Math.pow(10,Math.floor(Math.log10(mx/3))),tk=[1,2,2.5,5,10].map(function(m){return m*step}).filter(function(s){return mx/s<=5})[0]||step;
  var s="<svg class='chart' viewBox='0 0 "+W+" "+H+"' role='img'>";
  for(var y=0;y<=mx;y+=tk){var yy=tp+ph-ph*y/mx;s+="<line class='grid-l' x1='"+l+"' x2='"+(W-r)+"' y1='"+yy+"' y2='"+yy+"'/><text x='"+(l-6)+"' y='"+(yy+4)+"' text-anchor='end'>"+(o.fmt?o.fmt(y):nf.format(y))+"</text>"}
  var bw=pw/n,w=Math.max(2,bw*(o.wide||.62)),every=Math.ceil(n/(o.labels||12));
  items.forEach(function(it,i){
    var x=l+i*bw+(bw-w)/2,base=tp+ph;
    if(it.empty){s+="<rect class='b0' x='"+x+"' y='"+(base-3)+"' width='"+w+"' height='3' rx='1'><title>"+esc(it.title||"")+"</title></rect>"}
    (it.parts||[]).forEach(function(p){var hh=ph*(p.v||0)/mx;if(hh>0){base-=hh;s+="<rect class='"+p.c+"' x='"+x+"' y='"+base+"' width='"+w+"' height='"+hh+"' rx='2'><title>"+esc(it.title||"")+"</title></rect>"}});
    if(it.ref){var ry=tp+ph-ph*it.ref/mx;s+="<line class='tick' x1='"+(x-1)+"' x2='"+(x+w+1)+"' y1='"+ry+"' y2='"+ry+"'/>"}
    if(i%every===0)s+="<text x='"+(l+i*bw+bw/2)+"' y='"+(H-6)+"' text-anchor='middle'>"+esc(it.label)+"</text>";
  });
  if(o.ref){var y2=tp+ph-ph*o.ref/mx;s+="<line class='ref' x1='"+l+"' x2='"+(W-r)+"' y1='"+y2+"' y2='"+y2+"'/>"}
  return s+"</svg>";
}
function legend(a){return"<div class='legend'>"+a.map(function(x){return"<span><i style='"+x[1]+"'></i>"+esc(x[0])+"</span>"}).join("")+"</div>"}
function lineChart(pts,o){
  var W=640,H=200,l=44,r=16,tp=14,bt=24,pw=W-l-r,ph=H-tp-bt;
  var xs=pts.map(function(p){return d8(p.date).getTime()}),x0=d8(o.from).getTime(),x1=d8(o.to).getTime();if(x1<=x0)x1=x0+864e5;
  var ys=pts.map(function(p){return p.y});if(o.target!=null)ys.push(o.target);
  var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys),pad=Math.max((hi-lo)*.2,1);lo-=pad;hi+=pad;
  function X(t){return l+pw*(t-x0)/(x1-x0)}function Y(v){return tp+ph-ph*(v-lo)/(hi-lo)}
  var s="<svg class='chart' viewBox='0 0 "+W+" "+H+"' role='img'>";
  for(var i=0;i<=3;i++){var v=lo+(hi-lo)*i/3,yy=Y(v);s+="<line class='grid-l' x1='"+l+"' x2='"+(W-r)+"' y1='"+yy+"' y2='"+yy+"'/><text x='"+(l-6)+"' y='"+(yy+4)+"' text-anchor='end'>"+nf.format(Math.round(v*10)/10)+"</text>"}
  if(o.target!=null){var ty=Y(o.target);s+="<line class='ref' x1='"+l+"' x2='"+(W-r)+"' y1='"+ty+"' y2='"+ty+"'/><text x='"+(W-r)+"' y='"+(ty-5)+"' text-anchor='end'>"+esc(o.targetLabel)+"</text>"}
  s+="<polyline class='line' points='"+pts.map(function(p,i){return X(xs[i])+","+Y(p.y)}).join(" ")+"'/>";
  pts.forEach(function(p,i){s+="<circle class='dot' cx='"+X(xs[i])+"' cy='"+Y(p.y)+"' r='4'><title>"+esc(dl(p.date)+": "+nf.format(p.y))+"</title></circle>"});
  [0,pts.length-1].forEach(function(i,k){if(k&&i===0)return;s+="<text x='"+X(xs[i])+"' y='"+(Y(pts[i].y)-9)+"' text-anchor='middle' style='font-weight:600'>"+nf.format(pts[i].y)+"</text>"});
  s+="<text x='"+l+"' y='"+(H-6)+"'>"+ds(o.from)+"</text><text x='"+(W-r)+"' y='"+(H-6)+"' text-anchor='end'>"+ds(o.to)+"</text>";
  return s+"</svg>";
}

/* ---- training ---- */
var tb="";
if(Tr.sessions_logged>0||Tr.program){
  if(has(Tr.weekly)&&Tr.sessions_logged>0){
    tb+="<h3>"+t("weekly")+"</h3>"+bars(Tr.weekly.map(function(w){return{label:ds(w.week_start),title:ds(w.week_start)+": "+w.completed+"/"+w.sessions,
      parts:[{v:w.completed,c:"b1"},{v:w.sessions-w.completed,c:"b2"}]}}),{ref:Tr.planned_per_week,fmt:function(v){return v%1?"":v}})+
      legend([[t("doneL"),"background:var(--accent)"],[t("partL"),"background:var(--accent-2)"]].concat(Tr.planned_per_week?[[t("planL")+" ("+Tr.planned_per_week+t("perweek")+")","border-top:2px dashed var(--ink);height:0;border-radius:0"]]:[]));
    tb+="<p class='sub' style='margin-top:10px'>"+t("totals")+": "+num(Tr.total_sets)+" "+t("sets")+" · "+num(Tr.total_reps)+" "+t("reps")+" · "+num(Tr.total_volume)+" "+esc(Tr.volume_unit||"")+" · "+num(Tr.total_minutes)+" "+t("minutes")+"</p>";
  }else tb+="<p class='empty'>"+t("noTraining")+"</p>";
  var side="";
  if(Tr.program){var pg=Tr.program;side+="<h3>"+t("program")+"</h3><p><b>"+esc(pg.name)+"</b></p><dl class='kv'>"+
    (pg.current_week?"<dt>"+t("week")+"</dt><dd>"+pg.current_week+(pg.weeks?" / "+pg.weeks:"")+"</dd>":"")+
    (pg.days_per_week?"<dt>"+t("daysWk")+"</dt><dd>"+pg.days_per_week+t("perweek")+"</dd>":"")+
    (pg.current_focus?"<dt>"+t("phase")+"</dt><dd>"+esc(pg.current_focus)+"</dd>":"")+
    (pg.difficulty?"<dt>"+t("level")+"</dt><dd>"+esc(nice(pg.difficulty))+"</dd>":"")+"</dl>"}
  if(Tr.feelings&&Object.keys(Tr.feelings).length){side+="<h3 style='margin-top:16px'>"+t("feeling")+"</h3><div class='chips'>"+
    Object.keys(Tr.feelings).sort(function(a,b){return Tr.feelings[b]-Tr.feelings[a]}).map(function(k){return"<span class='chip'>"+esc(nice(k))+" × "+Tr.feelings[k]+"</span>"}).join("")+"</div>"}
  tb=side?"<div class='grid g3'><div>"+tb+"</div><div>"+side+"</div></div>":tb;
  if(has(Tr.exercises)){tb+="<h3 style='margin-top:20px'>"+t("exercises")+"</h3><table><tr><th>"+t("exercise")+"</th><th class='n'>"+t("sessions")+"</th><th class='n'>"+t("first")+"</th><th class='n'>"+t("last")+"</th><th class='n'>"+t("best")+"</th><th class='n'>"+t("change")+"</th></tr>"+
    Tr.exercises.map(function(e){var u=e.unit?" "+esc(e.unit):"",c=e.change_pct;return"<tr><td>"+esc(e.name)+"</td><td class='n'>"+e.sessions+"</td><td class='n'>"+num(e.first_top_weight)+u+"</td><td class='n'>"+num(e.last_top_weight)+u+"</td><td class='n'>"+num(e.best_weight)+u+"</td><td class='n "+(c>0?"up":c<0?"down":"")+"'>"+(c==null?"–":signed(c)+"%")+"</td></tr>"}).join("")+"</table>"}
  if(has(Tr.sessions)){tb+="<h3 style='margin-top:20px'>"+t("sessionLog")+"</h3><div style='overflow-x:auto'><table><tr><th>"+t("date")+"</th><th>"+t("session")+"</th><th>"+t("done")+"</th><th class='n'>"+t("min")+"</th><th>"+t("feeling")+"</th><th class='n'>"+t("setsReps")+"</th><th class='n'>"+t("volume")+"</th><th>"+t("skipped")+"</th></tr>"+
    Tr.sessions.map(function(s){return"<tr><td>"+ds(s.date)+"</td><td>"+esc(s.name||"")+(s.program_week?" <span class='sub'>("+t("weekShort")+" "+s.program_week+(s.program_day?"·"+s.program_day:"")+")</span>":"")+(s.notes?"<div class='sub'>"+esc(s.notes)+"</div>":"")+"</td><td>"+(s.completed?"<span class='up'>✓</span>":"<span class='down'>✗</span>")+"</td><td class='n'>"+num(s.minutes)+"</td><td>"+esc(nice(s.feeling))+"</td><td class='n'>"+s.sets+" × "+s.reps+"</td><td class='n'>"+num(s.volume)+"</td><td>"+esc((s.skipped_exercises||[]).join(", "))+"</td></tr>"}).join("")+"</table></div>"}
}else tb="<p class='empty'>"+t("noTraining")+"</p>";
html+=card(t("training"),tb);

/* ---- nutrition ---- */
var nb="";
if(Nu.days_with_food>0||Nu.days_with_log>0){
  var left="";
  if(Nu.avg_eaten&&Nu.avg_target){left+="<h3>"+t("macros")+"</h3>"+[["calories","kcal"],["protein","g"],["carbs","g"],["fat","g"]].map(function(m){
    var e=Nu.avg_eaten[m[0]],g=Nu.avg_target[m[0]],p=Nu.pct_of_target[m[0]],w=Math.min(p,130)/130*100;
    return"<div class='meter'><div class='row'><span>"+esc(nice(m[0]))+"</span><span>"+num(e)+" / "+num(g)+" "+m[1]+" · <b>"+p+"%</b></span></div><div class='bar'><span style='width:"+w+"%'></span><b style='left:"+(100/130*100)+"%'></b></div></div>"}).join("")+
    "<p class='sub'>"+Nu.days_within_10pct_calories+" "+t("onTarget")+"</p>"}
  var mt=Nu.meals_logged+Nu.meals_skipped+Nu.meals_missed;
  if(mt>0){left+="<h3 style='margin-top:16px'>"+t("meals")+(Nu.meal_completion_pct!=null?" · "+Nu.meal_completion_pct+"%":"")+"</h3><div class='stack'><span style='width:"+(Nu.meals_logged/mt*100)+"%;background:var(--accent)'></span><span style='width:"+(Nu.meals_skipped/mt*100)+"%;background:var(--ok)'></span><span style='width:"+(Nu.meals_missed/mt*100)+"%;background:var(--bad)'></span></div>"+
    legend([[Nu.meals_logged+" "+t("mealsLogged"),"background:var(--accent)"],[Nu.meals_skipped+" "+t("mealsSkipped"),"background:var(--ok)"],[Nu.meals_missed+" "+t("mealsMissed"),"background:var(--bad)"]])}
  var right="";
  if(has(Nu.days)){
    var byDate={};Nu.days.forEach(function(d){byDate[d.date]=d});
    var items=[],t0=d8(P.from).getTime(),t1=d8(P.to).getTime();
    for(var x=t0;x<=t1;x+=864e5){var iso=new Date(x).toISOString().slice(0,10),d=byDate[iso];
      items.push(d&&d.eaten.calories>0?{label:ds(iso),title:ds(iso)+": "+num(d.eaten.calories)+" / "+num(d.target.calories)+" kcal",parts:[{v:d.eaten.calories,c:"b1"}],ref:d.target.calories}
        :{label:ds(iso),title:ds(iso)+": "+t("noLog"),empty:true,ref:d?d.target.calories:0})}
    right+="<h3>"+t("daily")+"</h3>"+bars(items,{labels:8,wide:.7})+legend([[t("eatenL"),"background:var(--accent)"],[t("targetL"),"background:var(--ink);height:2px"],[t("noLog"),"background:var(--soft)"]]);
  }else if(has(Nu.weekly)){
    right+="<h3>"+t("weeklyCal")+"</h3>"+bars(Nu.weekly.map(function(w){return{label:ds(w.week_start),title:ds(w.week_start)+": "+num(w.avg_calories)+" kcal · "+w.days_with_food+" "+t("days"),parts:[{v:w.calories_pct_of_target||0,c:"b1"}]}}),{ref:100,fmt:function(v){return v+"%"}});
  }
  nb+="<div class='grid g2'><div>"+left+"</div><div>"+right+"</div></div>";
  if(has(Nu.extra_activities))nb+="<h3 style='margin-top:16px'>"+t("activities")+"</h3><div class='chips'>"+Nu.extra_activities.map(function(a){return"<span class='chip'>"+esc(nice(a.type))+" × "+a.count+(a.minutes?" · "+a.minutes+" "+t("minutes"):"")+"</span>"}).join("")+"</div>";
}else nb="<p class='empty'>"+t("noNutrition")+"</p>";
if(Nu.plan){var pl=Nu.plan;nb+="<div class='warn' style='background:var(--soft)'><b>"+t("plan")+":</b> "+esc(pl.name)+(pl.goal?" · "+esc(nice(pl.goal)):"")+(pl.meals_per_day?" · "+pl.meals_per_day+" meals/day":"")+(pl.carb_strategy?" · "+esc(nice(pl.carb_strategy)):"")+(pl.fasting_pattern?" · "+esc(pl.fasting_pattern):"")+
  (has(pl.day_types)?"<div class='sub' style='margin-top:4px'>"+pl.day_types.map(function(d){return esc(d.label)+": "+num(d.targets.calories)+" kcal, P "+num(d.targets.protein)+" g"}).join(" · ")+"</div>":"")+"</div>"}
html+=card(t("nutrition"),nb);

/* ---- body ---- */
var bb="";
var pts=(B.checkins||[]).filter(function(c){return c.weight!=null}).map(function(c){return{date:c.date,y:c.weight}});
if(pts.length){
  var wg=(Pr.goals||[]).filter(function(g){return/weight|peso/i.test(g.description||"")&&g.target!=null&&(!g.unit||!B.unit||g.unit===B.unit)})[0];
  if(pts.length>=2)bb+=lineChart(pts,{from:P.from,to:P.to,target:wg?wg.target:null,targetLabel:wg?t("goal")+" "+nf.format(wg.target)+" "+(wg.unit||""):""});
  bb+="<table style='margin-top:10px'><tr><th>"+t("date")+"</th><th class='n'>"+t("weightL")+"</th><th class='n'>"+t("bodyFat")+"</th><th>"+t("notes")+"</th></tr>"+
    B.checkins.map(function(c){return"<tr><td>"+ds(c.date)+"</td><td class='n'>"+(c.weight!=null?num(c.weight)+" "+esc(c.unit||B.unit||""):"–")+"</td><td class='n'>"+(c.body_fat_pct!=null?num(c.body_fat_pct)+"%":"–")+"</td><td>"+esc(c.notes||"")+"</td></tr>"}).join("")+"</table>";
}else bb="<p class='empty'>"+t("noCheckins")+"</p>";
var conv="";
if(has(D.conversations)){conv=D.conversations.map(function(c){
  var parts=[["decisions",c.decisions],["open",c.open_items],["constraints",c.constraints],["commitments",c.commitments],["prefs",c.preferences]].filter(function(p){return has(p[1])});
  return"<div class='conv'><div class='meta'>"+dl(c.date)+(c.domain?" · "+esc(nice(c.domain)):"")+"</div>"+(c.summary?"<div>"+esc(c.summary)+"</div>":"")+
    (parts.length||c.unanswered_question?"<dl>"+parts.map(function(p){return"<dt>"+t(p[0])+"</dt><dd>"+list(p[1])+"</dd>"}).join("")+(c.unanswered_question?"<dt>"+t("question")+"</dt><dd>"+esc(c.unanswered_question)+"</dd>":"")+"</dl>":"")+"</div>"}).join("")
}else conv="<p class='empty'>"+t("noConv")+"</p>";
html+="<div class='grid g2' style='margin-top:16px'>"+card(t("body"),bb)+card(t("conv"),conv)+"</div>";

/* ---- profile ---- */
var kv=[["age",Pr.age],["gender",nice(Pr.gender)],["height",Pr.height],["weightL",Pr.weight],["level",nice(Pr.fitness_level)],["goalP",nice(Pr.primary_goal)],
  ["daysWk",Pr.training_days_per_week?Pr.training_days_per_week+t("perweek"):""],["sessionLen",Pr.preferred_session_minutes?Pr.preferred_session_minutes+" "+t("minutes"):""],
  ["time",nice(Pr.preferred_training_time)],["equipment",(Pr.equipment||[]).join(", ")],["types",(Pr.workout_types||[]).join(", ")],["diet",(Pr.dietary_preferences||[]).join(", ")],
  ["since",dl(Pr.member_since||C.subscribed_since)],["paid",C.paid_through?dl(C.paid_through):""]].filter(function(r){return r[1]!=null&&r[1]!==""&&r[1]!=="–"});
var pb="<dl class='kv'>"+kv.map(function(r){return"<dt>"+t(r[0])+"</dt><dd>"+esc(r[1])+"</dd>"}).join("")+"</dl>";
if(Pr.injuries_or_limitations)pb+="<div class='warn'><b>"+t("injuries")+":</b> "+esc(Pr.injuries_or_limitations)+"</div>";
if(Pr.patterns)pb+="<p class='sub' style='margin-top:10px'><b>"+t("patterns")+":</b> "+esc(Pr.patterns)+"</p>";
if(has(Pr.goals)){pb+="<h3 style='margin-top:16px'>"+t("goals")+"</h3>"+Pr.goals.map(function(g){
  var u=g.unit?" "+esc(g.unit):"",prog="";
  if(g.start!=null&&g.target!=null&&g.current!=null&&g.start!==g.target){var f=Math.max(0,Math.min(1,(g.current-g.start)/(g.target-g.start)));prog="<div class='bar'><span style='width:"+(f*100)+"%'></span></div>"}
  return"<div class='meter'><div class='row'><span>"+esc(nice(g.description))+(g.status&&g.status!=="active"?" <span class='sub'>("+esc(g.status)+")</span>":"")+"</span><span class='sub'>"+
    (g.start!=null?t("start")+" "+num(g.start)+u+" · ":"")+(g.current!=null?t("current")+" "+num(g.current)+u+" · ":"")+(g.target!=null?t("target")+" "+num(g.target)+u:"")+(g.target_date?" · "+ds(g.target_date):"")+"</span></div>"+prog+"</div>"}).join("")}
html+=card(t("profile"),pb);

/* ---- footer ---- */
html+="<footer>"+(has(D.data_notes)?"<b>"+t("dataNotes")+"</b>"+list(D.data_notes):"")+"<p>"+t("privacy")+"</p></footer>";
app.innerHTML=html;
document.title=name+" · "+dl(P.from)+" – "+dl(P.to);
})();
</script>
</body>
</html>
````

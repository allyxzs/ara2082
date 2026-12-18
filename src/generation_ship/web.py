"""Trilingual web page (EN default, PT/ES selector, localStorage)."""

PAGINA = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Generation Ship Notebook · ARA 2082</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,#38bdf833,transparent),#070b12;color:#e8eef7}
.wrap{max-width:1120px;margin:0 auto;padding:28px 18px 48px}header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(28px,5vw,46px);margin:6px 0 4px;line-height:1.05}.sub{color:#9fb2c8;margin:0;max-width:620px}
.pill{display:inline-block;border:1px solid #38bdf888;color:#38bdf8;border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700;letter-spacing:.06em}
.langs{display:flex;gap:6px;flex-wrap:wrap}.langs button{background:#101a29;color:#cbd8ea;border:1px solid #26374d;border-radius:999px;padding:8px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:#38bdf8;color:#071018;border-color:#38bdf8}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:18px;margin-top:22px}
.card{background:linear-gradient(160deg,#111c2ccc,#0b1320e6);border:1px solid #22344d;border-radius:22px;padding:20px;backdrop-filter:blur(8px);box-shadow:0 18px 40px #0008}
.card h2{margin:0 0 14px;font-size:19px}.hero-art{width:100%;height:auto;display:block}
.spin-slow{animation:spin 26s linear infinite;transform-origin:50% 50%}@keyframes spin{to{transform:rotate(360deg)}}
label{display:block;margin:0 0 12px;color:#b9c9de;font-size:14px}input{width:100%;margin-top:5px;background:#0a1220;border:1px solid #2a3f5c;color:#fff;border-radius:12px;padding:11px 12px;font-size:16px}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}button.act{background:#38bdf8;color:#071018;border:0;border-radius:999px;padding:12px 20px;font-weight:800;cursor:pointer}
button.ghost{background:transparent;color:#38bdf8;border:1px solid #38bdf899;border-radius:999px;padding:12px 20px;font-weight:700;cursor:pointer}
.big{font-size:64px;font-weight:900;color:#38bdf8;line-height:1}.rows{margin-top:14px;display:grid;gap:8px}
.row{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;border-bottom:1px dashed #22344d;padding-bottom:7px}.row b{text-align:right}
.demo-card{border:1px solid #22344d;border-radius:16px;padding:13px 15px;margin-bottom:10px;background:#0c1626}.demo-card b{color:#38bdf8}
.note{color:#8fa4bd;font-size:13px;margin-top:18px;line-height:1.55}
</style></head><body><div class="wrap">
<header><div><span class="pill">ARA 2082 · ship biome decks</span><h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p></div>
<nav class="langs" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<div class="grid">
<section class="card"><svg viewBox="0 0 520 300" class="hero-art" role="img" aria-label="generation ship biome decks"><path d="M60 150 L150 70 L400 70 L475 150 L400 232 L150 232 Z" fill="#0a1c2b" stroke="#38bdf8" stroke-width="3"/><path d="M110 118 H430 M95 150 H452 M110 184 H430" stroke="#38bdf8" stroke-width="2" opacity=".65"/><path d="M150 118 q18-26 36 0 q18-26 36 0 q18-26 36 0 M170 184 q18-26 36 0 q18-26 36 0" fill="none" stroke="#4ade80" stroke-width="4" stroke-linecap="round"/><path d="M140 150 q30 14 60 0 q30-14 60 0 q30 14 60 0 q30-14 60 0" fill="none" stroke="#7dd3fc" stroke-width="4"/><circle cx="440" cy="150" r="10" fill="#e0f2fe"/></svg><p class="note" data-i18n="local"></p><p class="note" data-i18n="limits"></p></section>
<section class="card"><h2 data-i18n="inputs"></h2><label><span data-i18n="f_population"></span><input id="f_population" type="number" step="10" value="2400"></label><label><span data-i18n="f_voyage_years"></span><input id="f_voyage_years" type="number" step="5" value="320"></label><label><span data-i18n="f_biome_area_m2"></span><input id="f_biome_area_m2" type="number" step="1000" value="180000"></label><label><span data-i18n="f_recycling"></span><input id="f_recycling" type="number" step="0.01" value="0.96"></label><label><span data-i18n="f_decks"></span><input id="f_decks" type="number" step="1" value="9"></label>
<div class="btns"><button class="act" id="calc" data-i18n="calc"></button><button class="ghost" id="demoBtn" data-i18n="demo"></button></div></section>
<section class="card"><h2 data-i18n="results"></h2><div class="big" id="bigScore">–</div><div class="rows" id="rows"></div></section>
<section class="card"><h2 data-i18n="demoTitle"></h2><div id="demoList"></div></section>
</div></div>
<script>
var I18N={"en": {"title": "Generation Ship Notebook", "subtitle": "Ecology and society across centuries aboard one ship", "inputs": "Ship scenario", "calc": "Open notebook page", "demo": "Load demo ships", "results": "Notebook page", "demoTitle": "Demo ships (fictional, fixed)", "local": "Local only · 127.0.0.1:20820 · nothing leaves this machine", "limits": "Honest limits: a thought experiment; no such ship exists and centuries of closure are unproven.", "score": "Score", "f_population": "Population (people)", "f_voyage_years": "Voyage (years)", "f_biome_area_m2": "Biome area (m²)", "f_recycling": "Recycling efficiency (0–1)", "f_decks": "Biome decks", "r_generations": "Generations aboard", "r_food_area_needed_m2": "Food area needed (m²)", "r_oxygen_area_m2": "Oxygen area needed (m²)", "r_water_loop_kg_day": "Water loop (kg/day)", "r_closure_score": "Ecological closure (0–100)", "r_margin_pct": "Biome margin (%)", "r_genetic_risk": "Genetic-diversity risk (0–1)", "r_score": "Resilience score (0–100)", "r_verdict": "Verdict", "v_resilient": "resilient on paper", "v_fragile": "fragile", "v_critical": "critical", "error": "Could not compute: check the inputs."}, "pt": {"title": "Caderno da Nave Geracional", "subtitle": "Ecologia e sociedade ao longo de séculos numa só nave", "inputs": "Cenário da nave", "calc": "Abrir página do caderno", "demo": "Carregar naves da demo", "results": "Página do caderno", "demoTitle": "Naves da demo (fictícias, fixas)", "local": "Só local · 127.0.0.1:20820 · nada sai desta máquina", "limits": "Limites honestos: experimento mental; nenhuma nave assim existe e séculos de fechamento não são comprovados.", "score": "Nota", "f_population": "População (pessoas)", "f_voyage_years": "Viagem (anos)", "f_biome_area_m2": "Área de bioma (m²)", "f_recycling": "Eficiência de reciclagem (0–1)", "f_decks": "Conveses de bioma", "r_generations": "Gerações a bordo", "r_food_area_needed_m2": "Área de comida necessária (m²)", "r_oxygen_area_m2": "Área de oxigênio necessária (m²)", "r_water_loop_kg_day": "Ciclo de água (kg/dia)", "r_closure_score": "Fechamento ecológico (0–100)", "r_margin_pct": "Margem do bioma (%)", "r_genetic_risk": "Risco de diversidade genética (0–1)", "r_score": "Nota de resiliência (0–100)", "r_verdict": "Veredito", "v_resilient": "resiliente no papel", "v_fragile": "frágil", "v_critical": "crítica", "error": "Não deu para calcular: confira os dados."}, "es": {"title": "Cuaderno de la Nave Generacional", "subtitle": "Ecología y sociedad durante siglos en una sola nave", "inputs": "Escenario de la nave", "calc": "Abrir página del cuaderno", "demo": "Cargar naves de la demo", "results": "Página del cuaderno", "demoTitle": "Naves de la demo (ficticias, fijas)", "local": "Solo local · 127.0.0.1:20820 · nada sale de esta máquina", "limits": "Límites honestos: experimento mental; no existe tal nave y siglos de cierre no están probados.", "score": "Nota", "f_population": "Población (personas)", "f_voyage_years": "Viaje (años)", "f_biome_area_m2": "Área de bioma (m²)", "f_recycling": "Eficiencia de reciclaje (0–1)", "f_decks": "Cubiertas de bioma", "r_generations": "Generaciones a bordo", "r_food_area_needed_m2": "Área de comida necesaria (m²)", "r_oxygen_area_m2": "Área de oxígeno necesaria (m²)", "r_water_loop_kg_day": "Ciclo de agua (kg/día)", "r_closure_score": "Cierre ecológico (0–100)", "r_margin_pct": "Margen del bioma (%)", "r_genetic_risk": "Riesgo de diversidad genética (0–1)", "r_score": "Nota de resiliencia (0–100)", "r_verdict": "Veredicto", "v_resilient": "resiliente en papel", "v_fragile": "frágil", "v_critical": "crítica", "error": "No se pudo calcular: revisa los datos."}};
var FIELDS=["population", "voyage_years", "biome_area_m2", "recycling", "decks"];
var lang=localStorage.getItem("ara2082-lang")||"en"; if(!I18N[lang])lang="en";
var lastResult=null,lastDemo=null;
function t(){return I18N[lang];}
function fmt(v){if(typeof v==="number"){if(Math.abs(v)>=1000)return v.toLocaleString("en-US",{maximumFractionDigits:0});return String(Math.round(v*100)/100);}return String(v);}
function renderResult(r){lastResult=r;var d=t();document.getElementById("bigScore").textContent=(r&&typeof r.score==="number")?fmt(r.score):"–";
 var html="";if(r){Object.keys(r).forEach(function(k){if(k==="name"||k==="score")return;var val=r[k];if(k==="verdict")val=d["v_"+val]||val;
  html+='<div class="row"><span>'+(d["r_"+k]||k)+'</span><b>'+fmt(val)+'</b></div>';});}
 document.getElementById("rows").innerHTML=html;}
function renderDemo(list){lastDemo=list;var d=t();var html="";
 (list||[]).forEach(function(r){html+='<div class="demo-card"><b>'+r.name+'</b> · '+d.score+' '+fmt(r.score)+' · '+(d["v_"+r.verdict]||r.verdict)+'</div>';});
 document.getElementById("demoList").innerHTML=html;}
function applyLang(l){lang=l;localStorage.setItem("ara2082-lang",l);document.documentElement.lang=(l==="pt"?"pt-BR":l);
 var d=t();document.querySelectorAll("[data-i18n]").forEach(function(el){el.textContent=d[el.getAttribute("data-i18n")]||"";});
 document.querySelectorAll(".langs button").forEach(function(b){b.classList.toggle("on",b.getAttribute("data-lang")===l);});
 if(lastResult)renderResult(lastResult); if(lastDemo)renderDemo(lastDemo);}
document.querySelectorAll(".langs button").forEach(function(b){b.addEventListener("click",function(){applyLang(b.getAttribute("data-lang"));});});
function payload(){var o={name:"Custom"};FIELDS.forEach(function(f){o[f]=parseFloat(document.getElementById("f_"+f).value);});return o;}
function calc(){fetch("/api/notebook",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload())})
 .then(function(r){if(!r.ok)throw new Error("bad");return r.json();}).then(renderResult)
 .catch(function(){document.getElementById("rows").innerHTML='<div class="row"><span>'+t().error+'</span></div>';});}
function loadDemo(){fetch("/api/demo").then(function(r){return r.json();}).then(function(j){renderDemo(j.results||j);}).catch(function(){});}
document.getElementById("calc").addEventListener("click",calc);
document.getElementById("demoBtn").addEventListener("click",loadDemo);
applyLang(lang);calc();loadDemo();
</script></body></html>
"""

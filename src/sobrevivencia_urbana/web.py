"""Página da mochila: escuro premium, acento âmbar, compartimentos-cartão
com costura tracejada de zíper, números grandes e pílulas."""

PAGINA_HTML = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 186 · Sobrevivência Urbana</title>
<style>
:root{--fundo:#0a0703;--vidro:rgba(255,255,255,.045);--borda:rgba(255,255,255,.09);
--texto:#fdf6ec;--muted:#c2a87e;--ambar:#ffb02e;--vermelho:#ff2d3f;--verde:#37e08b}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--texto);
background:radial-gradient(900px 520px at 90% -10%,rgba(255,176,46,.20),transparent 60%),
radial-gradient(700px 500px at -10% 110%,rgba(255,176,46,.10),transparent 60%),var(--fundo)}
header{display:flex;align-items:center;gap:16px;padding:26px 34px 6px;flex-wrap:wrap}
.logo{width:52px;height:52px;border-radius:16px;background:linear-gradient(145deg,#ffb02e,#9a5b00);
display:grid;place-items:center;font-weight:900;font-size:20px;color:#2a1a00;box-shadow:0 0 28px rgba(255,176,46,.45)}
h1{margin:0;font-size:30px;letter-spacing:-.5px}h1 span{color:var(--ambar)}
.sub{color:var(--muted);margin-top:2px}
nav{display:flex;gap:10px;padding:18px 34px 4px;flex-wrap:wrap}
nav button{border:1px solid var(--borda);background:var(--vidro);color:var(--texto);
padding:9px 18px;border-radius:999px;cursor:pointer;font-size:14px;backdrop-filter:blur(8px)}
nav button.ativo{background:var(--ambar);color:#2a1a00;border-color:var(--ambar);font-weight:800;
box-shadow:0 0 18px rgba(255,176,46,.5)}
main{padding:22px 34px 40px;display:grid;gap:20px}
.topo{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px}
.cartao{background:var(--vidro);border:1px solid var(--borda);border-radius:24px;padding:22px;
backdrop-filter:blur(10px);box-shadow:0 18px 40px rgba(0,0,0,.35)}
.cartao h3{margin:0 0 6px;font-size:14px;color:var(--muted);text-transform:uppercase;letter-spacing:1.5px}
.grande{font-size:56px;font-weight:900;letter-spacing:-2px;line-height:1.05}
.grande small{font-size:17px;color:var(--muted);letter-spacing:0}
.mochila{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.compartimento{background:linear-gradient(165deg,rgba(255,176,46,.08),var(--vidro));
border:2px dashed rgba(255,176,46,.45);border-radius:22px;padding:18px}
.compartimento h4{margin:0 0 4px;font-size:17px;display:flex;justify-content:space-between}
.compartimento h4 span{color:var(--ambar)}
.barra{height:9px;border-radius:99px;background:#2a2113;overflow:hidden;margin:8px 0 12px}
.barra i{display:block;height:100%;border-radius:99px;background:var(--ambar)}
.compartimento ul{margin:0;padding-left:18px;color:#e8dcc4;line-height:1.55;font-size:14px}
.compartimento li.falta{color:#ff8f9a}
.lista{display:grid;gap:12px}
.item{background:var(--vidro);border:1px solid var(--borda);border-radius:18px;padding:16px 18px;line-height:1.55}
.item b{color:var(--ambar)}
label{display:block;color:var(--muted);font-size:13px;margin:14px 0 6px}
input,select{width:100%;background:#171106;border:1px solid var(--borda);color:var(--texto);
border-radius:14px;padding:12px 14px;font-size:15px;font-family:inherit}
button.acao{margin-top:18px;background:var(--ambar);color:#2a1a00;border:0;padding:13px 26px;
border-radius:999px;font-size:15px;font-weight:800;cursor:pointer;box-shadow:0 0 22px rgba(255,176,46,.45)}
.oculto{display:none}footer{padding:0 34px 30px;color:var(--muted);font-size:13px}
</style></head><body>
<header><div class="logo">186</div><div>
<h1>Sobrevivência <span>Urbana</span></h1>
<div class="sub">Preparo para imprevistos na cidade — mochila local, seus dados não saem daqui.</div>
</div></header>
<nav>
<button data-aba="mochila" class="ativo">Mochila</button>
<button data-aba="plano">Plano do cenário</button>
<button data-aba="montar">Montar a minha</button>
</nav>
<main>
<section id="aba-mochila">
<div class="topo">
<div class="cartao"><h3>Preparo</h3><div class="grande" id="score">–</div><p class="sub" id="nivel"></p></div>
<div class="cartao"><h3>Água necessária</h3><div class="grande" id="agua">–</div><p class="sub">3 L por pessoa/dia</p></div>
<div class="cartao"><h3>Comida</h3><div class="grande" id="kcal">–</div><p class="sub">2.000 kcal por pessoa/dia</p></div>
<div class="cartao"><h3>Peso da mochila</h3><div class="grande" id="peso">–</div><p class="sub" id="cenario"></p></div>
</div>
<div class="mochila" id="compartimentos" style="margin-top:20px"></div>
</section>
<section id="aba-plano" class="oculto"><div class="lista" id="plano"></div></section>
<section id="aba-montar" class="oculto"><div class="cartao">
<h3>Sua casa, seu cenário</h3>
<label>Pessoas</label><input id="f-pessoas" type="number" value="3" min="1" max="30">
<label>Dias de autonomia</label><input id="f-dias" type="number" value="3" min="1" max="30">
<label>Cenário</label><select id="f-cenario">
<option value="apagao">Apagão prolongado</option>
<option value="enchente">Enchente / alagamento</option>
<option value="onda_de_calor">Onda de calor</option>
<option value="sem_agua">Falta de água na rede</option>
<option value="evacuacao">Evacuação rápida</option>
</select>
<label><input type="checkbox" id="f-pet" style="width:auto"> Tem pet</label>
<label><input type="checkbox" id="f-bebe" style="width:auto"> Tem bebê</label>
<button class="acao" id="btn">Auditar minha mochila</button>
<p class="sub">A auditoria usa a mochila da demonstração como ponto de partida; para a sua lista exata, use o CLI/API com <code>itens_presentes</code>.</p>
<p class="sub" id="erro"></p>
</div></section>
</main>
<footer>ARA 186 · local e privado (127.0.0.1:1860) · em emergência real: 193 bombeiros · 192 SAMU · 190 polícia.</footer>
<script>
const $=id=>document.getElementById(id);
let demoItens=[];
function mostrar(r){
  $("score").innerHTML=r.score_preparo+"<small>/100</small>";
  $("nivel").textContent=r.nivel+" · essenciais "+r.essenciais_presentes+"/"+r.essenciais_total;
  $("agua").innerHTML=Math.round(r.agua_litros)+"<small> L</small>";
  $("kcal").innerHTML=r.comida_kcal.toLocaleString("pt-BR")+"<small> kcal</small>";
  $("peso").innerHTML=r.peso_mochila_kg.toLocaleString("pt-BR")+"<small> kg</small>";
  $("cenario").textContent=r.cenario+" · "+r.pessoas+" pessoa(s) × "+r.dias+" dia(s)";
  $("compartimentos").innerHTML=r.compartimentos.map(c=>
    '<div class="compartimento"><h4>'+c.nome+"<span>"+c.completo_pct+'%</span></h4>'+
    '<div class="barra"><i style="width:'+c.completo_pct+'%"></i></div><ul>'+
    c.presentes.map(i=>"<li>"+i.nome+"</li>").join("")+
    c.faltantes.map(i=>'<li class="falta">falta: '+i.nome+(i.essencial?" ★":"")+"</li>").join("")+
    "</ul></div>").join("");
  $("plano").innerHTML=["antes","durante","depois"].map(f=>
    '<div class="item"><b>'+f.toUpperCase()+"</b><br>"+r.plano[f].map(p=>"• "+p).join("<br>")+"</div>").join("")+
    r.extras.map(e=>'<div class="item">'+e+"</div>").join("");
}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{
  document.querySelectorAll("nav button").forEach(x=>x.classList.toggle("ativo",x===b));
  ["mochila","plano","montar"].forEach(a=>$("aba-"+a).classList.toggle("oculto",a!==b.dataset.aba));
});
$("btn").onclick=async()=>{
  try{
    const corpo={pessoas:+$("f-pessoas").value,dias:+$("f-dias").value,cenario:$("f-cenario").value,
      tem_pet:$("f-pet").checked,tem_bebe:$("f-bebe").checked,itens_presentes:demoItens};
    const resp=await fetch("/api/analisar",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(corpo)});
    const dados=await resp.json();
    if(!resp.ok)throw new Error(dados.erro||resp.status);
    $("erro").textContent="";mostrar(dados);
    document.querySelector('[data-aba="mochila"]').click();
  }catch(e){$("erro").textContent="Erro: "+e.message}
};
fetch("/api/demo").then(r=>r.json()).then(r=>{
  demoItens=r.compartimentos.flatMap(c=>c.presentes.map(i=>i.id));
  mostrar(r);
});
</script></body></html>
"""

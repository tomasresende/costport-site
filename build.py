# Gera o site da CostPort (modelo broker): index.html + uma página por serviço.
import json, html

C = {"email": "geral@costport.pt", "tel": "+351 928 380 919", "wa": "351928380919",
     "agenda": "", "horario": "Dias úteis, 9h–18h"}

ICON = {
 "luz": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "seg": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "tel": '<path d="M5 12.5a10 10 0 0114 0M8 15.5a5.5 5.5 0 018 0"/><circle cx="12" cy="19" r="1"/>',
 "sol": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "ala": '<path d="M12 3a6 6 0 016 6v4l2 3H4l2-3V9a6 6 0 016-6z"/><path d="M10 19a2 2 0 004 0"/>',
 "ref": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h4"/>',
 "fro": '<path d="M3 16V8h11v8M14 11h4l3 3v2h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
 "wa": '<path d="M20 12a8 8 0 01-11.8 7L4 20l1.1-4A8 8 0 1120 12z"/><path d="M9 9.5c.5 2 2 3.5 4 4l1.2-1.1 1.8.8"/>',
}
def ic(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

# Ordem = importância comercial (seguros e energia primeiro)
S = [
 dict(slug="seguros", key="seg", nome="Seguros empresariais", curto="Seguros",
  card="Acidentes de trabalho, multirriscos, responsabilidade civil, frota e saúde de grupo.",
  h1="Seguros da empresa revistos antes de renovarem.",
  lead="A apólice renova sozinha todos os anos, e o prémio muda com ela. Pedimos propostas a várias seguradoras, com as mesmas coberturas, a tempo de mudar se compensar.",
  when=("Quando rever", "60 a 90 dias antes do vencimento", "O aviso de renovação chega perto da data. Para comparar e ainda poder mudar, convém começar antes. Diga-nos o mês e lembramos."),
  fazemos=["<b>Comparamos várias seguradoras</b> com os mesmos capitais, franquias e exclusões.",
           "<b>Revemos as coberturas</b>, não só o preço: subseguro e exclusões contam tanto como o prémio.",
           "<b>Tratamos da mudança</b> e da denúncia da apólice antiga, no prazo certo.",
           "<b>Lembramos cada renovação</b>, todos os anos."],
  pago="Recebemos uma comissão da seguradora escolhida, como qualquer mediador. Antes de contratar, indicamos-lhe por escrito a natureza da remuneração em cada apólice, como a lei exige.",
  mao=["As apólices em vigor (ou o último recibo de cada uma)", "O mês em que cada apólice renova", "Número de trabalhadores e massa salarial aproximada, para acidentes de trabalho"],
  fact=("Para coberturas legais semelhantes, as propostas de acidentes de trabalho podem variar bastante.",
        "Num exemplo publicado em fevereiro de 2026 (5 trabalhadores, cerca de 63 mil € de massa salarial), os prémios anuais iam de cerca de 824 € a 1 238 €.",
        'Fonte: <a href="https://hrportugal.sapo.pt/seguro-de-acidentes-de-trabalho-saiba-o-que-muda-entre-seguradoras-e-quanto-pode-poupar/" target="_blank" rel="noopener">HR Portugal</a>, dados de um comparador. É um exemplo, não uma média.'),
  faq=[("O meu mediador atual já revê os seguros.", "Ótimo. Nesse caso, uma segunda opinião serve para confirmar. Se a proposta atual for a melhor, dizemos-lho."),
       ("Mudar de seguradora dá trabalho?", "Tratamos da proposta, da nova apólice e da denúncia da antiga. A empresa só assina."),
       ("E o seguro de saúde de grupo?", "Mudar mexe com os cartões e a rede dos trabalhadores. Por isso, só propomos a mudança depois de garantir por escrito as condições de passagem. Muitas vezes, compensa mais renegociar.")]),
 dict(slug="energia", key="luz", nome="Eletricidade e gás", curto="Energia",
  card="Comparamos várias comercializadoras com base no seu consumo real.",
  h1="Eletricidade e gás com propostas de várias comercializadoras.",
  lead="Pedimos propostas a várias comercializadoras com base nas suas faturas e mostramos o custo anual de cada uma, com preço, prazo e penalizações lado a lado.",
  when=("Quando rever", "Antes de o contrato acabar", "A maioria dos contratos tem 12 meses e renova automaticamente, muitas vezes com preços novos. A melhor altura é 2 a 3 meses antes do fim."),
  fazemos=["<b>Lemos as faturas</b> e calculamos o consumo por período.",
           "<b>Pedimos propostas</b> a preço fixo e indexado, conforme o seu perfil.",
           "<b>Comparamos o custo anual total</b>, não só o preço por kWh.",
           "<b>Tratamos da mudança.</b> A rede e o contador são os mesmos: não há corte de fornecimento."],
  pago="Recebemos uma comissão da comercializadora escolhida, incluída no preço que lhe é proposto. Dizemos-lhe por escrito qual é, antes de assinar.",
  mao=["Uma fatura recente de cada instalação", "A data de fim do contrato, se a souber"],
  fact=("Os contratos de energia renovam, em regra, de forma automática.",
        "A ERSE analisou os contratos dos comercializadores: preveem uma duração de 12 meses, renovável na grande maioria automaticamente, salvo denúncia de uma das partes.",
        'Fonte: <a href="https://www.erse.pt/media/x3solezz/recomendacao_fidelizacao_meiospagamento_indexacao.pdf" target="_blank" rel="noopener">ERSE, recomendação sobre fidelização</a>.'),
  faq=[("Preço fixo ou indexado?", "Depende do seu consumo e de quanto risco quer correr. Mostramos as duas opções com o custo estimado de cada uma."),
       ("Fico sem luz durante a mudança?", "Não. Muda a empresa que lhe fatura; a rede, o contador e a qualidade do fornecimento ficam iguais."),
       ("E se estiver fidelizado?", "Vemos a data de fim e a penalização, e preparamos a mudança para a altura certa.")]),
 dict(slug="telecomunicacoes", key="tel", nome="Telecomunicações", curto="Telecomunicações",
  card="Voz, dados e internet. Muitas vezes, compensa renegociar com o operador atual.",
  h1="Telecomunicações renegociadas no fim da fidelização.",
  lead="Mudar de operador pode dar trabalho. Por isso começamos por renegociar com o operador atual e só propomos mudar quando a diferença o justifica.",
  when=("Quando rever", "2 a 3 meses antes do fim da fidelização", "A maioria dos contratos em Portugal tem fidelização de 24 meses. Perto do fim, há margem para negociar."),
  fazemos=["<b>Vemos o que paga</b> e o que usa de facto: linhas, dados, internet, central.",
           "<b>Renegociamos</b> com o operador atual, com propostas concretas na mão.",
           "<b>Se mudar compensar</b>, tratamos da portabilidade dos números.",
           "<b>Registamos a nova data de fim</b> e voltamos a falar antes dela."],
  pago="Trabalhamos com operadores parceiros, que nos pagam uma comissão quando a empresa contrata ou renova. Dizemos-lhe quais são e quanto recebemos.",
  mao=["A última fatura", "Quantas linhas e acessos tem", "Quando acaba a fidelização"],
  fact=("A fidelização é a regra nos pacotes de telecomunicações.",
        "No final de 2025, cerca de dois terços dos subscritores de pacotes tinham fidelização ativa, sobretudo de 24 meses.",
        'Fonte: dados da ANACOM, citados pela <a href="https://4gnews.pt/portugal-e-n1-da-europa-em-novo-ranking-sobre-operadoras-mas-isso-e-bom/" target="_blank" rel="noopener">4gnews</a>. Os dados são do mercado em geral, não só de empresas.'),
  faq=[("Vou perder os números?", "Não. A portabilidade mantém os números, e a internet antiga só se desliga quando a nova estiver a funcionar."),
       ("E se ainda faltar muito para o fim da fidelização?", "Registamos a data e voltamos a falar 2 a 3 meses antes. Sair antes costuma ter penalização.")]),
 dict(slug="solar", key="sol", nome="Autoconsumo solar", curto="Solar",
  card="Painéis no telhado para baixar a energia que compra à rede.",
  h1="Autoconsumo solar para empresas que consomem de dia.",
  lead="Painéis no telhado da empresa para produzir parte da energia que hoje compra à rede. Trabalhamos com um parceiro instalador e mostramos o retorno com base no seu consumo real.",
  when=("Quando faz sentido", "Se consome sobretudo durante o dia", "Escritórios, armazéns, oficinas e indústria com horário diurno tiram mais partido. Instalar antes do verão aproveita os meses de mais produção."),
  fazemos=["<b>Estimamos a produção</b> e quanto do seu consumo diurno cobre.",
           "<b>Calculamos o retorno</b> do investimento com base nas suas faturas.",
           "<b>Acompanhamos a proposta</b> do parceiro instalador, do estudo à ligação."],
  pago="Recebemos uma comissão do parceiro instalador quando a empresa avança. Dizemos-lhe quanto, por escrito.",
  mao=["Faturas de eletricidade dos últimos 12 meses", "Se o telhado é próprio ou arrendado", "Morada da instalação"],
  fact=None,
  faq=[("O telhado tem de ser meu?", "Não necessariamente, mas num espaço arrendado é preciso autorização do senhorio. Vemos isso logo no início."),
       ("Compensa para uma empresa pequena?", "Depende do consumo diurno. Se não compensar, dizemos-lho com os números.")]),
 dict(slug="alarmes", key="ala", nome="Alarmes", curto="Alarmes",
  card="Alarmes com ligação a central, para lojas, armazéns e escritórios.",
  h1="Alarme para o seu espaço, sem complicar.",
  lead="Para lojas, restaurantes, oficinas, armazéns e escritórios. Trabalhamos com parceiros de segurança e ajudamos a escolher o sistema adequado ao espaço.",
  when=("Quando rever", "Se ainda não tem alarme, ou o contrato está a acabar", "Também vale a pena quando muda de espaço ou quando o seguro multirriscos pede proteção."),
  fazemos=["<b>Percebemos o espaço</b> e o que precisa de proteger.",
           "<b>Apresentamos a proposta</b> do parceiro, com mensalidade e prazo claros.",
           "<b>Ligamos ao seguro</b>: um alarme pode contar na revisão do multirriscos."],
  pago="Recebemos uma comissão do parceiro de segurança quando a empresa contrata. Dizemos-lhe quanto, por escrito.",
  mao=["Tipo de espaço e área aproximada", "Se já tem alarme: quanto paga e até quando"],
  fact=None,
  faq=[("Tenho de ficar preso a um contrato longo?", "Mostramos o prazo e as condições de saída antes de assinar."),
       ("Já tenho alarme.", "Então vemos quanto paga e quando acaba o contrato, e falamos perto dessa data.")]),
 dict(slug="cartao-refeicao", key="ref", nome="Cartão refeição e benefícios", curto="Cartão refeição",
  card="Mais subsídio isento de IRS e de Segurança Social, pelo mesmo custo.",
  h1="Subsídio de refeição em cartão: mais para o trabalhador, menos impostos.",
  lead="Pago em cartão, o subsídio de refeição fica isento até um limite mais alto do que pago em dinheiro. A empresa pode dar mais pelo mesmo custo, ou pagar menos pelo mesmo valor.",
  when=("Quando faz sentido", "Se paga o subsídio em dinheiro, ou acima de 6,15 € por dia", "Em qualquer altura do ano. A mudança faz-se de um mês para o outro."),
  fazemos=["<b>Calculamos a diferença</b> para a sua empresa, com o número de trabalhadores e o valor diário.",
           "<b>Apresentamos a proposta</b> do emissor parceiro, com as taxas incluídas.",
           "<b>Tratamos da adesão</b> e da emissão dos cartões."],
  pago="Recebemos uma comissão do emissor parceiro. Dizemos-lhe quanto, por escrito, e mostramos o custo líquido para a empresa já com as taxas do cartão.",
  mao=["Número de trabalhadores", "Valor diário do subsídio e como é pago hoje"],
  fact=("Em 2026, o limite isento é de 6,15 € por dia em dinheiro e de 10,46 € em cartão.",
        "Acima desses valores, o subsídio paga IRS e Segurança Social. Os limites para 2027 sobem e ficam definitivos com a portaria do ano.",
        'Fontes: <a href="https://www.noticiasaominuto.com/economia/3028945/afinal-quanto-se-ganha-de-subsidio-de-refeicao-este-ano-e-obrigatorio" target="_blank" rel="noopener">Notícias ao Minuto/Lusa</a>, <a href="https://www.coverflex.com/pt/blog/subsidio-de-alimentacao" target="_blank" rel="noopener">Coverflex</a>.'),
  calc=True,
  faq=[("O trabalhador perde alguma coisa?", "Não. O cartão aceita-se na restauração e em supermercados. O valor fica-lhe todo para refeições."),
       ("Há custos para a empresa?", "O emissor pode cobrar taxas de emissão ou de carregamento. Mostramos o custo líquido já com elas.")]),
 dict(slug="frota", key="fro", nome="Frota e combustível", curto="Frota",
  card="Renting, cartões de combustível e portagens.",
  h1="Frota e combustível revistos no fim de cada contrato.",
  lead="Renting de viaturas, cartões de combustível e portagens. Vemos o que paga hoje e procuramos condições melhores quando os contratos se aproximam do fim.",
  when=("Quando rever", "3 a 6 meses antes do fim do renting", "Os contratos de renting duram, em regra, até 48 meses. Perto do fim, há margem para negociar a renovação ou mudar."),
  fazemos=["<b>Listamos as viaturas</b> e as datas de fim de cada contrato.",
           "<b>Comparamos propostas</b> de renting e cartões de combustível.",
           "<b>Registamos as datas</b> e voltamos a falar antes de cada uma."],
  pago="Recebemos uma comissão do parceiro escolhido. Dizemos-lhe quanto, por escrito.",
  mao=["Número de viaturas", "Datas de fim dos contratos de renting", "Gasto mensal em combustível"],
  fact=None,
  faq=[("Tenho poucas viaturas.", "Com menos de 5, a poupança costuma ser pequena. Dizemos-lho logo, e vemos os outros custos."),]),
]

HEAD = """<!DOCTYPE html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://costport.pt/{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232BD4A4'/%3E%3Cpath d='M8 10l8 9 4-4 5 7M25 16v6h-6' fill='none' stroke='%230E1A2B' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://costport.pt/{canon}">
<meta property="og:image" content="https://costport.pt/img/poster.jpg">
<meta property="og:locale" content="pt_PT">
{ld}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header><div class="wrap">
<a class="logo" href="index.html"><i><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#0E1A2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 4l5 6 2-2 3 4M13 8v4H9"/></svg></i><span>Cost<b>Port</b></span></a>
<nav>{nav}</nav>
<a class="btn" href="{cta}">Marcar reunião</a>
</div></header>
"""

def nav(cur=None):
    items = [("seguros.html", "Seguros"), ("energia.html", "Energia"), ("telecomunicacoes.html", "Telecom"),
             ("index.html#servicos", "Outros serviços"), ("index.html#pagamento", "Como somos pagos"), ("index.html#contacto", "Contacto")]
    return "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in items)

FOOT = """<footer><div class="wrap">
<div><b>CostPort</b>Energia, seguros, telecomunicações e outros custos fixos de empresas, tratados num só sítio. Sede em Lisboa, empresas de todo o país.<br><br>© 2026 CostPort</div>
<div><b>Serviços</b>{links}</div>
<div><b>Empresa</b><a href="index.html#pagamento">Como somos pagos</a><a href="index.html#perguntas">Perguntas</a><a href="index.html#contacto">Contacto</a><a href="guias.html">Guias</a><a href="privacidade.html">Política de privacidade</a></div>
</div></footer>
"""
def foot(): return FOOT.format(links="".join(f'<a href="{s["slug"]}.html">{s["curto"]}</a>' for s in S))

def ld(extra=None):
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "CostPort", "url": "https://costport.pt/",
           "logo": "https://costport.pt/img/poster.jpg", "areaServed": "PT",
           "description": "Energia, seguros, telecomunicações, solar, alarmes, cartão refeição e frota para empresas em Portugal.",
           "address": {"@type": "PostalAddress", "addressLocality": "Lisboa", "addressCountry": "PT"}}
    out = [org] + ([extra] if extra else [])
    return "\n".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in out)

CALC_JS = """<script>{const f=()=>{const n=+document.getElementById('cn').value||0,v=+document.getElementById('cv').value||0,lc=6.15,lk=10.46,tsu=.2375,d=22*11;
const ex=Math.max(0,Math.min(v,lk)-lc);const poup=ex*tsu*d*n;document.getElementById('co').textContent=Math.round(poup).toLocaleString('pt-PT')+' €';};
['cn','cv'].forEach(i=>document.getElementById(i).addEventListener('input',f));f();}</script>"""

def service_page(s):
    i = S.index(s)
    others = "".join(f'<a href="{o["slug"]}.html">{o["curto"]}</a>' for o in S if o is not s)
    fact = ""
    if s.get("fact"):
        b, p, src = s["fact"]
        fact = f'<div class="fact"><b>{b}</b><p>{p}</p><p class="src">{src}</p></div>'
    calc = ""
    if s.get("calc"):
        calc = """<div class="card" style="margin-top:24px"><span class="badge">Faça a conta</span><h3>Quanto poupa a empresa em Segurança Social</h3>
<p class="src" style="margin-top:4px">Se hoje paga o subsídio em dinheiro, acima de 6,15 € por dia, e passar o mesmo valor para cartão (até 10,46 €).</p>
<div class="calc"><label>Trabalhadores<input id="cn" type="number" min="1" value="20" inputmode="numeric"></label>
<label>Subsídio por dia (€)<input id="cv" type="number" min="0" step="0.05" value="9" inputmode="decimal"></label>
<div><span style="font-size:14px;font-weight:600">TSU poupada pela empresa, por ano</span><output id="co">0 €</output></div></div>
<p class="src">Conta simples: parte do subsídio acima de 6,15 € (até 10,46 €) × 23,75% de TSU da empresa × 22 dias × 11 meses × trabalhadores. O trabalhador também deixa de pagar IRS e Segurança Social sobre essa parte. Não inclui as taxas do cartão. Limites de 2026.</p></div>"""
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in s["faq"])
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    body = f"""
<div class="sp-hero"><div class="wrap">
<div>
<p class="crumb"><a href="index.html">CostPort</a> · {s['nome']}</p>
<h1>{s['h1']}</h1>
<p class="lead">{s['lead']}</p>
<div class="cta"><a class="btn" href="index.html?s={s['slug']}#contacto">Marcar reunião de 20 minutos</a><a class="lnk" href="index.html?s={s['slug']}#contacto">ou pedir só uma proposta</a></div>
<p class="micro">Online · não precisa de enviar documentos antes · a decisão é sempre sua</p>
</div>
<div class="when"><small>{s['when'][0]}</small><b>{s['when'][1]}</b><p>{s['when'][2]}</p></div>
</div></div>

<section><div class="wrap">
<div class="two">
<div class="card"><h3>O que fazemos</h3><ul class="list">{''.join(f'<li>{x}</li>' for x in s['fazemos'])}</ul></div>
<div class="card"><h3>O que convém ter à mão</h3><ul class="list">{''.join(f'<li>{x}</li>' for x in s['mao'])}</ul>
<h3 style="margin-top:26px">Como somos pagos</h3><p style="color:var(--soft);margin-top:8px">{s['pago']}</p></div>
</div>
{fact}{calc}
</div></section>

<section class="white"><div class="wrap">
<h2>Perguntas sobre {s['curto'].lower() if s['slug']!='telecomunicacoes' else 'telecomunicações'}.</h2>
<div class="faq">{faq}</div>
<h3 style="margin-top:44px">Na mesma reunião, também vemos</h3>
<div class="others">{others}</div>
</div></section>

<section><div class="wrap"><div class="band">
<div><h2 style="margin:0 0 6px">Uma reunião de 20 minutos.</h2><p>Vemos o que tem hoje e dizemos onde vale a pena mexer, e onde não vale.</p></div>
<a class="btn g" href="index.html?s={s['slug']}#contacto">Marcar reunião</a>
</div></div></section>
"""
    title = f"{s['nome']} para empresas · CostPort"
    desc = s["lead"][:155]
    page = HEAD.format(title=title, desc=html.escape(desc), canon=s["slug"], ld=ld(faqld), nav=nav(f"{s['slug']}.html"),
                       cta=f"index.html?s={s['slug']}#contacto") + body + foot() + (CALC_JS if s.get("calc") else "") + "</body>\n</html>\n"
    open(f"{s['slug']}.html", "w").write(page)

HOME_FAQ = [
 ("Porque é que não pago nada?", "Porque quem nos paga é o fornecedor que a empresa escolher, como acontece com qualquer mediador de seguros ou agente de energia. Antes de decidir, dizemos-lhe por escrito quanto recebemos."),
 ("São independentes?", "Não nos apresentamos assim: somos pagos pelos fornecedores. O que garantimos é outra coisa: nos seguros e na energia mostramos várias propostas lado a lado, e em todos os serviços dizemos quanto recebemos."),
 ("Já tenho um bom contrato.", "Pode ser. Nesse caso dizemos-lho, e não muda nada."),
 ("Tenho de enviar faturas antes da reunião?", "Não. Na reunião basta ter à mão o que paga hoje. Se quiser uma proposta, aí sim precisamos das faturas ou apólices, e só as usamos para isso."),
 ("Estou preso a um contrato.", "Registamos a data de fim e falamos perto dela. Não propomos sair antes se a penalização não compensar."),
 ("Vou começar a receber chamadas de fornecedores?", "Não. Não partilhamos os seus dados com nenhum fornecedor sem a sua autorização."),
 ("A qualidade muda?", "Comparamos sempre o mesmo serviço: mesmas coberturas, mesma potência, mesmas linhas. Uma proposta com menos serviço aparece à parte, com a diferença explicada."),
 ("E para empresas grandes?", "Para empresas com departamento de compras, também podemos trabalhar com honorários sobre a poupança verificada, acordados por escrito. Fale connosco."),
]

def home():
    chips = "".join(f'<li><a href="{s["slug"]}.html">{s["curto"]}</a></li>' for s in S)
    cal = "".join(f'<a href="{s["slug"]}.html"><small>{s["curto"]}</small><b>{s["when"][1]}</b><span>{s["card"]}</span></a>' for s in S[:6])
    grid = "".join(f'<a class="svc" href="{s["slug"]}.html">{ic(s["key"])}<h3>{s["nome"]}</h3><p>{s["card"]}</p><span class="more">Ver como funciona →</span></a>' for s in S)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in HOME_FAQ)
    checks = "".join(f'<label><input type="checkbox" name="servicos" value="{s["curto"]}" data-s="{s["slug"]}">{s["curto"]}</label>' for s in S)
    meses = "".join(f"<option>{m}</option>" for m in ["Não sei", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"])
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]}
    body = f"""
<div class="hero" id="topo"><div class="wrap">
<div>
<h1>Os custos fixos da sua empresa, tratados num só sítio.</h1>
<p class="lead">Energia, seguros, telecomunicações, solar, alarmes, cartão refeição e frota. Comparamos propostas, tratamos da mudança e lembramos cada renovação. <b>Para a empresa, não tem custo:</b> quem nos paga é o fornecedor escolhido, e dizemos-lhe quanto.</p>
<div class="cta"><a class="btn" href="#contacto">Marcar reunião de 20 minutos</a><a class="lnk" href="#quando">ou ver quando rever cada contrato</a></div>
<p class="micro">Online · não precisa de enviar documentos antes · a decisão é sempre sua</p>
<ul class="chips">{chips}</ul>
</div>
<div class="hvid">
<video id="hv" src="video/costport.mp4" poster="img/poster.jpg" playsinline preload="metadata" aria-label="Vídeo de 73 segundos: como trabalha a CostPort"></video>
<button class="play" type="button" id="hplay" aria-label="Ver o vídeo"><i>▶</i><span>Veja como funciona · 73 s</span></button>
</div>
</div></div>

<section id="pagamento"><div class="wrap">
<h2>Como é que não tem custo? Explicamos.</h2>
<p class="lead">Um serviço sem custo sem explicação levanta dúvidas. Por isso dizemos exatamente como somos pagos.</p>
<div class="pay">
<div><h3>Paga o fornecedor</h3><p>Quando a empresa contrata uma proposta que apresentamos, o fornecedor paga-nos uma comissão, como paga a qualquer mediador ou agente.</p></div>
<div><h3>Dizemos quanto</h3><p>Em cada proposta, por escrito e antes de decidir. Com tempo para pensar, sem resposta no momento.</p></div>
<div><h3>Pode ficar como está</h3><p>Se o contrato atual for a melhor opção, dizemos-lho. Não muda nada e não paga nada.</p></div>
</div>
<p class="note">Nos seguros e na energia pedimos propostas a vários fornecedores. Nas telecomunicações, alarmes e cartão refeição trabalhamos com parceiros escolhidos, e dizemos-lhe quais.</p>
</div></section>

<section class="white" id="quando"><div class="wrap">
<h2>Quando vale a pena olhar para cada contrato.</h2>
<p class="lead">A maioria destes contratos renova sozinha. O que conta é rever antes da data, com tempo para comparar.</p>
<div class="cal">{cal}</div>
</div></section>

<section class="dark" id="como"><div class="wrap">
<h2>Como funciona.</h2>
<p class="lead">Quatro passos. Em nenhum deles fica obrigado a avançar.</p>
<div class="steps">
<div class="step"><h3>Reunião de 20 minutos</h3><p>Online. Vemos o que tem hoje e o que vale a pena rever.</p></div>
<div class="step"><h3>Pedimos propostas</h3><p>Com as faturas ou apólices que nos enviar, só para isso.</p></div>
<div class="step"><h3>Recebe tudo lado a lado</h3><p>Com o custo anual de cada proposta e a nossa comissão.</p></div>
<div class="step"><h3>Decide</h3><p>Se avançar, tratamos da mudança e lembramos a próxima renovação.</p></div>
</div>
</div></section>

<section><div class="wrap">
<h2>O que lhe mostramos.</h2>
<p class="lead">O que paga hoje, o que passa a pagar e quanto poupa por ano, área a área. Na análise real, cada valor vem de uma proposta concreta.</p>
<div class="ex">
<div class="card">
<span class="badge">Exemplo com valores fictícios</span>
<h3>Resumo da análise</h3>
<p class="src" style="margin:2px 0 8px">Empresa de distribuição · 42 trabalhadores · custo anual</p>
<div class="rl"><span>Eletricidade</span><s>21 300 €</s><em>18 900 €</em></div>
<div class="rl"><span>Seguros</span><s>17 800 €</s><em>15 200 €</em></div>
<div class="rl"><span>Telecomunicações</span><s>5 760 €</s><em>4 464 €</em></div>
<div class="rl"><span>Subsídio de refeição (TSU)</span><s>2 052 €</s><em>0 €</em></div>
<div class="rtot"><span>Poupança anual</span><b>8 348 €</b></div>
</div>
<div class="card">
<span class="badge">Dados públicos</span>
<h3>Seguro de acidentes de trabalho</h3>
<p class="src" style="margin-top:4px">PME com 5 trabalhadores e cerca de 63 mil € de massa salarial, cobertura legal semelhante:</p>
<div class="at"><div>Proposta mais cara<div class="bar"><i style="width:100%"></i></div></div><b>1 238 €</b></div>
<div class="at"><div>Proposta mais barata<div class="bar lo"><i style="width:67%"></i></div></div><b>824 €</b></div>
<p class="src">Fonte: <a href="https://hrportugal.sapo.pt/seguro-de-acidentes-de-trabalho-saiba-o-que-muda-entre-seguradoras-e-quanto-pode-poupar/" target="_blank" rel="noopener">HR Portugal, fevereiro de 2026</a>, dados de um comparador. Prémios anuais.</p>
</div>
</div>
</div></section>

<section class="white" id="servicos"><div class="wrap">
<h2>O que tratamos.</h2>
<p class="lead">Começamos pelo que pesa mais. Não é preciso rever tudo de uma vez.</p>
<div class="grid">{grid}</div>
</div></section>

<section id="perguntas"><div class="wrap">
<h2>As dúvidas que nos colocam.</h2>
<div class="faq">{faq}</div>
</div></section>

<section class="dark who" id="quem"><div class="wrap">
<div><h2>Quem somos.</h2>
<p class="lead">A CostPort é uma empresa portuguesa, com sede em Lisboa, que trata dos custos fixos de empresas: da comparação de propostas à mudança e às renovações seguintes. Trabalhamos com comercializadoras de energia, seguradoras e parceiros escolhidos em cada área.</p></div>
<ul class="facts">
<li><b>Sede:</b> Lisboa · trabalhamos com empresas de todo o país, online</li>
<li><b>Serviços:</b> energia, seguros, telecomunicações, solar, alarmes, cartão refeição e frota</li>
<li><b>Dados:</b> faturas e apólices servem só para pedir propostas e não são partilhadas sem a sua autorização</li>
</ul>
</div></section>

<section id="contacto"><div class="wrap">
<div>
<h2>Marque uma reunião de 20 minutos.</h2>
<p class="lead">Online, à hora que lhe der jeito. Vemos o que tem hoje e dizemos onde vale a pena mexer. Se preferir, diga-nos só quando renovam os seus contratos e lembramos na altura certa.</p>
<div class="ways" id="ways"></div>
</div>
<form name="contacto" method="POST" data-netlify="true" netlify-honeypot="empresa-url" enctype="multipart/form-data" id="form">
<input type="hidden" name="form-name" value="contacto">
<input type="hidden" name="origem" id="f-origem">
<p hidden><label>Não preencher<input name="empresa-url"></label></p>
<div class="row2"><label>Nome<input id="f-nome" name="nome" required autocomplete="name"></label><label>Empresa<input id="f-empresa" name="empresa" required autocomplete="organization"></label></div>
<div class="row2"><label>Email<input id="f-email" name="email" type="email" required autocomplete="email"></label><label><span>Telefone <span class="opt">(opcional)</span></span><input id="f-tel" name="telefone" type="tel" autocomplete="tel"></label></div>
<fieldset><legend>O que quer rever? <span class="opt">(pode escolher vários)</span></legend><div class="checks">{checks}</div></fieldset>
<label><span>Mês de renovação dos seguros <span class="opt">(opcional)</span></span><select id="f-mes" name="mes_renovacao_seguros">{meses}</select></label>
<label><span>Fatura ou apólice <span class="opt">(opcional, PDF ou foto)</span></span><input id="f-fatura" name="documento" type="file" accept=".pdf,image/*"></label>
<button class="btn" type="submit">Pedir reunião</button>
<p class="micro">Respondemos no mesmo dia útil · sem compromisso</p>
<p class="ok" id="ok" role="status"></p>
</form>
</div></section>
"""
    js = """<script>
{
const C=%s;
const ic=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const I=%s;
const ways=[['cal','Marcar reunião online','Escolha um horário na agenda',C.agenda],['mail','Enviar email',C.email,'mailto:'+C.email],['phone','Ligar',C.tel+' · '+C.horario,'tel:'+C.tel.replace(/\\s/g,'')],['wa','WhatsApp',C.tel,'https://wa.me/'+C.wa]].filter(w=>w[0]==='cal'?C.agenda:w[0]==='mail'?C.email:C.tel);
ways.forEach(w=>{if(w[0]==='cal')w[3]=C.agenda});
document.getElementById('ways').innerHTML=ways.map(([k,t,s,h])=>`<a class="way" href="${h}" ${h.startsWith('http')?' target="_blank" rel="noopener"':''}>${ic(I[k])}<span>${t}<small>${s}</small></span></a>`).join('');
const hv=document.getElementById('hv'),hp=document.getElementById('hplay');hp.addEventListener('click',()=>{hp.remove();hv.controls=true;hv.play().catch(()=>{})});
try{const q=new URLSearchParams(location.search);const o=['utm_source','utm_campaign','utm_content'].map(k=>q.get(k)).filter(Boolean).join(' / ');document.getElementById('f-origem').value=(o||document.referrer||'direto')+(q.get('s')?' · página '+q.get('s'):'');
const s=q.get('s');if(s){const c=document.querySelector('[data-s="'+s+'"]');if(c)c.checked=true}}catch(e){}
const live=/costport\\.pt$|netlify\\.app$/.test(location.hostname);
const form=document.getElementById('form'),ok=document.getElementById('ok');
form.addEventListener('submit',e=>{if(live)return;e.preventDefault();ok.style.display='block';ok.textContent='Pré-visualização: o formulário só envia quando o site estiver alojado no Netlify.'});
}
</script>""" % (json.dumps(C, ensure_ascii=False), json.dumps({k: ICON[k] for k in ["cal", "mail", "phone", "wa"]}))
    title = "CostPort · Energia, seguros e telecomunicações para empresas"
    desc = "Energia, seguros, telecomunicações, solar, alarmes, cartão refeição e frota da sua empresa, tratados num só sítio. Sem custo para a empresa: dizemos quanto nos paga o fornecedor."
    page = HEAD.format(title=title, desc=desc, canon="", ld=ld(faqld), nav=nav(), cta="#contacto") + body + foot() + js + "</body>\n</html>\n"
    open("index.html", "w").write(page)

GUIA_DIR = "guias_src"
MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]

def data_pt(d):
    a, m, dia = d.split("-")
    return f"{int(dia)} de {MESES[int(m)-1]} de {a}"

def ler_guias():
    import os, re
    out = []
    if not os.path.isdir(GUIA_DIR):
        return out
    for f in sorted(os.listdir(GUIA_DIR)):
        if not f.endswith(".html"):
            continue
        txt = open(os.path.join(GUIA_DIR, f), encoding="utf-8").read()
        m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*", txt, re.S)
        if not m:
            continue
        meta = json.loads(m.group(1))
        meta["slug"] = f[:-5]
        meta["corpo"] = txt[m.end():]
        out.append(meta)
    out.sort(key=lambda g: g["data"], reverse=True)
    return out

def guia_page(g):
    serv = {x["slug"]: x for x in S}.get(g.get("servico"))
    link = f'<p class="g-serv">Serviço relacionado: <a href="{serv["slug"]}.html">{serv["nome"]}</a></p>' if serv else ""
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g["titulo"], "description": g["desc"],
           "datePublished": g["data"], "dateModified": g.get("atualizado", g["data"]), "inLanguage": "pt-PT",
           "author": {"@type": "Organization", "name": "CostPort"}, "publisher": {"@type": "Organization", "name": "CostPort"},
           "mainEntityOfPage": f"https://costport.pt/guia-{g['slug']}"}
    import re as _re
    faqs = _re.findall(r'<details class="g-faq"><summary>(.*?)</summary>(.*?)</details>', g["corpo"], _re.S)
    blocos = [art, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "CostPort", "item": "https://costport.pt/"},
        {"@type": "ListItem", "position": 2, "name": "Guias", "item": "https://costport.pt/guias"},
        {"@type": "ListItem", "position": 3, "name": g["titulo"], "item": f"https://costport.pt/guia-{g['slug']}"}]}]
    if faqs:
        limpa = lambda t: _re.sub(r"<[^>]+>", "", t).strip()
        blocos.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": limpa(q), "acceptedAnswer": {"@type": "Answer", "text": limpa(a)}} for q, a in faqs]})
    ldtag = "".join('<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>" for b in blocos)
    body = f"""<main><article class="guia wrap">
<p class="g-crumb"><a href="guias.html">Guias</a></p>
<h1>{g['titulo']}</h1>
<p class="g-meta">CostPort · {data_pt(g['data'])}{(" · atualizado a " + data_pt(g["atualizado"])) if g.get("atualizado") else ""}</p>
{g['corpo']}
{link}
{g.get("_rel","")}
<div class="g-cta"><h2>Quer que vejamos o caso da sua empresa?</h2><p>Uma reunião online de 20 minutos. Sem custo para a empresa.</p><a class="btn" href="index.html#contacto">Marcar reunião</a></div>
</article></main>
"""
    page = HEAD.format(title=g["titulo"] + " · CostPort", desc=g["desc"], canon="guia-" + g["slug"], ld=ldtag, nav=nav(), cta="index.html#contacto") + body + foot() + "</body>\n</html>\n"
    open(f"guia-{g['slug']}.html", "w").write(page)

def guias_index(gs):
    itens = "".join(f'<li><a href="guia-{g["slug"]}.html"><b>{g["titulo"]}</b><span>{g["desc"]}</span><small>{data_pt(g["data"])}</small></a></li>' for g in gs) or "<li><span>Os primeiros guias saem em janeiro de 2027.</span></li>"
    body = f"""<main><section class="guia wrap">
<h1>Guias</h1>
<p class="g-lead">Prazos, renovações e contas para quem trata dos custos fixos de uma empresa.</p>
<ul class="g-list">{itens}</ul>
</section></main>
"""
    page = HEAD.format(title="Guias · CostPort", desc="Guias práticos sobre seguros, energia, telecomunicações e outros custos fixos de empresas em Portugal.", canon="guias", ld="", nav=nav(), cta="index.html#contacto") + body + foot() + "</body>\n</html>\n"
    open("guias.html", "w").write(page)

def sitemap():
    import os, datetime
    hoje = datetime.date.today().isoformat()
    pages = sorted(f for f in os.listdir(".") if f.endswith(".html"))
    urls = []
    for p in pages:
        loc = "https://costport.pt/" + ("" if p == "index.html" else p[:-5])
        urls.append(f"  <url><loc>{loc}</loc><lastmod>{hoje}</lastmod></url>")
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")

if __name__ == "__main__":
    home()
    for s in S:
        service_page(s)
    gs = ler_guias()
    for g in gs:
        outros = [o for o in gs if o is not g]
        outros.sort(key=lambda o: (o.get("servico") != g.get("servico"), o["data"]), reverse=False)
        rel = outros[:3]
        if rel:
            g["_rel"] = '<div class="g-rel"><h2>Guias relacionados</h2><ul>' + "".join(f'<li><a href="guia-{o["slug"]}.html">{o["titulo"]}</a></li>' for o in rel) + "</ul></div>"
        guia_page(g)
    guias_index(gs)
    sitemap()
    print("ok", len(S) + 1, "páginas +", len(gs), "guias")

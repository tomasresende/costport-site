# Guias do site CostPort: como publicar

Cada guia é um ficheiro em `guias_src/<slug>.html`. A primeira linha é um comentário com os metadados:

```
<!--meta {"titulo": "…", "desc": "…(até 155 caracteres)", "data": "2027-01-15", "servico": "seguros"} -->
```

`servico` é um destes: seguros, energia, telecomunicacoes, solar, alarmes, cartao-refeicao, frota.
Depois do comentário vem só o corpo do artigo em HTML simples (`<p>`, `<h2>`, `<h3>`, `<ul>`, `<ol>`, `<table>`, `<strong>`), sem `<html>`, `<head>`, cabeçalho nem rodapé.
O artigo termina com `<p class="g-fontes">Fontes: …</p>`, com links para as fontes oficiais.

Para gerar o site: `python3 build.py`. Isto cria `guia-<slug>.html`, atualiza `guias.html` e o `sitemap.xml`.
Fazer commit e push para `main`; o Netlify publica sozinho.

## Estrutura obrigatória de cada guia (pensada para Google e para motores de IA)
1. Logo a seguir aos metadados, um resumo em 2–3 frases que responde à pergunta do título, dentro de
   `<div class="g-resumo"><p>…</p></div>`. Tem de fazer sentido sozinho (os motores de IA citam blocos curtos e autónomos).
2. Secções com `<h2>` escritos como as perguntas que as pessoas fazem ("Quando tenho de denunciar…?", "Quanto custa…?").
   A primeira frase de cada secção responde à pergunta; o resto explica.
3. Pelo menos 3 números concretos com fonte (estatísticas, limites legais, prazos), cada um com link para a fonte oficial
   na própria frase ou no fim. Pelo menos 1 citação curta e literal de uma fonte oficial (lei, regulador), entre aspas e com a fonte.
   (Base: no estudo GEO, KDD 2024, citar fontes, acrescentar citações e acrescentar estatísticas foram as alterações que mais
   aumentaram a visibilidade nas respostas de motores generativos; encher de palavras-chave não ajudou.)
4. Uma tabela quando houver comparação ou contas (ex.: opção A vs B, valores por nº de trabalhadores).
5. Um exemplo com números de uma empresa fictícia, identificado como "Exemplo".
6. Uma secção "Perguntas frequentes" com 3 a 5 perguntas, cada uma como
   `<details class="g-faq"><summary>Pergunta?</summary><p>Resposta em 1–3 frases.</p></details>`
   (o gerador transforma-as em dados estruturados FAQPage).
7. Dentro do texto, 1 link para a página do serviço (`seguros.html`, etc.) e, se existirem, 1–2 links para outros guias.
8. No fim, `<p class="g-fontes">Fontes: …</p>`.

## Regras de escrita
- Português de Portugal, tom direto, frases curtas. Nada de "neste artigo vamos ver…", nada de enchimento.
- 900 a 1 600 palavras.
- Escrever para quem trata disto numa PME (gerente, financeiro, administrativo), com termos que essa pessoa pesquisa.
- Título com a pergunta ou o problema concreto e, quando fizer sentido, o ano (ex.: "… em 2027").
- Todos os números, prazos legais, limites e taxas têm fonte oficial atual (Diário da República, ERSE, ANACOM, AT, Segurança Social, ASF, DECO só como apoio). Sem fonte, a frase não entra.
- Incluir um exemplo com números (empresa fictícia, dito como exemplo).
- Nada sobre a CostPort que não esteja já no site: não dizer que é mediadora registada na ASF, não nomear parceiros, não prometer poupanças.
- Não copiar texto de outros sites; escrever de raiz.
- Não repetir um tema que já está em `guias_src/`.

## Lista de temas (por ordem; usar o primeiro que ainda não tem ficheiro)
1. prazo-denuncia-seguro-empresa — Seguros da empresa: prazo para denunciar a apólice e quando começar a comparar (seguros)
2. subsidio-refeicao-cartao-2027 — Subsídio de refeição em cartão em 2027: limites e quanto poupa a empresa (cartao-refeicao)
3. fim-contrato-eletricidade-empresa — Fim do contrato de eletricidade da empresa: o que acontece e quando negociar (energia)
4. autoconsumo-solar-empresa — Autoconsumo solar numa empresa: quando compensa (solar)
5. fim-fidelizacao-telecomunicacoes-empresa — Fim da fidelização de telecomunicações na empresa: renegociar ou mudar (telecomunicacoes)
6. seguro-acidentes-trabalho-obrigatorio — Seguro de acidentes de trabalho: o que é obrigatório e como se calcula o prémio (seguros)
7. preco-fixo-ou-indexado-eletricidade-empresa — Preço fixo ou indexado na eletricidade da empresa (energia)
8. alarme-loja-armazem-central — Alarme para lojas e armazéns: com ligação a central ou sem (alarmes)
9. renting-viaturas-empresa-custo-total — Renting de viaturas para empresas: o que conta no custo total (frota)
10. renovacao-energia-meio-do-ano — Renovações de energia a meio do ano: o que verificar antes de assinar (energia)
11. multirriscos-empresarial-coberturas — Multirriscos empresarial: coberturas que costumam faltar (seguros)
12. cartao-refeicao-vs-dinheiro-contas — Cartão refeição ou subsídio em dinheiro: contas para 10, 25 e 50 trabalhadores (cartao-refeicao)

Quando a lista acabar, propor novos temas na mesma linha (prazos, renovações, contas) e acrescentá-los aqui.

## Atualizar guias antigos
Em cada publicação mensal, verificar o guia mais antigo cujos números dependam do ano (limites, taxas, prazos).
Se algum número mudou, corrigir, citar a fonte nova e pôr `"atualizado": "AAAA-MM-DD"` nos metadados.

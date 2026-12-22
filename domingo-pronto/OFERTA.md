# Domingo Pronto: a oferta (fonte da verdade para página, quiz, criativos e Cakto)

Use só os fatos deste arquivo. Se algo não estiver aqui, não afirme.

## Promessa central

**Cozinhe uma vez no domingo e tenha comida de verdade pronta a semana inteira.**
Não é mais um livro de receitas: é o seu domingo planejado minuto a minuto, com o plano montado para a sua casa.

Público: mulheres de 25 a 55+ com rotina corrida, que cozinham para a família ou para si, pedem delivery mais do que gostariam ou "não sabem o que fazer de comida". Celular, Brasil.

## Produto principal: Domingo Pronto – Plano Freezer de 14 dias

- **Preço: R$ 24,90**, pagamento único, Pix ou cartão.
- Entrega: link no e-mail logo após a compra (PDF e planilha).
- Garantia: 7 dias.

O que vem:

1. **O seu plano de 14 dias** (um dos 4 perfis, definido pelo quiz; quem compra recebe os 4):
   - Casal ou mora sozinho (1 a 2 pessoas)
   - Família (3 a 5 pessoas)
   - Marmita do trabalho (almoço de segunda a sexta)
   - Jantar leve (jantares mais leves para a semana)

   Cada plano tem:
   - **Cronograma do domingo minuto a minuto**: 2 domingos, cerca de 2 a 3 horas cada, com a ordem de preparo para forno, fogão e airfryer trabalharem ao mesmo tempo.
   - **Lista de compras por corredor do mercado**.
   - **Mapa do freezer**: o que vai em cada gaveta e a ordem de consumo.
   - Etiquetas para imprimir com nome, data e validade.
2. **Livro com 60 receitas que congelam bem**: 15 proteínas, 10 acompanhamentos, 10 marmitas completas, 8 sopas e caldos, 7 molhos-base, 10 cafés da manhã e lanches.
   Em cada receita: rendimento, tempo, validade no freezer, como reaquecer (micro-ondas, airfryer, fogão), valores nutricionais aproximados (tabela TACO) e selos "sem glúten" e "sem lactose" quando for o caso.
3. **Guia do Congelamento Seguro** (regras do USDA/FSIS, em português simples; ver `CODEX.md`).
4. **Planilha "Quanto eu economizo"** (Google Sheets): a pessoa coloca quanto gasta com delivery e vê a diferença.

## Order bumps (no checkout)

| Bump | Preço | O que é |
|---|---|---|
| Lancheira Congelada | R$ 12,90 | 40 lanches para escola e trabalho que vão do freezer para a lancheira (salgados assados, bolinhos, muffins, sanduíches congeláveis), com o que congela e o que não congela |
| Do Freezer para a Airfryer | R$ 9,90 | 30 receitas pensadas para sair do freezer direto para a airfryer, com tempo e temperatura |

## Upsell (página logo depois da compra, 1 clique)

**+8 Planos de 14 dias: R$ 29,90.** Low carb, vegetariano, sem glúten e sem lactose, econômico, proteico (treino), sopas para o inverno, verão leve, festas e fim de semana.
Recusou: obrigado e entrega normal (sem downsell no teste).

Ticket médio estimado (hipótese a validar): R$ 24,90 + 30% × R$ 12,90 + 25% × R$ 9,90 + 10% × R$ 29,90 ≈ **R$ 34**.

## Regras de texto (valem para tudo)

1. Nada de promessa de emagrecimento, peso ou saúde. "Comer mais leve" e "comida de verdade" pode; "emagreça", "seque" e "desinche" não.
2. Nada de "nutricionista", CRN ou credencial: não temos.
3. Sem depoimento, número de clientes ou "de/por" inventados. Sem contador de escassez falso.
4. Economia é sempre **estimativa**, calculada a partir das respostas da pessoa, e escrita como estimativa.
5. Nada de nomes de método, textos ou fotos dos concorrentes.

## O quiz (página de entrada dos anúncios)

Título da página: "Monte o seu Domingo Pronto em 1 minuto".

Tela 0: "Responda 8 perguntas e receba o seu plano de 14 dias para cozinhar uma vez e comer a semana toda." Botão: "Começar".

1. Quantas pessoas comem em casa? · Só eu · 2 pessoas · 3 ou 4 · 5 ou mais
2. Qual refeição mais te dá trabalho? · Almoço/marmita · Jantar · Lanche das crianças · Todas
3. Quanto você gasta por semana com delivery ou comida pronta? · Quase nada · Até R$ 100 · R$ 100 a R$ 250 · Mais de R$ 250
4. Quanto tempo você teria no domingo (ou no seu dia livre)? · 1 hora · 2 horas · 3 horas ou mais
5. O que você mais quer agora? · Comer melhor · Economizar · Ter tempo livre · Comer mais leve
6. Alguma restrição? · Nenhuma · Sem glúten · Sem lactose · Como pouca carne
7. O que você tem em casa? (múltipla) · Congelador da geladeira · Freezer separado · Airfryer · Forno
8. Como você se vira na cozinha? · Estou começando · Me viro bem · Amo cozinhar

Tela de carregamento (3 s): "Montando o seu cronograma de domingo...", "Calculando a lista de compras...", "Organizando o seu freezer...".

**Resultado**
- Perfil pelas respostas 1 e 2: 1 pessoa ou 2 → "Casal/Sozinho"; resposta 2 = almoço → "Marmita do trabalho"; resposta 5 = comer mais leve → "Jantar leve"; 3 ou mais pessoas → "Família". (Prioridade: Marmita > Jantar leve > Família > Casal/Sozinho.)
- Título: "Seu plano: Domingo Pronto [perfil]".
- Linha 1: "[P] porções prontas em cerca de [H] horas de domingo." (P e H por perfil: Casal/Sozinho 14 porções em cerca de 2 h; Família 24 porções em cerca de 3 h; Marmita 10 marmitas em cerca de 2 h; Jantar leve 12 porções em cerca de 2 h.) Esses números têm de bater com os cronogramas do PDF.
- Linha 2 (só se a resposta 3 não for "quase nada"): "Economia estimada: até R$ [X] por mês." X = ponto médio da faixa (50, 175 ou 300) × 4 × 0,6, arredondado para baixo na dezena (R$ 120, R$ 420 ou R$ 720). Logo abaixo, em letra pequena: "Estimativa com base nas suas respostas, considerando que a mesma refeição feita em casa custa em média 40% do delivery." Se a resposta 3 for "quase nada", trocar a linha por "Você cozinha 1 vez em vez de 7".
- Prévia: dias 1 a 3 do cardápio legíveis, dias 4 a 14 e a lista de compras desfocados, com cadeado.
- "O que vem no Domingo Pronto" (lista curta com ✓) e preço **R$ 24,90**, botão "Quero meu Domingo Pronto".
- Linha embaixo do botão: "Pix ou cartão · PDF no e-mail na hora · 7 dias de garantia".
- Aviso discreto: "Plano de organização de refeições. Não substitui orientação de nutricionista ou médico."
- FAQ curto: Funciona com o congelador da geladeira? (sim, com o mapa para pouco espaço) · Preciso de airfryer? (não) · Quanto tempo dura no freezer? (cada receita traz a validade; em geral 2 a 3 meses para pratos prontos) · Como recebo? (link no e-mail) · E se eu não gostar? (7 dias de garantia).

O plano completo de cada perfil está no produto pago. O quiz não promete nada que o PDF não entregue.

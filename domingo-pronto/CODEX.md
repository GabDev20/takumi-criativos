# Tarefa para o Codex: Domingo Pronto (produto, quiz, páginas e criativos) · 22/12/2026

Repositório `GabDev20/takumi-criativos`, branch `claude/domingo-pronto`, pasta `domingo-pronto/`.
Leia antes, nesta ordem: `OFERTA.md` (os fatos, use só eles), `CRIATIVOS.md` (roteiros) e `MODELAGEM.md` (contexto).
Faça na ordem das prioridades. **Se o limite de tokens estiver perto, pare ao fim da prioridade em curso, faça commit do que estiver pronto e liste o que faltou.** Commit ao fim de cada prioridade.

## Identidade

- Marca: **Domingo Pronto**. Tom: cozinha de casa, prático, gentil, sem exagero.
- Cores: creme `#FFF8EE` (fundo), tinta `#1E2A2F` (texto), tomate `#E8613C` (botão e destaque), gelo `#DCEFF5` (freezer), sálvia `#5E8B6A` (selos e ✓).
- Fontes (Google Fonts, embutir nos PDFs): Poppins 800 para títulos, Inter para texto.
- Nenhum nome, foto, texto ou método dos concorrentes. Nada de "nutricionista", depoimento, número de clientes ou "de/por".

## Prioridade 1: produto principal (o que o cliente recebe)

Saída em `out/produto/`:

1. `domingo-pronto.pdf` (A4, legível no celular, com índice clicável):
   - Capa, "Como usar em 3 passos", Guia do Congelamento Seguro (texto abaixo, sem mudar o conteúdo).
   - **4 planos** (Casal/Sozinho, Família, Marmita do trabalho, Jantar leve). Cada um com:
     - cardápio dos 14 dias;
     - **cronograma de cada um dos 2 domingos, minuto a minuto**, em linha do tempo com 3 trilhas (forno, fogão, airfryer ou bancada);
     - lista de compras por corredor (hortifrúti, açougue, mercearia, laticínios, congelados), com quantidades;
     - mapa do freezer (o que vai em cada gaveta e a ordem de consumo).
   - Porções e tempos **iguais aos do quiz**: Casal/Sozinho 14 porções em cerca de 2 h; Família 24 em cerca de 3 h; Marmita 10 marmitas em cerca de 2 h; Jantar leve 12 porções em cerca de 2 h. Confira somando os tempos ativos de cada cronograma: se não couber, ajuste o cardápio, nunca o número.
   - **60 receitas**: 15 proteínas, 10 acompanhamentos, 10 marmitas completas, 8 sopas e caldos, 7 molhos-base, 10 cafés da manhã e lanches.
     Em cada uma: rendimento, tempo, ingredientes, modo de preparo, como congelar, validade no freezer, como reaquecer (micro-ondas, airfryer com temperatura e tempo, fogão), valores nutricionais aproximados por porção (base TACO, escrito "aproximado") e selos "sem glúten" e "sem lactose" quando for o caso.
     Ingredientes comuns de mercado no Brasil. **Não use** o que congela mal: folhas cruas, maionese, ovo cozido inteiro, batata cozida em pedaços, molhos com creme de leite.
2. `etiquetas.pdf`: folha A4 de etiquetas (nome, data de preparo, consumir até).
3. `planilha-economia.xlsx`: a pessoa digita quanto gasta por semana com delivery e quantas refeições pede; a planilha mostra o gasto do mês e a estimativa da mesma comida feita em casa (40% do delivery, editável), com a fórmula visível.
4. `previa/`: PNG das páginas 1, cronograma de um domingo, 1 receita e lista de compras, para o quiz e os criativos.

### Guia do Congelamento Seguro (texto pronto)

Base: USDA FSIS, "Freezing and Food Safety" e "Leftovers and Food Safety".

1. **Esfrie rápido.** Comida pronta não deve ficar fora da geladeira por mais de 2 horas (1 hora em dia muito quente). Divida em potes rasos para esfriar mais depressa.
2. **Congele logo.** Se a comida foi para a geladeira, congele em até 3 a 4 dias.
3. **Freezer a -18 °C ou menos.** Em congelador de geladeira de uma porta, que costuma ser menos frio, consuma em até 1 mês e siga o manual da sua geladeira.
4. **Etiquete tudo:** nome, data de preparo e "consumir até".
5. **Prazos de melhor qualidade:** pratos prontos, sopas e ensopados, 2 a 3 meses; carne cozida, 2 a 3 meses; frango cozido, até 4 meses; peixe, prefira em até 1 mês. O congelamento mantém a comida segura; o prazo é de sabor e textura.
6. **Descongele do jeito certo:** na geladeira de um dia para o outro, no micro-ondas (e aqueça na hora) ou aqueça direto do congelado, que leva cerca de 1,5 vez o tempo. Nunca descongele na pia, em temperatura ambiente.
7. **Reaqueça bem:** até ficar quente por inteiro, soltando vapor (74 °C se você tiver termômetro).
8. **Recongelar:** o que foi descongelado na geladeira e não foi aquecido pode voltar ao freezer, com alguma perda de textura. O que ficou fora da geladeira por mais de 2 horas, não.

Aceite: PDF abre, índice clicável, 60 receitas contadas, 4 planos com 2 cronogramas cada, sem texto cortado (renderize 6 páginas aleatórias para conferir).

## Prioridade 2: quiz (destino dos anúncios) e páginas de acesso

1. `out/quiz/index.html`: página única, celular primeiro, menos de 70 KB de HTML. Use a estrutura e o estilo de `contagem/quiz/index.html` (telas, barra de progresso, carregamento, resultado), com a identidade acima.
   - Perguntas, lógica de perfil, cálculo da economia, textos do resultado e FAQ: **exatamente** os de `OFERTA.md`.
   - Prévia: dias 1 a 3 do cardápio legíveis e o resto desfocado (CSS `filter: blur`), com cadeado; imagens de `out/produto/previa/`.
   - Botão de compra: `https://pay.cakto.com.br/34c8qxy_1524769` (repasse a query string, ver abaixo).
   - Copie **sem alterar**, de `kit-natal/out/lovable/index.html`: o script do Meta Pixel (`fbq('init','1579712183467308')`), o script que repassa a query string (UTMs) para os links da Cakto e `<script src="https://api.cakto.com.br/api/product/checkout/tracker.js" async></script>`.
   - Eventos: `PageView` ao abrir; `ViewContent` ao mostrar o resultado; `InitiateCheckout` no clique do botão de compra.
   - Aceite: Playwright em 390x844 sem rolagem horizontal, botão visível no resultado sem rolar demais; salve `out/quiz/print-mobile.png` (página do resultado inteira).
2. `out/acesso/`: 4 páginas simples de entrega com os links de download, para publicar em `egk-7d2294.lovable.app/domingo-pronto/acesso`, `/acesso-lancheira`, `/acesso-airfryer` e `/acesso-8-planos` (esses são os links já cadastrados na Cakto).
3. `out/upsell/index.html`: página de oferta pós-compra do "+8 Planos de 14 dias" (R$ 29,90), com um bloco comentado `<!-- COLE AQUI O BOTÃO DE UPSELL DA CAKTO -->` e o link "Não, obrigado" para a página de acesso.

## Prioridade 3: 6 estáticos (3 ângulos × 2 formatos)

Gere `A-E`, `B-E` e `C-E` de `CRIATIVOS.md` em 1080x1350 (feed) e 1080x1920 (stories, 250 px livres no topo e na base), em `out/criativos/estaticos/`.
Fotos realistas geradas por IA (cozinha de casa, luz natural, sem rosto, sem marca), título com no mínimo 64 px, pouco texto pequeno. Folha de contato `contato.png` para revisão.

## Prioridade 4: 3 vídeos

Gere `A-V`, `B-V` e `C-V` de `CRIATIVOS.md` em `out/criativos/videos/`, 1080x1920, 30 fps, H.264, 25 a 40 s.
- Imagens de apoio: vídeos do Pexels (licença livre para uso comercial) de preparo, potes indo ao freezer, airfryer, prato servido. Sem rosto em destaque.
- Narração: deixe os textos de narração prontos em `out/criativos/videos/voz/<nome>.txt` para o Gabriel gerar no ElevenLabs (voz feminina pt-BR); quando os `.mp3` existirem, junte com o mesmo método de `contagem/src/mux_voz.sh`.
- Legenda palavra a palavra, caixa alta, palavra ativa em amarelo, sempre entre 250 px e 1670 px de altura (reaproveite `contagem/src/palavras_whisper.py` e `contagem/src/videos.py`).
- Primeiro quadro já com o texto do gancho (vira a miniatura). Folha de quadros a cada 2 s: `<nome>-quadros.png`.

## Prioridade 5: bumps e upsell (entregáveis)

Em `out/produto/`: `lancheira-congelada.pdf` (40 lanches), `freezer-airfryer.pdf` (30 receitas, tempo e temperatura para ir do congelado à airfryer) e `mais-8-planos.pdf` (8 planos no mesmo formato da prioridade 1), seguindo as mesmas regras de receita e o guia de congelamento.

## Regras que não podem ser quebradas

1. Nada de promessa de emagrecimento, peso ou saúde; nada de credencial; nada de depoimento ou número inventado.
2. Economia é sempre estimativa e aparece escrita como estimativa.
3. Não faça deploy e não mexa em Lovable, Cakto ou Meta. Só gere arquivos e faça commit.

## Ao terminar

`git add domingo-pronto/out domingo-pronto/src`, commit descritivo no branch `claude/domingo-pronto`, push. Responda com o que ficou pronto, o que faltou e os caminhos dos arquivos.

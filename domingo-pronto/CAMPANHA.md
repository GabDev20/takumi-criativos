# Domingo Pronto: Cakto e campanha Meta

## Cakto (criado em 22/12/2026)

| Produto | Preço | ID | Checkout |
|---|---|---|---|
| Domingo Pronto – Plano Freezer de 14 dias (principal) | R$ 24,90 | 9fe1baa9-e233-46c2-ad7d-864001ad1b28 | https://pay.cakto.com.br/34c8qxy_1524769 |
| Lancheira Congelada (bump 1) | R$ 12,90 | cb95e48a-ee2b-43f9-b883-7d12f1dd25bf | https://pay.cakto.com.br/photaii_1524785 |
| Do Freezer para a Airfryer (bump 2) | R$ 9,90 | 84a5f78a-ebea-4418-8ef2-c2e3eb29aed1 | https://pay.cakto.com.br/36didqv_1524793 |
| +8 Planos de 14 dias (upsell) | R$ 29,90 | 7b6079bd-cdaa-440f-9b97-8220c06b7b09 | https://pay.cakto.com.br/4w4ubq6_1524799 |

Feito:
- Os 2 order bumps estão no checkout do principal, **sem pré-seleção** (pré-marcar aumenta reembolso e reclamação).
- Pixel `1579712183467308` cadastrado no principal (só navegador por enquanto).
- Entrega "acesso por e-mail" com os links planejados `egk-7d2294.lovable.app/domingo-pronto/acesso…`.
- Campo de cupom desligado no principal; confirmação de e-mail ligada.

Falta antes de ligar a verba:
1. Publicar as 4 páginas de acesso (saem da prioridade 2 do `CODEX.md`). Sem elas, quem comprar recebe um link quebrado.
2. Token da API de Conversões no pixel (Cakto → produto → Configurar Pixel → Ativar). Sem ele, compra por Pix pode não chegar ao Meta.
3. Upsell: ligar "página de obrigado personalizada ou upsell" apontando para a página de upsell, só depois que ela existir.
4. Página de vendas do produto = URL do quiz; imagem do produto = capa do PDF.
5. Uma compra de teste feita por você, conferindo e-mail de entrega e evento Purchase no Gerenciador de Eventos.

## Campanha de teste (playbook, conta CA - Takumi)

- **Conta:** CA - Takumi (act 1816688755941621). Nenhuma outra conta.
- **Campanha:** `DOMINGO PRONTO | Teste | Compra | CBO 50`, objetivo **Vendas**, conversão no site, evento **Compra** do pixel `1579712183467308`.
- **Orçamento:** R$ 50/dia na campanha (suposição: meio da faixa de R$ 40–60 do playbook, já que o valor não foi escolhido). Lance: maior volume, sem limite.
- **Conjunto único:** `BR | 25-65+ | aberto`. Brasil, 25 a 65+, todos os gêneros, sem interesses, público Advantage+ e posicionamentos Advantage+. Atribuição: 7 dias após o clique ou 1 dia após a visualização.
- **Anúncios (6):** `A-V`, `A-E`, `B-V`, `B-E`, `C-V`, `C-E`, com os textos de `CRIATIVOS.md`, botão "Saiba mais", destino = quiz.
- **Parâmetros de URL** (sem "?" no começo):
  `utm_source=FB&utm_campaign={{campaign.name}}&utm_medium={{adset.name}}&utm_content={{ad.name}}&utm_term={{placement}}`
- A campanha nasce **pausada**. Só liga quando PageView, ViewContent e InitiateCheckout disparam no quiz e Purchase chega pela Cakto.

## Régua (do playbook)

- **Anúncio:** gastou R$ 25 (1× o ticket) sem nenhum início de checkout → pausar. Gastou R$ 68 (2× o ticket médio estimado de R$ 34) sem venda → pausar.
- **Oferta:** R$ 150 gastos sem venda → diagnosticar:
  - CTR do link abaixo de 1%: problema de criativo; 1 rodada de ângulos novos do backlog.
  - CTR bom e pouca gente terminando o quiz: problema no quiz.
  - Muitos inícios de checkout e nenhuma venda: problema de checkout ou preço.
- Duas rodadas sem venda: matar a oferta.
- **Escala:** custo por compra abaixo de 80% do ticket médio líquido por 3 dias seguidos → +20% a 30% de orçamento a cada 48 h. Ângulo vencedor ganha campanha própria; entram 2 ângulos novos por semana.
- **Teto:** custo por compra sobe 3 dias seguidos depois de um aumento → voltar ao último orçamento bom e escalar por ângulo novo.
- **Não editar anúncio que está rodando.** Mudança é anúncio novo.

from planos import *
plano("casal", "Casal / Sozinho", "1 a 2 pessoas", 2, "Jantar", 14, 2, 7,
  [([("escondidinho",1),("frango-curry",1),("sopa-lentilha",1)],[("arroz",1)]),
   ([("sobrecoxa",1),("lasanha-abobrinha",1),("caldo-feijao",1)],[("arroz-integral",1)])],
  {"frango-curry":"arroz","sobrecoxa":"arroz-integral+salada fresca feita na hora","escondidinho":"salada fresca feita na hora","lasanha-abobrinha":"salada fresca feita na hora"},
  obs="Mora sozinho? As 14 porções do domingo dão almoço e jantar por 7 dias. Em casal, dão 7 jantares para 2.")
plano("familia", "Família", "3 a 5 pessoas", 4, "Jantar", 24, 3, 6,
  [([("almondegas",1),("carne-panela",1),("arroz-forno",1)],[("arroz",2),("feijao",1),("pure-abobora",1)]),
   ([("lombo-laranja",1),("frango-molho",1),("quibe-assado",1)],[("arroz",2),("lentilha-refogada",1),("farofa",1),("pure-abobora",1)])],
  {"almondegas":"arroz+feijao","carne-panela":"arroz+pure-abobora","arroz-forno":"salada fresca feita na hora","lombo-laranja":"arroz+farofa","frango-molho":"arroz+lentilha-refogada","quibe-assado":"pure-abobora+salada fresca feita na hora"},
  livre="Noite livre: dia de cozinhar de novo ou de comer o que sobrou na geladeira.",
  obs="Conta feita para 4 pessoas por jantar. Em 3, sobra 1 porção por noite para a marmita do dia seguinte. Em 5, complete com arroz e salada frescos.")
plano("marmita", "Marmita do trabalho", "almoço de segunda a sexta", 2, "Almoço", 10, 2, 5,
  [([("frango-integral",1),("carne-arroz-feijao",1)],[]),([("frango-batatadoce",1),("almondega-arroz",1)],[])],{},
  livre="Fim de semana livre.",
  obs="As 10 marmitas do domingo dão o almoço de segunda a sexta para 2 pessoas. Para 1 pessoa, dão 2 semanas de almoço: faça um domingo sim, outro não.")
plano("leve", "Jantar leve", "jantares mais leves para a semana", 2, "Jantar", 12, 2, 6,
  [([("creme-abobora",1),("peixe-crosta",1),("lasanha-abobrinha",1)],[("arroz",1)]),
   ([("caldo-verde",1),("frango-mostarda",1),("sopa-legumes",1)],[("legumes-assados",1)])],
  {"peixe-crosta":"arroz+salada fresca feita na hora","frango-mostarda":"legumes-assados","creme-abobora":"ovo mexido feito na hora","lasanha-abobrinha":"salada fresca feita na hora"},
  livre="Noite livre: jantar fora, sobras ou o que a casa quiser.",
  obs="6 jantares para 2 pessoas por semana. Mora sozinho? As 12 porções dão 12 jantares.")

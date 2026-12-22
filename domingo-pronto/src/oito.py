"""Upsell: +8 planos de 14 dias."""
import extras
from planos import *
SF = "salada fresca feita na hora"; LV = "Noite livre: jantar fora, sobras ou o que a casa quiser."
plano("lowcarb","Low carb","pratos com menos carboidrato: sem arroz, massa ou batata nos principais",2,"Jantar",12,2,6,
  [([("x-frango-couveflor",1),("x-lasanha-berinjela",1),("iscas",1)],[]),
   ([("lasanha-abobrinha",1),("frango-mostarda",1),("x-peixe-legumes",1)],[("arroz-couveflor",1)])],
  {"x-frango-couveflor":SF,"x-lasanha-berinjela":SF,"iscas":SF,"lasanha-abobrinha":SF,"frango-mostarda":"arroz-couveflor","x-peixe-legumes":SF},livre=LV,
  obs="6 jantares para 2 pessoas por semana. O carboidrato de cada porção está na receita, para você comparar.")
plano("vegetariano","Vegetariano","sem carne, frango ou peixe; leva ovos e laticínios",2,"Jantar",14,2,7,
  [([("x-curry-graobico",1),("x-berinjela-lentilha",1),("creme-abobora",1)],[("arroz",1)]),
   ([("x-feijao-legumes",1),("x-panqueca-espinafre",1),("sopa-lentilha",1)],[("arroz-integral",1)])],
  {"x-curry-graobico":"arroz","x-berinjela-lentilha":SF,"creme-abobora":"ovo mexido feito na hora","x-feijao-legumes":"arroz-integral","x-panqueca-espinafre":SF},
  obs="7 jantares para 2 pessoas por semana. Mora sozinho? As 14 porções dão almoço e jantar por 7 dias.")
plano("semgluten","Sem glúten e sem lactose","receitas sem trigo e sem leite na lista de ingredientes",2,"Jantar",14,2,7,
  [([("carne-moida",1),("x-peixe-coco",1),("frango-curry",1)],[("arroz",1),("feijao",1)]),
   ([("sobrecoxa",1),("x-picadinho",1),("caldo-feijao",1)],[("arroz",1),("legumes-assados",1)])],
  {"carne-moida":"arroz+feijao","x-peixe-coco":SF,"frango-curry":SF,"sobrecoxa":"arroz+legumes-assados","x-picadinho":SF},
  obs="Os selos consideram os ingredientes da lista. Em caso de alergia ou doença celíaca, confira o rótulo de todo industrializado e cuide da contaminação cruzada na cozinha.")
plano("economico","Econômico","ingredientes simples: ovos, sardinha, lentilha, fubá e mandioca",2,"Jantar",14,2,7,
  [([("x-torta-sardinha",1),("x-polenta-carne",1),("caldo-feijao",1)],[]),
   ([("x-frango-mandioca",1),("x-omelete-forno",1),("sopa-lentilha",1)],[("arroz",1)])],
  {"x-torta-sardinha":SF,"x-polenta-carne":SF,"x-frango-mandioca":SF,"x-omelete-forno":"arroz"},
  obs="Compre os legumes da época e os secos em pacote grande. O preço muda por cidade: anote o seu na planilha de economia.")
plano("proteico","Proteico (treino)","pratos com carne, frango, peixe e grãos em porções maiores de proteína",2,"Jantar",14,2,7,
  [([("x-chili-carne",1),("frango-curry",1),("iscas",1)],[("arroz-integral",1)]),
   ([("sobrecoxa",1),("frango-mostarda",1),("x-peixe-graobico",1)],[("arroz-integral",1)])],
  {"x-chili-carne":SF,"frango-curry":"arroz-integral","iscas":"arroz-integral+"+SF,"sobrecoxa":"arroz-integral","x-peixe-graobico":SF,"frango-mostarda":SF},
  obs="A proteína de cada porção está na receita, calculada pela TACO. Ajuste a quantidade ao seu dia.")
plano("sopas","Sopas para o inverno","uma sopa ou caldo quente por noite",2,"Jantar",14,2,7,
  [([("canja",1),("caldo-verde",1),("creme-abobora",1)],[]),([("caldo-mandioca",1),("x-creme-milho",1),("sopa-lentilha",1)],[])],
  {"creme-abobora":"ovo mexido feito na hora"},
  obs="7 jantares para 2 pessoas por semana. Deixe sempre 2 dedos livres no pote: caldo aumenta de volume no freezer.")
plano("verao","Verão leve","peixe, frango com limão e legumes para os dias quentes",2,"Jantar",12,2,6,
  [([("peixe-crosta",1),("x-frango-limao",1),("lasanha-abobrinha",1)],[("arroz",1)]),
   ([("x-peixe-legumes",1),("x-almondega-frango",1),("x-omelete-forno",1)],[("arroz",1)])],
  {"peixe-crosta":"arroz","x-frango-limao":SF,"x-omelete-forno":SF,"x-peixe-legumes":"arroz","x-almondega-frango":"arroz","lasanha-abobrinha":SF},livre=LV,
  obs="Pratos que combinam com salada fresca. Em dia muito quente, a comida pronta não pode ficar mais de 1 hora fora da geladeira.")
plano("festas","Festas e fim de semana","pratos para receber, para 4 pessoas, de quinta a domingo",4,"Almoço ou jantar",16,3,4,
  [([("x-empadao",1),("x-pernil",1)],[("x-arroz-festa",1),("farofa",1)]),
   ([("x-bobo-frango",1),("lombo-laranja",1)],[("arroz",2),("farofa",1)])],
  {"x-empadao":SF,"x-pernil":"x-arroz-festa+farofa","x-bobo-frango":"arroz","lombo-laranja":"arroz+farofa"},
  livre="Dia livre: use um pote do seu outro plano.",quando=(3,4,5,6),
  obs="4 refeições para 4 pessoas por semana. Vai receber mais gente? Junte dois pratos na mesma mesa: são 8 porções de cada.")

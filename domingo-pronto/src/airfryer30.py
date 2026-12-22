"""Do Freezer para a Airfryer: 30 receitas. air = (temperatura, tempo do congelado, no meio do caminho, sem airfryer)."""
from base import *
CATS.update(afr="Frango", aca="Carnes", ape="Peixes", ave="Legumes e acompanhamentos", apt="Petiscos e pães")
i("asa", "coxinha da asa de frango", [213, 18.1, 0, 15.1], A, fl="c"); i("bife", "bifes finos de alcatra", 369, A, fl="c"); i("lombocubo", "lombo de porco em cubos de 2 cm", 433, A, fl="c")
BAND = "Congele em bandeja forrada, sem encostar, por 2 horas. Depois junte em saco, sem ar."; CRU = "Vai cru para o freezer. "
V = "Vire na metade."; O = "Forno a 200 °C por "
def a(id, nome, cat, n, un, ing, modo, air, cong, val="3 meses", dica="", **k):
    x = Rec("a-" + id, nome, cat, n, ing, modo, "massa", cong, val, un=un, dica=dica, mi="-", af=f"{air[0]} °C por {air[1]} min", fg="-", **k); x.air = air; return x
P4 = "porções"; U = "unidades"
# ============ FRANGO (8)
a("tiras-flocao","Tiras de frango com crosta de flocão","afr",6,P4,"900 g peito;em tiras|2 un ovo|1.5 xic milharina|1 cc paprica|1.5 cc sal|2 cs azeite|1 un limao;só o suco","""
B6 Tempere o frango com o limão e o sal.
B16 Misture o flocão, a páprica e o azeite. Passe as tiras no ovo batido e depois no flocão, apertando.
B3 Arrume na bandeja sem encostar.""",(190,"14 a 16",V,O+"25 a 28 min"),CRU+BAND)
a("coxinha-asa","Coxinha da asa com mel e mostarda","afr",4,P4,"1 kg asa|2 cs mel|2 cs mostarda|3 dente alho;amassado|1 cs azeite|1.5 cc sal","""
B8 Misture o mel, a mostarda, o alho, o azeite e o sal e envolva o frango.
B4 Arrume na bandeja sem encostar.""",(180,"28 a 32","Vire na metade. Nos 3 min finais, suba para 200 °C para dourar.",O+"50 a 55 min"),CRU+BAND,"3 meses","Com osso leva mais tempo: abra uma e confira se não há parte rosada junto ao osso.")
a("espeto-frango","Espetinho de frango com pimentão","afr",8,U,"800 g peito;em cubos de 2 cm|1 un pimentao;em quadrados|1 un cebola;em pétalas|2 cs azeite|1 cc paprica|1.5 cc sal|1 un limao;só o suco","""
B7 Tempere o frango com o limão, o azeite, a páprica e o sal.
B14 Monte 8 espetos curtos, que caibam na sua airfryer, alternando frango, pimentão e cebola.""",(190,"17 a 20",V,O+"28 a 32 min"),CRU+BAND,"3 meses","Deixe os espetos de madeira 20 min na água antes de montar, para não queimarem.")
a("rolinho-frango","Rolinho de frango com queijo e cenoura","afr",8,U,"800 g peito;em 8 filés finos|100 g minas;em 8 palitos|1 un cenoura;em palitos finos|1.5 cc sal|2 cs azeite|1 cc oregano|0.5 xic rosca","""
B7 Tempere os filés com o sal e o orégano.
B16 Recheie com o queijo e a cenoura, enrole apertado e prenda com palito. Pincele o azeite e passe na farinha de rosca.""",(180,"24 a 27",V,O+"38 a 42 min"),CRU+BAND,"2 meses","Conte os palitos ao servir.")
a("burger-frango","Hambúrguer de frango com cenoura","afr",8,U,"900 g frangomoido|1 un cenoura;ralada fina|0.5 un cebola;ralada e espremida|0.5 xic aveia|1.5 cc sal|2 cs salsinha;picada","""
B8 Misture tudo até dar liga.
B10 Modele 8 hambúrgueres de 1,5 cm de altura e separe com papel-manteiga.""",(180,"16 a 18",V,O+"28 a 30 min"),CRU+"Congele separados por papel-manteiga e depois junte em saco, sem ar.")
a("cubos-iogurte","Cubos de frango com curry e iogurte","afr",4,P4,"700 g sobrecoxa;em cubos de 3 cm|0.5 xic iogurte|1 cs curry|2 dente alho;amassado|1.5 cc sal|1 un limao;só o suco","""
B8 Misture o iogurte, o curry, o alho, o limão e o sal e envolva o frango.
B4 Espalhe em bandeja forrada, sem encostar.""",(190,"18 a 20","Solte os cubos e mexa aos 8 min.",O+"30 a 35 min"),CRU+BAND,"3 meses","O iogurte aqui é só tempero: não separa ao congelar.")
a("almondega-frango","Almôndega de frango com aveia","afr",30,U,"800 g frangomoido|0.75 xic aveia|1 un ovo|1 un cebola;ralada e espremida|3 cs salsinha;picada|1.5 cc sal|1 cs azeite","""
B7 Misture tudo até dar liga.
B15 Modele 30 bolinhas e arrume na bandeja.""",(180,"13 a 15","Sacuda o cesto aos 7 min.",O+"22 a 25 min"),CRU+BAND)
a("parmegiana","Filé de frango à parmegiana","afr",6,P4,"900 g peito;em 6 filés finos|2 un ovo|1.25 xic rosca|1.5 cc sal|2 cs azeite|1 xic passata|1.5 xic mucarela|1 cc oregano","""
B7 Tempere os filés com o sal.
B15 Passe no ovo batido e na farinha de rosca, aperte bem e regue com o azeite.
B4 Congele a passata temperada com o orégano e o queijo em saquinhos separados.""",(190,"15 a 17","Vire na metade. Cubra com o molho e o queijo e volte por mais 3 min.",O+"28 a 30 min, com molho e queijo nos 6 min finais"),CRU+BAND,"3 meses","Molho só no final: a casquinha continua crocante.")
# ============ CARNES (6)
a("kafta","Kafta no espeto","aca",10,U,"1 kg patinho|1 un cebola;ralada e espremida|0.5 maço salsinha;picada|2 cc cominho|1.5 cc sal|1 cs azeite","""
B8 Misture tudo e sove até dar liga.
B12 Modele 10 rolinhos em volta de espetos curtos.""",(190,"14 a 16",V,O+"24 a 26 min"),CRU+BAND)
a("mini-bolo-carne","Mini bolo de carne","aca",12,U,"900 g patinho|1 un cenoura;ralada fina|1 un cebola;ralada e espremida|0.75 xic aveia|1 un ovo|1.5 cc sal|3 cs extrato","""
B9 Misture a carne, a cenoura, a cebola, a aveia, o ovo e o sal.
B7 Distribua em 12 forminhas de silicone e pincele o extrato por cima.
f20 Asse a 190 °C por 20 min.
B3 Escorra o caldo, espere amornar e desenforme.""",(170,"12 a 14","Não precisa virar.","Forno a 180 °C por 20 a 25 min"),"Já vai assado. "+BAND)
a("almondega-queijo","Almôndega recheada com queijo","aca",20,U,"900 g patinho|120 g minas;em 20 cubinhos|1 un cebola;ralada e espremida|1 un ovo|0.5 xic rosca|1.5 cc sal|2 cs salsinha;picada","""
B7 Misture a carne, a cebola, o ovo, a farinha de rosca, o sal e a salsinha.
B18 Modele 20 bolas com um cubinho de queijo no meio, fechando bem.""",(180,"16 a 18","Sacuda o cesto aos 8 min.",O+"26 a 28 min"),CRU+BAND)
a("milanesa","Bife à milanesa","aca",6,P4,"750 g bife|2 un ovo|1.5 xic rosca|1.5 cc sal|2 dente alho;amassado|2 cs azeite","""
B6 Tempere os bifes com o alho e o sal.
B14 Passe no ovo batido e na farinha de rosca, aperte bem e regue com o azeite.""",(200,"11 a 13",V,O+"20 a 22 min"),CRU+"Congele separados por papel-manteiga e depois junte em saco, sem ar.")
a("lombo-limao","Cubos de lombo com limão e alho","aca",6,P4,"1 kg lombocubo|2 un limao;só o suco|4 dente alho;amassado|1 cs azeite|1.5 cc sal|1 cc paprica","""
B9 Misture tudo.
B4 Espalhe em bandeja forrada, sem encostar.""",(190,"20 a 22","Solte os cubos e mexa aos 8 min.",O+"35 a 38 min"),CRU+BAND)
a("espeto-carne","Espetinho de carne com cebola","aca",8,U,"800 g acem;macio, em cubos de 2 cm|2 un cebola;em pétalas|2 cs azeite|1.5 cc sal|1 cc chimi","""
B6 Tempere a carne com o azeite, o sal e o chimichurri.
B13 Monte 8 espetos curtos, alternando carne e cebola.""",(200,"15 a 17",V,O+"25 a 28 min"),CRU+BAND,"3 meses","Peça ao açougueiro a parte mais macia do acém ou use alcatra em cubos.")
# ============ PEIXES (4)
a("palito-peixe","Palitos de peixe empanados","ape",4,P4,"600 g peixe;em tiras de 2 cm|1 un ovo|1 xic rosca|1 un limao;só o suco|1 cc sal|1 cc paprica|2 cs azeite","""
B6 Seque o peixe com papel-toalha e tempere com o limão e o sal.
B13 Misture a farinha de rosca, a páprica e o azeite. Passe o peixe no ovo e na farinha, apertando.""",(190,"12 a 14","Vire com cuidado aos 7 min.",O+"20 a 22 min"),CRU+BAND,"1 mês")
a("bolinho-peixe","Bolinho de peixe com batata","ape",20,U,"500 g peixe|2 un batata;em cubos|1 un ovo|0.5 un cebola;ralada e espremida|3 cs salsinha;picada|1.5 cc sal|0.75 xic rosca","""
s15 Cozinhe a batata em água até ficar bem macia.
S7 Cozinhe o peixe em frigideira tampada até desfazer em lascas e escorra a água.
B19 Amasse a batata até virar purê e misture com o peixe, o ovo, a cebola, a salsinha e o sal. Modele 20 bolinhos e passe na farinha de rosca.""",(190,"13 a 15","Sacuda o cesto aos 7 min.",O+"22 a 24 min"),"Espere esfriar por inteiro. "+BAND,"1 mês")
a("bolinho-sardinha","Bolinho de sardinha com aveia","ape",16,U,"4 lata sardinha|0.75 xic aveia|2 un ovo|1 un cebola;ralada e espremida|3 cs salsinha;picada|0.5 cc sal|1 un limao;só o suco","""
B8 Amasse a sardinha e misture com todo o resto. Espere 5 min para a aveia hidratar.
B11 Modele 16 bolinhos achatados.""",(180,"13 a 15",V,O+"20 a 22 min"),CRU+BAND,"1 mês")
a("papelote","Peixe no papelote com legumes","ape",4,P4,"600 g peixe;em 4 filés|1 un abobrinha;em tiras finas|1 un cenoura;em tiras finas|1 un tomate;sem sementes, em tiras|2 cs azeite|1 cc sal|1 un limao;só o suco","""
B10 Corte os legumes em tiras finas e tempere o peixe com o limão e o sal.
B8 Monte 4 pacotes de papel-alumínio com os legumes embaixo e o peixe em cima, regue com o azeite e feche bem.""",(180,"22 a 25","Não precisa virar. Abra o pacote longe do rosto: sai vapor.",O+"30 a 35 min"),CRU+"Congele os pacotes fechados e deitados.","1 mês","Os legumes ficam bem macios, quase um molho.")
# ============ LEGUMES (7)
a("palito-batatadoce","Palitos de batata-doce","ave",4,P4,"800 g bdoce;em palitos|2 cs amido|2 cs azeite|1 cc sal|1 cc paprica","""
B8 Corte a batata-doce em palitos de 1 cm.
s4 Cozinhe em água fervente por 4 min, só até amolecer por fora. Escorra.
B7 Seque bem com um pano, envolva no amido, no azeite, na páprica e no sal e espalhe na bandeja.""",(200,"15 a 17","Sacuda o cesto 2 vezes.","Forno a 220 °C por 28 a 30 min"),BAND,"3 meses","Não encha o cesto: duas levas ficam mais crocantes do que uma cheia.")
a("mandioca","Mandioca crocante","ave",6,P4,"1 kg mandioca;em toletes|2 cs azeite|1.5 cc sal|1.5 l agua","""
s25 Cozinhe a mandioca na água com metade do sal na panela de pressão por 15 min depois de pegar pressão. Deixe a pressão sair sozinha.
B9 Escorra, tire o fio do meio, corte em palitos grossos e envolva no azeite e no resto do sal.""",(200,"17 a 20","Sacuda o cesto aos 10 min.","Forno a 220 °C por 30 a 35 min"),"Espere esfriar. "+BAND)
a("couveflor","Couve-flor empanada","ave",4,P4,"700 g couveflor;em floretes|2 un ovo|1.25 xic rosca|0.5 xic parmesao|1 cc sal|1 cs azeite","""
S5 Afervente os floretes por 3 min em água com sal, escorra e seque bem.
B15 Misture a farinha de rosca, o parmesão e o azeite. Passe os floretes no ovo batido e na farinha.""",(190,"14 a 16","Sacuda o cesto aos 8 min.",O+"22 a 25 min"),BAND)
a("falafel","Falafel de grão-de-bico com ervas","ave",24,U,"2 xic graobico|1 un cebola;em pedaços|4 dente alho|1 maço salsinha|4 cs coentro;picado|2 cc cominho|2 cc sal|3 cs azeite","""
B11 Escorra o grão-de-bico demolhado (cru) e triture com a cebola, o alho, as ervas, o cominho e o sal, até virar uma farofa úmida.
B16 Modele 24 bolinhos apertando bem e pincele com o azeite.""",(190,"15 a 17",V,O+"25 a 28 min"),CRU+BAND,extra="deixe o grão-de-bico de molho por 12 horas, na geladeira. Não use o de lata: a massa desmancha.")
a("bolinho-arroz","Bolinho de arroz com queijo","ave",20,U,"1.5 xic arroz|700 ml agua|2 un ovo|1 xic mucarela|3 cs cebolinha;picada|1.5 cc sal|1 xic rosca","""
s18 Cozinhe o arroz na água com metade do sal, em fogo baixo, até ficar bem macio.
B5 Espalhe em uma assadeira para esfriar depressa.
B18 Misture os ovos, o queijo, a cebolinha, o resto do sal e metade da farinha de rosca. Modele 20 bolinhos e passe no resto da farinha.""",(190,"13 a 15","Sacuda o cesto aos 7 min.",O+"22 a 25 min"),BAND,"2 meses","Arroz não fica parado fora da geladeira: esfrie espalhado e modele logo.")
a("polenta","Palitos de polenta","ave",6,P4,"2 xic fuba|1.2 l agua|1.5 cc sal|2 cs azeite|0.5 xic parmesao","""
S14 Dissolva o fubá em parte da água fria. Junte à água fervente com o sal e mexa em fogo baixo até soltar do fundo. Misture o queijo.
B4 Espalhe em forma untada, com 2 cm de altura.
b45 Leve à geladeira até firmar.
B8 Corte em palitos e pincele o azeite.""",(200,"17 a 20",V,"Forno a 220 °C por 30 min"),BAND)
a("berinjela","Berinjela à milanesa","ave",4,P4,"2 un berinjela;em rodelas de 1 cm|2 un ovo|1.5 xic rosca|1.5 cc sal|1 cc oregano|2 cs azeite","""
B5 Corte a berinjela, polvilhe o sal e espere 5 min. Seque com papel-toalha.
B16 Misture a farinha de rosca, o orégano e o azeite. Passe as rodelas no ovo batido e na farinha.""",(190,"14 a 16",V,O+"24 a 26 min"),CRU+BAND,"2 meses")
# ============ PETISCOS (5)
a("coxinha-batatadoce","Coxinha com massa de batata-doce","apt",18,U,"700 g bdoce;em cubos|1 xic trigo|1 cs azeite|2 cc sal|350 g frangomoido|0.5 un cebola;picada|2 cs extrato|1 un ovo|1 xic rosca","""
s15 Cozinhe a batata-doce em água até ficar macia.
S10 Refogue o frango com a cebola no azeite até secar. Junte o extrato e metade do sal.
B26 Escorra e amasse a batata-doce com a farinha de trigo e o resto do sal. Modele 18 coxinhas, recheie e passe no ovo batido e na farinha de rosca.""",(190,"15 a 17","Vire com cuidado na metade.",O+"25 a 28 min"),BAND)
a("dadinho-tapioca","Dadinho de queijo com goma e polvilho","apt",24,U,"2 xic polvilhodoce|1 xic tapioca|500 ml leite|2.5 xic mucarela|1 cc sal|1 cs azeite","""
S9 Aqueça o leite com o sal sem ferver. Junte o polvilho, a goma e o queijo e mexa em fogo baixo até virar uma massa grossa, que solta do fundo.
B4 Aperte em forma forrada, com 2 cm de altura.
b45 Leve à geladeira até firmar.
B8 Corte em 24 cubos e pincele o azeite.""",(190,"12 a 14","Sacuda o cesto aos 6 min.",O+"20 a 22 min"),BAND)
a("pao-alho","Pão de alho com queijo","apt",8,U,"8 un paofrances|100 g manteiga|5 dente alho;amassado|1 xic mucarela|3 cs salsinha;picada|0.5 cc sal","""
B7 Misture a manteiga mole, o alho, o queijo, a salsinha e o sal.
B9 Corte os pães sem separar as fatias, recheie e embrulhe um a um em papel-alumínio.""",(170,"10 a 12","Abra o papel nos 3 min finais para dourar.","Forno a 200 °C por 15 a 18 min"),"Congele os pães já embrulhados, em saco.","2 meses")
a("calzone","Mini calzone de linguiça e queijo","apt",12,U,"500 g trigo|1 un biologico|260 ml agua;morna|3 cs azeite|1 cs acucar|1 cc sal|300 g linguica;sem a pele|1.5 xic mucarela|1 cc oregano","""
B12 Misture a farinha, o fermento, o açúcar, o sal, a água e o azeite e sove até ficar lisa.
b35 Deixe a massa crescer coberta.
S9 Esfarele e doure a linguiça até cozinhar por inteiro. Escorra a gordura.
B15 Ligue o forno a 200 °C. Abra 12 discos, recheie com a linguiça, o queijo e o orégano e feche com o garfo.
f12 Pré-asse a 200 °C por 12 min, até firmar sem dourar.""",(170,"11 a 13",V,"Forno a 190 °C por 18 a 20 min"),"Já vai pré-assado. Espere esfriar. "+BAND)
a("pastel-goiabada","Pastelzinho de goiabada com queijo","apt",20,U,"20 un massapastel|200 g goiabada;em cubinhos|200 g minas;em cubinhos|2 cs oleo|1 cc canela","""
B15 Recheie os discos com a goiabada e o queijo, sem encher demais, e feche com o garfo.
B4 Pincele o óleo, polvilhe a canela e arrume na bandeja.""",(180,"9 a 11",V,O+"15 a 18 min"),CRU+BAND,"2 meses","A goiabada sai muito quente: espere 5 min antes de servir.")
AIR = [x for x in REC.values() if x.id.startswith("a-")]
assert len(AIR) == 30, len(AIR)

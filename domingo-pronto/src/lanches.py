"""Lancheira Congelada: 40 lanches. Mesma base (tempo, nutrição e selos calculados)."""
from base import *
CATS.update(lsalg="Salgados assados", lbol="Bolinhos", lmuf="Muffins", lsan="Sanduíches e wraps")
i("bisnaga", "bisnaguinha|bisnaguinhas", [300, 8, 52, 7], M, {"un": 20}, "gl", "un"); i("paoburger", "pão de hambúrguer|pães de hambúrguer", [270, 9, 49, 4], M, {"un": 60}, "gl", "un")
i("mucfatia", "muçarela", 463, L, {"fatia": 20}, "l")
DOCE = dict(mi="Do congelado: 30 a 40 s em potência média.", af="150 °C por 4 a 5 min, direto do congelado.", lanch="Pode ir congelado de manhã, embrulhado: fica macio em 2 a 3 horas.")
SALG = dict(mi="Do congelado: 50 s a 1 min e 20 s por unidade.", af="170 °C por 7 a 9 min, direto do congelado.", lanch="Passe para a geladeira na noite anterior e leve frio, com gelo reutilizável.")
SAND = dict(mi="Do congelado: 1 min e 30 s a 2 min, enrolado em papel-toalha.", af="160 °C por 10 a 12 min, embrulhado em papel-alumínio, direto do congelado.", lanch="Passe para a geladeira na noite anterior e leve frio, com gelo reutilizável.")
UM = "Espere esfriar por inteiro e embrulhe um a um."; BAND = "Congele em bandeja, sem encostar, por 2 horas. Depois junte tudo em saco, sem ar."
def l(id, nome, cat, n, ing, modo, tipo, cong, val="2 meses", dica="", un="unidades", **k):
    t = dict(tipo); la = k.pop("lanch", t.pop("lanch")); t.pop("lanch", None); t.update(k)
    x = Rec("l-" + id, nome, cat, n, ing, modo, "massa", cong, val, un=un, dica=dica, fg="-", **t); x.lanch = la; return x
# ============ 12 SALGADOS ASSADOS
l("esfiha-frango","Esfiha fechada de frango","lsalg",20,"500 g trigo|1 un biologico|250 ml agua;morna|3 cs oleo|1 cs acucar|2 cc sal|400 g frangomoido|1 un cebola;picada|2 cs extrato|2 cs salsinha;picada","""
B12 Misture a farinha, o fermento, o açúcar, metade do sal, a água e o óleo e sove até a massa ficar lisa.
b40 Deixe a massa crescer coberta.
S10 Refogue a cebola e o frango até secar a água. Junte o extrato, a salsinha e o resto do sal. Espere amornar.
B16 Ligue o forno a 200 °C. Abra 20 discos, recheie e feche em triângulo, apertando bem as pontas.
f20 Asse a 200 °C por 20 min, até dourar.
B3 Passe para uma grade até esfriar.""",SALG,BAND,"3 meses","Recheio seco não vaza: deixe toda a água do frango evaporar.")
l("enrolado-queijo","Enroladinho de queijo e orégano","lsalg",20,"500 g trigo|1 un biologico|240 ml leite;morno|3 cs oleo|1 cs acucar|1.5 cc sal|350 g minas;em 20 palitos|1 un ovo;batido, para pincelar|1 cs oregano","""
B12 Misture a farinha, o fermento, o açúcar, o sal, o leite e o óleo e sove até ficar lisa.
b40 Deixe a massa crescer coberta.
B14 Ligue o forno a 200 °C. Corte 20 tiras de massa, enrole nos palitos de queijo, pincele o ovo e polvilhe o orégano.
f18 Asse a 200 °C por 18 min.
B2 Passe para uma grade até esfriar.""",SALG,BAND,"2 meses","Feche bem as pontas para o queijo não escapar.")
l("pastel-assado","Pastel assado de carne com cenoura","lsalg",20,"20 un massapastel|350 g patinho|1 un cebola;picada|1 un cenoura;ralada|1 cs oleo|1 cc sal|1 un ovo;batido, para pincelar","""
S11 Doure a carne com a cebola no óleo. Junte a cenoura e o sal e deixe secar. Espere amornar.
B14 Ligue o forno a 200 °C. Recheie os discos, feche com o garfo, arrume em assadeira e pincele o ovo.
f15 Asse a 200 °C por 15 min, até dourar.
B2 Passe para uma grade até esfriar.""",SALG,BAND)
l("empadinha","Empadinha de frango com milho","lsalg",18,"3 xic trigo|150 g manteiga;fria|2 un ovo|1.5 cc sal|350 g frangomoido|1 xic milho|0.5 un cebola;picada|2 cs extrato|2 cs salsinha;picada","""
S10 Refogue o frango com a cebola até secar. Junte o milho, o extrato, a salsinha e metade do sal. Espere amornar.
B22 Ligue o forno a 190 °C. Misture a farinha, a manteiga, 1 ovo e o resto do sal com os dedos. Forre 18 forminhas pequenas, recheie, tampe e pincele o outro ovo.
f28 Asse a 190 °C por 28 min.
B3 Espere amornar e desenforme.""",SALG,UM,"2 meses","Asse até a borda soltar da forminha: massa crua por baixo amolece ao descongelar.")
l("mini-pizza","Mini pizza de queijo","lsalg",16,"500 g trigo|1 un biologico|260 ml agua;morna|3 cs azeite|1 cs acucar|1.5 cc sal|1 xic passata|2.5 xic mucarela|1 cs oregano","""
B12 Misture a farinha, o fermento, o açúcar, o sal, a água e o azeite e sove até ficar lisa.
b35 Deixe a massa crescer coberta.
B12 Ligue o forno a 210 °C. Abra 16 discos, espalhe a passata, o queijo e o orégano.
f13 Asse a 210 °C por 13 min.
B2 Passe para uma grade até esfriar.""",SALG,BAND+" Papel-manteiga entre as camadas.","2 meses","Pouco molho: disco encharcado perde a firmeza.")
l("bolinha-batatadoce","Bolinha de batata-doce com queijo","lsalg",25,"400 g bdoce;em cubos|2 xic polvilhodoce|0.5 xic polvilhoazedo|1 un ovo|3 cs azeite|1 xic parmesao|1 cc sal","""
s15 Cozinhe a batata-doce em água até ficar macia.
B14 Ligue o forno a 190 °C. Escorra e amasse. Junte os polvilhos, o ovo, o azeite, o queijo e o sal, sove e modele 25 bolinhas.
f22 Asse a 190 °C por 22 min.
B2 Passe para uma grade até esfriar.""",SALG,BAND)
l("torta-sardinha","Quadradinho de torta de sardinha","lsalg",12,"3 un ovo|300 ml leite|100 ml oleo|2 xic trigo|1 cs fermento|1 cc sal|3 lata sardinha|1 un cebola;picada|1 un tomate;sem sementes, picado|3 cs salsinha;picada","""
B8 Ligue o forno a 180 °C. Bata os ovos, o leite, o óleo, a farinha, o sal e o fermento no liquidificador.
B6 Amasse a sardinha com a cebola, o tomate e a salsinha.
B3 Ponha metade da massa em forma untada, espalhe o recheio e cubra com o resto.
f38 Asse a 180 °C por 38 min.
B4 Corte em 12 quadrados depois de frio.""",SALG,UM,"1 mês","Só corte depois de frio, para não esfarelar.")
l("croquete-carne","Croquete de carne assado","lsalg",20,"500 g patinho|2 un batata;em cubos|1 un cebola;ralada|1 un ovo|2 cs salsinha;picada|1.5 cc sal|1 xic rosca|2 cs azeite","""
s14 Cozinhe a batata em água até ficar bem macia.
B20 Ligue o forno a 200 °C. Escorra e amasse a batata até virar purê. Junte a carne, a cebola, o ovo, a salsinha e o sal. Modele 20 croquetes, passe na farinha de rosca e regue com o azeite.
f25 Asse a 200 °C por 25 min, virando na metade.
B2 Passe para uma grade até esfriar.""",SALG,BAND,"3 meses","Batata em pedaços congela mal; amassada na massa, congela bem.")
l("coxinha-mandioquinha","Coxinha assada de mandioquinha","lsalg",18,"600 g mandioquinha;em rodelas|1 xic farroz|1 cs azeite|1.5 cc sal|350 g frangomoido|0.5 un cebola;picada|2 cs salsinha;picada|0.75 xic milharina","""
s16 Cozinhe a mandioquinha em água até ficar macia.
S10 Refogue o frango com a cebola no azeite até secar. Junte metade do sal e a salsinha.
B22 Ligue o forno a 200 °C. Amasse a mandioquinha com a farinha de arroz e o resto do sal. Modele 18 coxinhas, recheie e passe no flocão.
f25 Asse a 200 °C por 25 min.
B2 Passe para uma grade até esfriar.""",SALG,BAND)
l("tortinha-espinafre","Tortinha de espinafre com ricota","lsalg",12,"2.5 xic trigo|6 cs azeite|6 cs agua|1 cc sal|300 g espinafrec;descongelado e espremido|300 g ricota|1 un ovo|0.5 xic parmesao","""
B10 Misture a farinha, o azeite, a água e metade do sal até formar uma massa lisa.
B14 Ligue o forno a 190 °C. Misture o espinafre, a ricota, o ovo, o parmesão e o resto do sal. Forre 12 forminhas com a massa e recheie.
f28 Asse a 190 °C por 28 min.
B3 Espere amornar e desenforme.""",SALG,UM,"2 meses","Esprema bem o espinafre em um pano limpo.")
l("bolinho-graobico","Bolinho assado de grão-de-bico","lsalg",20,"1.5 xic graobico|1 un cebola;em pedaços|3 dente alho|0.5 maço salsinha|2 cc cominho|1.5 cc sal|3 cs farroz|3 cs azeite","""
B10 Ligue o forno a 200 °C. Escorra o grão-de-bico demolhado (cru) e triture com a cebola, o alho, a salsinha, o cominho e o sal, até virar uma farofa úmida.
B12 Junte a farinha de arroz, modele 20 bolinhos achatados e pincele com o azeite.
f26 Asse a 200 °C por 26 min, virando na metade.
B2 Passe para uma grade até esfriar.""",SALG,BAND,"3 meses",extra="deixe o grão-de-bico de molho por 12 horas, na geladeira.")
l("tranca-presunto","Trancinha de presunto e queijo","lsalg",16,"500 g trigo|1 un biologico|240 ml leite;morno|3 cs oleo|1 cs acucar|1 cc sal|12 fatia presunto;picado|2 xic mucarela|1 un ovo;batido, para pincelar","""
B12 Misture a farinha, o fermento, o açúcar, o sal, o leite e o óleo e sove até ficar lisa.
b40 Deixe a massa crescer coberta.
B18 Ligue o forno a 200 °C. Corte 16 retângulos, recheie com o presunto e o queijo, feche em trança e pincele o ovo.
f20 Asse a 200 °C por 20 min.
B2 Passe para uma grade até esfriar.""",SALG,BAND)
# ============ 8 BOLINHOS
l("fuba-goiabada","Bolinho de fubá com goiabada","lbol",12,"1 xic fuba|1 xic trigo|2 un ovo|0.5 xic acucar|80 ml oleo|180 ml leite|1 cs fermento|120 g goiabada;em cubinhos","""
B10 Ligue o forno a 180 °C. Misture os ovos, o açúcar, o óleo e o leite. Junte o fubá, a farinha e o fermento. Distribua em 12 forminhas e ponha a goiabada por cima.
f24 Asse a 180 °C por 24 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses","Passe a goiabada na farinha para ela não ir toda para o fundo.")
l("laranja","Bolinho de laranja","lbol",12,"2 un laranja;só o suco|3 un ovo|0.67 xic acucar|80 ml oleo|2 xic trigo|1 cs fermento","""
B9 Ligue o forno a 180 °C. Bata os ovos, o açúcar, o óleo e o suco. Misture a farinha e o fermento e distribua em 12 forminhas.
f23 Asse a 180 °C por 23 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses")
l("beterraba-cacau","Bolinho de cacau com beterraba","lbol",12,"1.5 un beterraba;ralada fina|2 un ovo|0.67 xic acucar|80 ml oleo|120 ml leite|1.5 xic trigo|5 cs cacau|1 cs fermento","""
B12 Ligue o forno a 180 °C. Bata a beterraba, os ovos, o açúcar, o óleo e o leite. Misture a farinha, o cacau e o fermento e distribua em 12 forminhas.
f24 Asse a 180 °C por 24 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses","A beterraba deixa o bolinho úmido e some no sabor do cacau.")
l("coco-iogurte","Bolinho de coco com iogurte","lbol",12,"1 xic iogurte|2 un ovo|0.5 xic acucar|80 ml oleo|1.75 xic trigo|0.75 xic coco|1 cs fermento","""
B9 Ligue o forno a 180 °C. Misture o iogurte, os ovos, o açúcar e o óleo. Junte a farinha, o coco e o fermento e distribua em 12 forminhas.
f24 Asse a 180 °C por 24 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses")
l("abobora","Bolinho de abóbora com canela","lbol",12,"350 g abobora;em cubos|2 un ovo|0.5 xic mascavo|80 ml oleo|1.75 xic trigo|2 cc canela|1 cs fermento","""
s12 Cozinhe a abóbora em pouca água até ficar macia e escorra bem.
B9 Ligue o forno a 180 °C. Bata a abóbora, os ovos, o açúcar e o óleo. Misture a farinha, a canela e o fermento e distribua em 12 forminhas.
f25 Asse a 180 °C por 25 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses")
l("banana-chocolate","Bolinho de banana com chocolate","lbol",12,"3 un banana;amassada|2 un ovo|0.33 xic mascavo|70 ml oleo|1.5 xic trigoint|0.5 xic chocolate|1 cs fermento","""
B9 Ligue o forno a 180 °C. Misture a banana, os ovos, o açúcar e o óleo. Junte a farinha, o fermento e o chocolate e distribua em 12 forminhas.
f23 Asse a 180 °C por 23 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses","Quanto mais madura a banana, menos açúcar você precisa.")
l("mel-especiarias","Bolinho de mel com especiarias","lbol",15,"6 cs mel|2 un ovo|60 ml oleo|180 ml leite|2.25 xic trigo|2 cs cacau|2 cc canela|0.5 cc noz|1 cs fermento","""
B9 Ligue o forno a 180 °C. Misture o mel, os ovos, o óleo e o leite. Junte a farinha, o cacau, a canela, a noz-moscada e o fermento e distribua em 15 forminhas.
f20 Asse a 180 °C por 20 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses")
l("milho","Bolinho de milho-verde","lbol",12,"2 xic milho;descongelado|3 un ovo|0.5 xic acucar|80 ml oleo|150 ml leite|1 xic fuba|1 cs fermento","""
B9 Ligue o forno a 180 °C. Bata tudo no liquidificador, deixando o fermento para o final, e distribua em 12 forminhas.
f27 Asse a 180 °C por 27 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"2 meses")
# ============ 10 MUFFINS
BM = "f23 Asse a 180 °C por 23 min.\nB2 Espere amornar e desenforme."
l("m-frango-milho","Muffin de frango com milho","lmuf",12,"300 g frangomoido|1 xic milho|2 un ovo|180 ml leite|70 ml oleo|2 xic trigo|1 cs fermento|1.5 cc sal|2 cs cebolinha;picada","""
S9 Refogue o frango com metade do sal em frigideira, até secar. Espere amornar.
B9 Ligue o forno a 180 °C. Misture os ovos, o leite e o óleo. Junte a farinha, o fermento e o resto do sal. Acrescente o frango, o milho e a cebolinha e distribua em 12 forminhas.
"""+BM,SALG,UM)
l("m-queijo-cenoura","Muffin de queijo com cenoura","lmuf",12,"2 un cenoura;ralada fina|1.5 xic mucarela|2 un ovo|180 ml leite|60 ml oleo|2 xic trigo|1 cs fermento|1 cc sal","""
B11 Ligue o forno a 180 °C. Misture os ovos, o leite e o óleo. Junte a farinha, o fermento e o sal. Acrescente a cenoura e o queijo e distribua em 12 forminhas.
"""+BM,SALG,UM)
l("m-brocolis","Muffin de brócolis com parmesão","lmuf",12,"250 g brocolisc;descongelado, picado|1 xic parmesao|2 un ovo|180 ml leite|60 ml oleo|2 xic trigo|1 cs fermento|0.5 cc sal","""
B12 Ligue o forno a 180 °C. Esprema o brócolis em papel-toalha. Misture os ovos, o leite e o óleo, junte a farinha, o fermento e o sal. Acrescente o brócolis e o queijo e distribua em 12 forminhas.
"""+BM,SALG,UM)
l("m-presunto-ervilha","Muffin de presunto com ervilha","lmuf",12,"10 fatia presunto;picado|1 xic ervilha;descongelada|0.75 xic mucarela|2 un ovo|180 ml leite|60 ml oleo|2 xic trigo|1 cs fermento|0.5 cc sal","""
B11 Ligue o forno a 180 °C. Misture os ovos, o leite e o óleo. Junte a farinha, o fermento e o sal. Acrescente o presunto, a ervilha e o queijo e distribua em 12 forminhas.
"""+BM,SALG,UM)
l("m-abobrinha","Muffin de abobrinha com azeitona","lmuf",12,"1.5 un abobrinha;ralada e espremida|0.5 xic azeitona;picada|3 un ovo|80 ml azeite|80 ml agua|2 xic trigo|1 cs fermento|1 cc sal|1 cc oregano","""
B13 Ligue o forno a 180 °C. Misture os ovos, o azeite e a água. Junte a farinha, o fermento, o sal e o orégano. Acrescente a abobrinha bem espremida e a azeitona e distribua em 12 forminhas.
"""+BM,SALG,UM)
l("m-frutas","Muffin de frutas vermelhas","lmuf",12,"1.5 xic frutas|2 un ovo|0.5 xic acucar|80 ml oleo|180 ml leite|2.25 xic trigo|1 cs fermento","""
B9 Ligue o forno a 180 °C. Misture os ovos, o açúcar, o óleo e o leite. Junte a farinha e o fermento. Misture as frutas ainda congeladas por último e distribua em 12 forminhas.
f27 Asse a 180 °C por 27 min.
B2 Espere amornar e desenforme.""",DOCE,UM,"3 meses","Use a fruta direto do freezer: descongelada, ela tinge toda a massa.")
l("m-cacau-aveia","Muffin de cacau com aveia","lmuf",12,"1.5 xic aveia|1 xic trigo|5 cs cacau|0.5 xic mascavo|2 un ovo|220 ml leite|70 ml oleo|1 cs fermento","""
B9 Ligue o forno a 180 °C. Misture os ovos, o açúcar, o leite e o óleo. Junte a aveia, a farinha, o cacau e o fermento e distribua em 12 forminhas.
"""+BM,DOCE,UM,"3 meses")
l("m-cenoura-laranja","Muffin de cenoura com laranja","lmuf",12,"2 un cenoura;ralada fina|1 un laranja;só o suco|2 un ovo|0.5 xic acucar|80 ml oleo|2 xic trigo|1 cs fermento","""
B11 Ligue o forno a 180 °C. Misture o suco, os ovos, o açúcar e o óleo. Junte a cenoura, a farinha e o fermento e distribua em 12 forminhas.
"""+BM,DOCE,UM,"3 meses")
l("m-limao","Muffin de limão com gergelim","lmuf",12,"2 un limao;só o suco|2 un ovo|0.67 xic acucar|80 ml oleo|150 ml leite|2.25 xic trigo|2 cs chia|1 cs fermento","""
B10 Ligue o forno a 180 °C. Misture os ovos, o açúcar, o óleo, o leite e o suco. Junte a farinha, o gergelim e o fermento e distribua em 12 forminhas.
"""+BM,DOCE,UM,"3 meses")
l("m-batatadoce","Muffin de batata-doce com canela","lmuf",12,"350 g bdoce;em cubos|2 un ovo|0.33 xic mascavo|70 ml oleo|100 ml agua|1.75 xic trigoint|2 cc canela|1 cs fermento","""
s14 Cozinhe a batata-doce em água até ficar macia e escorra.
B10 Ligue o forno a 180 °C. Amasse a batata-doce com os ovos, o açúcar, o óleo e a água. Junte a farinha, a canela e o fermento e distribua em 12 forminhas.
"""+BM,DOCE,UM,"3 meses")
# ============ 10 SANDUÍCHES
SP = "Embrulhe um a um em papel-manteiga e depois em saco, sem ar. O recheio precisa estar frio antes de montar."
l("misto","Misto para congelar","lsan",8,"16 fatia paoforma|16 fatia presunto|16 fatia mucfatia|4 cc manteiga|1 cc oregano","""
B10 Passe a manteiga na parte de fora do pão. Monte com 2 fatias de presunto e 2 de queijo por sanduíche e polvilhe o orégano.
B5 Embrulhe um a um.""",SAND,SP,"1 mês","Nada de alface, tomate ou maionese dentro: eles soltam água. Ponha na hora de comer, se quiser.")
l("frango-ricota","Sanduíche de frango com ricota","lsan",8,"16 fatia paoforma|500 g peito;em pedaços|250 g ricota|1 un cenoura;ralada fina|2 cs azeite|1.5 cc sal|3 cs cebolinha;picada","""
s18 Cozinhe o frango em água com metade do sal até ficar macio.
B10 Escorra, desfie e misture com a ricota, a cenoura, o azeite, a cebolinha e o resto do sal. Espere esfriar.
B9 Recheie os pães e embrulhe um a um.""",SAND,SP,"1 mês","A ricota com azeite dá a cremosidade que a maionese daria, e congela bem.")
l("atum-azeitona","Sanduíche de atum com azeitona","lsan",8,"16 fatia paoforma|3 lata atum|250 g ricota|0.5 xic azeitona;picada|2 cs azeite|0.5 un limao;só o suco|2 cs salsinha;picada","""
B8 Amasse a ricota com o azeite e o limão. Misture o atum bem escorrido, a azeitona e a salsinha.
B9 Recheie os pães e embrulhe um a um.""",SAND,SP,"1 mês")
l("mini-burger","Mini-hambúrguer na bisnaguinha","lsan",16,"16 un bisnaga|500 g patinho|0.5 un cebola;ralada e espremida|1 cc sal|1.25 xic mucarela|1 cs oleo","""
B10 Misture a carne, a cebola e o sal e modele 16 hambúrgueres pequenos.
S11 Doure no óleo, em 2 levas, até cozinhar por dentro. Espere esfriar.
B8 Monte nas bisnaguinhas com o queijo e embrulhe.""",SAND,SP,"2 meses",mi="Do congelado: 50 s a 1 min por unidade.",af="160 °C por 8 a 9 min, embrulhado em papel-alumínio, direto do congelado.")
l("carne-queijo","Pão francês com carne e queijo","lsan",8,"8 un paofrances|500 g patinho|1 un cebola;picada|2 cs extrato|1.5 xic mucarela|1 cs oleo|1 cc sal","""
S12 Doure a carne com a cebola no óleo até secar. Junte o extrato e o sal. Espere esfriar.
B9 Abra os pães, recheie com a carne e o queijo e embrulhe um a um.""",SAND,SP,"2 meses")
l("wrap-feijao","Wrap de feijão com queijo","lsan",8,"8 un tortilha|1.25 xic feijao|0.5 un cebola;picada|2 dente alho;picado|1 cs azeite|1 cc cominho|1.5 cc sal|1.5 xic mucarela|800 ml agua","""
s30 Cozinhe o feijão demolhado com a água na panela de pressão por 20 min depois de pegar pressão. Deixe a pressão sair sozinha.
S8 Refogue a cebola e o alho no azeite. Junte o feijão escorrido, o cominho e o sal e amasse até virar pasta. Espere esfriar.
B9 Recheie as tortilhas com o feijão e o queijo, enrole e embrulhe uma a uma.""",SAND,SP,"2 meses",extra="deixe o feijão de molho por 8 a 12 horas, na geladeira.")
l("wrap-frango","Wrap de frango com milho","lsan",8,"8 un tortilha|500 g frangomoido|1 xic milho|0.5 un cebola;picada|3 cs extrato|1 cs azeite|1 cc paprica|1 cc sal","""
S12 Refogue a cebola e o frango no azeite até secar. Junte o milho, o extrato, a páprica e o sal. Espere esfriar.
B9 Recheie as tortilhas, enrole e embrulhe uma a uma.""",SAND,SP,"2 meses")
l("quesadilla-abobora","Quesadilla de abóbora com queijo","lsan",8,"8 un tortilha|500 g abobora;em cubos|1.75 xic mucarela|1 cc cominho|1 cc sal|1 cs azeite","""
s12 Cozinhe a abóbora em pouca água até ficar macia e escorra bem.
B9 Amasse com o cominho e o sal. Espalhe em metade de cada tortilha, cubra com o queijo e dobre.
S12 Doure em frigideira untada com o azeite, 1 min de cada lado, duas por vez.
B4 Espere esfriar e embrulhe uma a uma.""",SAND,SP,"2 meses")
l("banana-amendoim","Sanduíche de banana com pasta de amendoim","lsan",8,"16 fatia paoforma|3 un banana;amassada|8 cs amendoim|1 cc canela","""
B8 Misture a banana, a pasta de amendoim e a canela.
B9 Recheie os pães e embrulhe um a um.""",SAND,"Embrulhe um a um em papel-manteiga e depois em saco, sem ar.","1 mês","Leva amendoim: confira se a escola permite.",lanch="Pode ir congelado de manhã: fica macio em 2 a 3 horas.")
l("ovo-queijo","Sanduíche de ovo mexido com queijo","lsan",6,"6 un paoburger|8 un ovo|1.25 xic mucarela|3 cs leite|1 cs manteiga|0.5 cc sal","""
S7 Bata os ovos com o leite e o sal e mexa na manteiga em fogo baixo, até firmar por inteiro. Espere esfriar.
B8 Monte nos pães com o queijo e embrulhe um a um.""",SAND,SP,"1 mês","Ovo mexido bem firme congela bem; ovo cozido inteiro fica borrachudo.")
LAN = [x for x in REC.values() if x.id.startswith("l-")]
assert len(LAN) == 40, len(LAN)

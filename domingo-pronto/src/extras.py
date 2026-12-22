"""Receitas novas do upsell (+8 planos)."""
import receitas60
from base import *
CATS["extra"] = "Receitas novas"
i("polpacoco", "leite de coco", 523, M, {"ml": 1}, compra="vidro200")
def x(id, *a, **k): return Rec("x-" + id, a[0], "extra", *a[1:], **k)
x("frango-couveflor","Frango gratinado com couve-flor",4,"600 g peito;em cubos|600 g couveflor;em floretes|1 un cebola;picada|2 dente alho;picado|2 cs azeite|1.5 xic mucarela|1.5 cc sal|1 cc paprica","""
B8 Ligue o forno a 200 °C. Corte o frango e separe a couve-flor em floretes pequenos.
s7 Cozinhe a couve-flor em pouca água até ficar bem macia. Escorra.
S9 Doure o frango com a cebola, o alho, a páprica e metade do sal no azeite.
B6 Bata metade da couve-flor até virar creme com o resto do sal. Junte o frango e o resto da couve-flor em uma forma e cubra com o queijo.
f15 Gratine a 200 °C por 15 min.
B3 Porcione em potes rasos.""","gratin","Esfrie em potes rasos antes de tampar. O creme é só de couve-flor, por isso não separa.","3 meses")
x("lasanha-berinjela","Lasanha de berinjela com carne",4,"3 un berinjela;em fatias finas|500 g patinho|1 un cebola;picada|2 dente alho;picado|1.5 xic passata|1.5 xic mucarela|1.5 cs azeite|1.5 cc sal|1 cc oregano","""
B8 Ligue o forno a 200 °C. Fatie a berinjela, pincele com o azeite e salgue de leve.
f16 Asse as fatias a 200 °C por 16 min, para perderem água.
S11 Doure a carne com a cebola e o alho. Junte a passata, o sal e o orégano e deixe engrossar.
B7 Monte camadas de berinjela, carne e queijo.
f18 Asse a 200 °C por 18 min.
B3 Corte depois de amornar e porcione.""","gratin","Congele já cortada em porções.","3 meses")
x("berinjela-lentilha","Lasanha de berinjela com lentilha",4,"3 un berinjela;em fatias finas|1 xic lentilha|1 un cebola;picada|2 dente alho;picado|1.5 xic passata|1.75 xic mucarela|2 cs azeite|1.5 cc sal|1 cc oregano|600 ml agua","""
s20 Cozinhe a lentilha na água até ficar macia e escorra.
B8 Ligue o forno a 200 °C. Fatie a berinjela e pincele com o azeite.
f16 Asse as fatias a 200 °C por 16 min, para perderem água.
S8 Refogue a cebola e o alho. Junte a lentilha, a passata, o sal e o orégano e deixe engrossar.
B7 Monte camadas de berinjela, lentilha e queijo.
f18 Asse a 200 °C por 18 min.
B3 Corte depois de amornar e porcione.""","gratin","Congele já cortada em porções.","3 meses")
x("curry-graobico","Curry de grão-de-bico com legumes",6,"2 xic graobico|300 g abobora;em cubos|2 un cenoura;em cubos|1 un cebola;picada|3 dente alho;picado|1 cs gengibre|2 cs curry|200 ml lcoco|1 lata tomatelata|2 cs azeite|2 cc sal|1.2 l agua","""
s38 Cozinhe o grão-de-bico demolhado na água na panela de pressão por 25 min depois de pegar pressão. Deixe a pressão sair sozinha.
B8 Pique a cebola e o alho e corte a abóbora e a cenoura em cubos.
S6 Refogue a cebola, o alho, o gengibre e o curry no azeite.
s15 Junte a cenoura, a abóbora, o tomate, o leite de coco, o sal e o grão-de-bico escorrido e cozinhe com tampa.
B4 Porcione com bastante molho.""","molhado","Cubra os grãos com o molho.","3 meses",extra="Deixe o grão-de-bico de molho por 12 horas, na geladeira.")
x("feijao-legumes","Feijão-preto com abóbora e couve",6,"2 xic feijaopreto|400 g abobora;em cubos|6 folha couve;em tiras|1 un cebola;picada|4 dente alho;picado|2 cs azeite|2 un louro|2 cc sal|1 cc cominho|1.4 l agua","""
s40 Cozinhe o feijão demolhado com o louro na água na panela de pressão por 25 min depois de pegar pressão. Deixe a pressão sair sozinha.
B8 Corte a abóbora em cubos e a couve em tiras e pique a cebola e o alho.
S5 Refogue a cebola e o alho no azeite com o cominho.
s13 Junte o feijão com o caldo, a abóbora e o sal e cozinhe até engrossar.
S2 Misture a couve e desligue.
B4 Porcione em potes rasos.""","molhado","A couve entra no final e cozinha só no calor: assim aguenta o freezer.","3 meses",extra="Deixe o feijão-preto de molho por 8 a 12 horas, na geladeira.")
x("panqueca-espinafre","Panqueca de ricota e espinafre",4,"1.25 xic trigo|2 un ovo|300 ml leite|1 cs oleo|300 g ricota|300 g espinafrec;descongelado e espremido|2 dente alho;amassado|0.5 xic parmesao|1.5 xic passata|1 cc sal","""
B4 Bata a farinha, os ovos, o leite, o óleo e metade do sal no liquidificador.
S16 Faça 8 discos finos em frigideira antiaderente.
B8 Misture a ricota, o espinafre, o alho, o parmesão e o resto do sal. Recheie e enrole.
B4 Porcione 2 por pote e cubra com a passata.""","gratin","Cubra com o molho para a massa não ressecar.","2 meses")
x("peixe-coco","Peixe ao leite de coco",4,"600 g peixe;em pedaços grandes|1 un pimentao;em tiras|1 un cebola;em rodelas|2 un tomate;picados|3 dente alho;picado|200 ml lcoco|2 cs azeite|1 un limao;só o suco|1.5 cc sal|3 cs coentro;picado","""
B9 Tempere o peixe com o limão e metade do sal. Corte o pimentão, a cebola, o tomate e o alho.
S5 Refogue a cebola, o alho e o pimentão no azeite.
s14 Junte o tomate, o leite de coco, o resto do sal e, por cima, o peixe. Cozinhe tampado, em fogo baixo, sem mexer.
B4 Junte o coentro e porcione com o molho.""","molhado","Cubra o peixe com o molho e consuma primeiro.","1 mês")
x("picadinho","Picadinho com mandioquinha",4,"600 g alcatra;em cubinhos|500 g mandioquinha;em cubos pequenos|1 un cebola;picada|2 dente alho;picado|1 un tomate;picado|2 cs extrato|1 cs oleo|1.5 cc sal|250 ml agua","""
B9 Corte a carne em cubinhos e descasque e corte a mandioquinha.
S8 Doure a carne no óleo em fogo alto. Junte a cebola, o alho e o extrato.
s20 Junte o tomate, a mandioquinha, o sal e a água e cozinhe tampado até a mandioquinha quase desmanchar no molho.
B4 Porcione com o molho.""","molhado","A mandioquinha engrossa o molho e aguenta bem o freezer.","3 meses")
x("torta-sardinha","Torta de sardinha com legumes",6,"3 un ovo|300 ml leite|80 ml oleo|2 xic trigo|1 cs fermento|1.5 cc sal|4 lata sardinha|1 un cebola;picada|1 un cenoura;ralada|1 un tomate;sem sementes, picado|1 xic milho|3 cs salsinha;picada","""
B6 Ligue o forno a 180 °C. Bata os ovos, o leite, o óleo, a farinha, o sal e o fermento.
B8 Amasse a sardinha com a cebola, a cenoura, o tomate, o milho e a salsinha.
B3 Ponha metade da massa em forma untada, espalhe o recheio e cubra com o resto.
f40 Asse a 180 °C por 40 min.
B3 Corte em 6 pedaços depois de amornar.""","assado","Embrulhe os pedaços um a um.","1 mês")
x("polenta-carne","Polenta com molho de carne",4,"1.25 xic fuba|1.2 l agua|400 g patinho|1 un cebola;picada|2 dente alho;picado|1.5 xic passata|1 cs oleo|2 cc sal|1 cc oregano","""
B5 Pique a cebola e o alho.
S8 Doure a carne no óleo com a cebola e o alho.
s12 Junte a passata, o orégano e metade do sal e deixe apurar.
S12 Dissolva o fubá em parte da água fria, junte à água fervente com o resto do sal e mexa em fogo baixo até engrossar.
B4 Porcione a polenta em potes rasos e cubra com o molho.""","molhado","A polenta endurece no freezer e volta a ficar macia ao aquecer com o molho.","3 meses")
x("frango-mandioca","Frango ensopado com mandioca",6,"900 g sobrecoxa;em pedaços|900 g mandioca;em cubos|1 un cebola;picada|4 dente alho;picado|2 un tomate;picados|1 cs oleo|2 cs extrato|2 cc sal|600 ml agua|3 cs cebolinha;picada","""
B9 Corte o frango e a mandioca e pique a cebola, o alho e o tomate.
S7 Na panela de pressão, doure o frango no óleo com a cebola e o alho.
s28 Junte o tomate, o extrato, a mandioca, o sal e a água, tampe e cozinhe 15 min depois de pegar pressão. Deixe a pressão sair sozinha.
B4 Amasse alguns pedaços de mandioca para engrossar, junte a cebolinha e porcione.""","molhado","Deixe o caldo cobrir a mandioca.","3 meses")
x("omelete-forno","Omelete de forno com legumes",4,"8 un ovo|1 un abobrinha;ralada e espremida|1 un cenoura;ralada|0.5 un cebola;picada fina|1 un tomate;sem sementes, picado|0.75 xic mucarela|1 cs azeite|1 cc sal|1 cc oregano","""
B9 Ligue o forno a 180 °C. Rale os legumes, esprema bem e misture com os ovos batidos, o sal e o orégano.
B2 Despeje em forma untada com o azeite e cubra com o queijo.
f25 Asse a 180 °C por 25 min, até firmar no meio.
B3 Corte em 4 pedaços depois de amornar.""","assado","Ovo batido e assado congela bem. Embrulhe os pedaços um a um.","2 meses")
x("chili-carne","Chili de carne com feijão",6,"600 g patinho|1.5 xic feijao|1 un pimentao;picado|1 un cebola;picada|3 dente alho;picado|1 lata tomatelata|1 xic milho|1 cs oleo|2 cc cominho|2 cc paprica|2 cc sal|1 l agua","""
s32 Cozinhe o feijão demolhado na água na panela de pressão por 20 min depois de pegar pressão. Deixe a pressão sair sozinha.
B7 Pique a cebola, o alho e o pimentão.
S9 Doure a carne no óleo com a cebola, o alho e o pimentão.
s16 Junte o feijão com 1 concha do caldo, o tomate, o milho, os temperos e o sal e cozinhe até engrossar.
B4 Porcione em potes rasos.""","molhado","Deixe o molho cobrir os grãos.","3 meses",extra="Deixe o feijão de molho por 8 a 12 horas, na geladeira.")
x("peixe-graobico","Peixe assado com grão-de-bico e tomate",4,"700 g peixe|1 xic graobico|3 un tomate;em cubos|1 un cebola;em rodelas|3 dente alho;picado|2 cs azeite|1 un limao;só o suco|1.5 cc sal|1 cc paprica|800 ml agua","""
s38 Cozinhe o grão-de-bico demolhado na água na panela de pressão por 25 min depois de pegar pressão. Deixe a pressão sair sozinha.
B9 Ligue o forno a 200 °C. Tempere o peixe com o limão, a páprica e metade do sal. Corte o tomate, a cebola e o alho.
B4 Espalhe o grão-de-bico escorrido, o tomate, a cebola e o alho em uma forma com o azeite e o resto do sal e ponha o peixe por cima.
f22 Asse a 200 °C por 22 min.
B3 Porcione com o caldo da forma.""","prato","Regue o peixe com o caldo da forma e consuma primeiro.","1 mês",extra="Deixe o grão-de-bico de molho por 12 horas, na geladeira.")
x("creme-milho","Creme de milho com frango",4,"3 xic milho|400 g peito;em cubinhos|300 g mandioquinha;em rodelas|1 un cebola;picada|2 dente alho;picado|1.5 cs azeite|1.5 cc sal|1 l agua|2 cs cebolinha;picada","""
B7 Corte o frango em cubinhos e a mandioquinha em rodelas.
S6 Refogue a cebola, o alho e metade do milho no azeite.
s18 Junte a mandioquinha, a água e metade do sal e cozinhe até amaciar.
S8 Enquanto isso, doure o frango em frigideira com o resto do sal.
B5 Bata a sopa até ficar lisa. Junte o frango, o resto do milho e a cebolinha.
s5 Volte ao fogo até ferver.
B3 Porcione em potes rasos.""","sopa","Deixe 2 dedos livres no pote: caldo aumenta de volume no freezer.","3 meses")
x("frango-limao","Frango desfiado com limão e ervas",4,"650 g peito|1 un cebola;em rodelas|3 dente alho;amassado|2 un limao;só o suco|3 cs azeite|1.5 cc sal|4 cs salsinha;picada|1 cc oregano|300 ml agua","""
B4 Corte o frango em pedaços grandes e a cebola em rodelas.
s20 Cozinhe o frango com a cebola, o alho, a água e o sal na panela de pressão por 12 min depois de pegar pressão. Deixe a pressão sair sozinha.
B8 Desfie e misture com o limão, o azeite, as ervas e um pouco do caldo.
B3 Porcione em potes rasos.""","molhado","Guarde com um pouco do caldo, para não ressecar.","até 4 meses",dica="Descongelado na geladeira, vai bem frio, em cima de uma salada feita na hora.")
x("almondega-frango","Almôndega de frango ao molho de tomate com manjericão",4,"600 g frangomoido|0.5 xic aveia|1 un ovo|0.5 un cebola;ralada e espremida|1.5 cc sal|1 cs azeite|1 lata tomatelata|2 dente alho;picado|3 cs manjericao;picado","""
B11 Ligue o forno a 200 °C. Misture o frango, a aveia, o ovo, a cebola e metade do sal e modele 20 bolinhas em assadeira untada.
f18 Asse a 200 °C por 18 min.
S3 Refogue o alho no azeite e junte o tomate amassado e o resto do sal.
s10 Deixe o molho apurar em fogo baixo.
B4 Junte o manjericão e porcione as almôndegas cobertas com o molho.""","molhado","Cubra as almôndegas com o molho.","3 meses")
x("peixe-legumes","Peixe assado com abobrinha e tomate",4,"650 g peixe|2 un abobrinha;em rodelas|3 un tomate;em rodelas|1 un cebola;em rodelas|2 cs azeite|1 un limao;só o suco|1.5 cc sal|1 cc oregano","""
B10 Ligue o forno a 200 °C. Corte os legumes, tempere o peixe com o limão e metade do sal.
B4 Arrume os legumes em uma forma com o azeite, o orégano e o resto do sal e ponha o peixe por cima.
f22 Asse a 200 °C por 22 min.
B3 Porcione com o caldo da forma.""","prato","Regue com o caldo da forma e consuma primeiro.","1 mês")
x("empadao","Empadão de frango",8,"4 xic trigo|200 g manteiga;fria|2 un ovo|2.5 cc sal|900 g peito;em pedaços|1 un cebola;picada|3 dente alho;picado|1 lata tomatelata|1.5 xic milho|0.5 xic azeitona;picada|1 cs azeite|2 cs amido|3 cs salsinha;picada|300 ml agua","""
S5 Na panela de pressão, refogue a cebola e o alho no azeite. Junte o frango, o tomate, a água e metade do sal.
s22 Tampe e cozinhe 15 min depois de pegar pressão. Deixe a pressão sair sozinha.
B9 Misture a farinha, a manteiga, 1 ovo e o resto do sal com os dedos até formar uma massa lisa.
B6 Desfie o frango no próprio molho.
S5 Junte o milho, a azeitona e o amido dissolvido em água e mexa até engrossar. Misture a salsinha.
B12 Ligue o forno a 190 °C. Forre a forma com dois terços da massa, recheie, cubra e pincele o outro ovo.
f40 Asse a 190 °C por 40 min, até dourar.
B3 Corte em 8 pedaços depois de amornar.""","gratin","Congele inteiro ou em pedaços, bem embrulhado. Recheio grosso não molha a massa.","2 meses")
x("pernil","Pernil assado com laranja e alecrim",8,"1.3 kg pernil|2 un laranja;só o suco|1 un limao;só o suco|6 dente alho;amassado|2 un cebola;em rodelas|2 cs azeite|2 cc sal|2 cc alecrim","""
B8 Ligue o forno a 200 °C. Corte o pernil em 3 peças, fure com a faca e esfregue o alho, os sucos, o azeite, o sal e o alecrim. Arrume sobre a cebola.
f70 Asse coberto com papel-alumínio a 200 °C por 1 h e 10 min.
f15 Tire o papel e doure por mais 15 min.
B8 Fatie e porcione com o molho da assadeira.""","molhado","Congele fatiado e coberto com o molho.","3 meses")
x("arroz-festa","Arroz de festa com cenoura e passas",8,"2 xic arroz|2 un cenoura;ralada|1 xic ervilha|0.5 xic passas|0.5 xic castanha|1 un cebola;picada|2 cs azeite|1.5 cc sal|950 ml agua","""
B5 Pique a cebola e rale a cenoura.
S5 Refogue a cebola e a cenoura no azeite. Junte o arroz e mexa.
s18 Junte a água quente e o sal e cozinhe em fogo baixo, com a panela semitampada.
B4 Solte com o garfo e misture a ervilha, as passas e a castanha.
B3 Espalhe em potes rasos para esfriar depressa.""","graos","Esfrie depressa e congele no mesmo dia.","2 meses",dica="Quem não gosta de passas pode trocar por milho.")
x("bobo-frango","Bobó de frango",8,"1.2 kg peito;em cubos|1 kg mandioca;em pedaços|1 un pimentao;picado|2 un cebola;picada|4 dente alho;picado|1 lata tomatelata|400 ml lcoco|3 cs azeite|2.5 cc sal|4 cs coentro;picado|1.2 l agua","""
s26 Cozinhe a mandioca na água na panela de pressão por 15 min depois de pegar pressão. Deixe a pressão sair sozinha.
B10 Corte o frango em cubos e pique a cebola, o alho e o pimentão.
S12 Doure o frango no azeite com a cebola, o alho e o pimentão. Junte o tomate e o sal.
B5 Bata a mandioca com o leite de coco e um pouco da água do cozimento até ficar lisa.
S4 Misture o creme ao frango e mexa até ferver.
B4 Junte o coentro e porcione.""","molhado","O creme é de mandioca: não separa ao descongelar.","3 meses")

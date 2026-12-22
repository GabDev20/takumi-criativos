import sys,importlib; importlib.import_module(sys.argv[1]); from planos import *
for p in PL.values():
    for w in (0,1):
        a=p.ag[w]; fim={}
        for x in a['blocos']:
            if x[5] is None: continue
            fim[x[5].id]=max(fim.get(x[5].id,0),x[1])
        # maior espera entre passo passivo e o próximo
        gaps=[]
        for rc,_ in p.itens[w]:
            b=[x for x in a['blocos'] if x[5] is rc]; b.sort(key=lambda x:x[0])
            gaps+= [(y[0]-x[1],rc.id) for x,y in zip(b,b[1:]) if not x[3] and x[2]!='B']
        print(p.id,w+1,'meta',p.horas*60,'ativo',a['ativo_total'],'dur',a['dur_total'],'ok' if a['dur_total']<=p.horas*60 else 'ESTOURA','gap',max(gaps),'prontos',sorted(fim.values())[:3], p.menu[w])

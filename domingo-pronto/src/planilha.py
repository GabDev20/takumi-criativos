import xlsxwriter; from base import OUT
f = OUT / "produto/planilha-economia.xlsx"; wb = xlsxwriter.Workbook(str(f)); ws = wb.add_worksheet("Quanto eu economizo"); ws.hide_gridlines(2)
F = lambda **k: wb.add_format({"font_name": "Arial", "font_size": 12, "font_color": "#1E2A2F", "valign": "vcenter", "text_wrap": True, **k})
ws.set_column("A:A", 2); ws.set_column("B:B", 50); ws.set_column("C:C", 18); ws.set_column("D:D", 52)
ws.merge_range("B2:D2", "Quanto eu economizo?", F(bold=True, font_size=22, font_color="#E8613C")); ws.set_row(1, 34)
ws.merge_range("B3:D3", "Preencha só as células amarelas. O resto calcula sozinho. Os resultados são uma estimativa.", F(font_color="#5D676B"))
cab = F(bold=True, bg_color="#1E2A2F", font_color="#FFFFFF"); R = 'R$ #,##0.00'
ent = lambda nf: F(bold=True, bg_color="#FFF0B8", border=1, num_format=nf, locked=False, align="right"); res = lambda nf, **k: F(bold=True, bg_color="#DCEFF5", border=1, num_format=nf, align="right", **k); t = F(border=1); fx = F(border=1, font_color="#5D676B", font_size=11)
def linha(r, a, v, fmt, d, h=26):
    ws.set_row(r - 1, h); ws.write(f"B{r}", a, t)
    (ws.write_formula(f"C{r}", v[0], fmt, v[1]) if isinstance(v, tuple) else ws.write(f"C{r}", v, fmt)); ws.write_string(f"D{r}", d, fx)
for r, x in ((5, ("1. Os seus números", "Digite aqui", "O que é")), (11, ("2. O resultado (estimativa)", "Valor", "A conta que a planilha faz"))):
    for c, y in zip("BCD", x): ws.write(f"{c}{r}", y, cab)
linha(6, "Quanto gasto por semana com delivery ou comida pronta", 225, ent(R), "Exemplo: 5 jantares de R$ 45. Troque pelo seu valor.", 34)
linha(7, "Quantas refeições peço por semana", 5, ent("0"), "Conte cada pessoa que come como 1 refeição.", 34)
linha(8, "Quanto custa a mesma comida feita em casa (% do delivery)", .4, ent("0%"), "Estimativa: 40%. Mude se souber o valor da sua casa.", 34)
linha(9, "Semanas no mês", 4, ent("0"), "Usamos 4 para a conta ficar conservadora.")
g, q, pc, s = 225, 5, .4, 4
linha(12, "Gasto do mês com delivery", ("=C6*C9", g*s), res(R), "gasto por semana × semanas  (=C6*C9)")
linha(13, "Mesma comida feita em casa, por mês", ("=C12*C8", g*s*pc), res(R), "gasto do mês × 40%  (=C12*C8)")
linha(14, "Economia estimada por mês", ("=C12-C13", g*s*(1-pc)), res(R, font_size=16, font_color="#E8613C"), "delivery − feito em casa  (=C12-C13)", 34)
linha(15, "Economia estimada por ano", ("=C14*12", g*s*(1-pc)*12), res(R), "economia do mês × 12  (=C14*12)")
linha(17, "Custo de cada refeição no delivery", ('=IF(C7>0,C6/C7,0)', g/q), res(R), "gasto da semana ÷ refeições  (=C6/C7)")
linha(18, "Custo de cada refeição feita em casa", ("=C17*C8", g/q*pc), res(R), "custo no delivery × 40%  (=C17*C8)")
linha(19, "Refeições que você deixa de pedir no mês", ("=C7*C9", q*s), res("0"), "refeições por semana × semanas  (=C7*C9)")
ws.merge_range("B21:D21", "Valores de exemplo e resultados são estimativas. O custo real depende dos preços da sua cidade e do que você cozinha.", F(font_color="#5D676B", font_size=11)); ws.set_row(20, 32)
ws.data_validation("C6:C7", {"validate": "decimal", "criteria": ">=", "value": 0, "error_message": "Digite um número maior ou igual a zero."}); ws.data_validation("C8", {"validate": "decimal", "criteria": "between", "minimum": 0, "maximum": 1, "error_message": "Digite uma porcentagem entre 0% e 100%."})
ws.set_landscape(); ws.fit_to_pages(1, 1); ws.set_paper(9); wb.set_properties({"title": "Domingo Pronto - Quanto eu economizo", "author": "Domingo Pronto"}); wb.close()
import openpyxl
a = openpyxl.load_workbook(f).active; b = openpyxl.load_workbook(f, data_only=True).active
for r in (12, 13, 14, 15, 17, 18, 19): print(r, a[f"C{r}"].value, b[f"C{r}"].value)

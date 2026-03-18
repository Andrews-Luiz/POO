# ler o numero do mes(1 - janeiro, 2 - fevereiro...) e identificar o numero do mes e em que trimestre está incluído

mes = int(input()) # entrada do mes
meses = ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
nome_mes = 0
# Pega o mes e se o seu numero bater com algum indice de meses, o indice é printado
for i in meses:
    if mes == i:
        print(i)
    
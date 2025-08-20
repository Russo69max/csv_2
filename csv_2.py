import csv 

teste = open ("dados.csv")
arquivo = csv.DictReader(teste)

for linha in arquivo:
    if linha ['Ano'] =="2019":
        print(linha)








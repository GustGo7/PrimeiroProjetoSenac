idade = int(input("digite ideade: ")).replace(',','.')
match idade:
    case _ if idade < 12:
        print("criança")
    case _ if idade < 18:
        print("adolescente")
    case _ if idade < 60:
        print("Adulto")
    case _ if idade >= 60:
        print("Melhor Idade")
    case _:
        print("Idade Inválidade")
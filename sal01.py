nome = (input ("Digite o seu nome: ")).upper() # lower()
sala = float(input("Digite o seu salário: ").replace(',','.'))
#salário
if sala >=3000:
    desc1 = sala*0.11
elif sala>=2000:
    desc1 = sala*0.09
else:
    desc1 = sala*0.08
#transporte
if sala>=2000:
    tran = sala*0.06
else:
    tran = sala*0.05
if sala>=3000:
    bon = 300
else:
    bon = 200
#cargo
if sala>= 3000:
    cargo = "Acionista"
elif sala >= 2000:
    cargo = "Gerente"
else:
    cargo = "Vendedor"
Sall = sala - desc1 - tran + bon
print(f"Nome: {nome}")
print(f"seu salario menos o desconto de {desc1} é de {sala-desc1:.2f}".replace('.',','))
print(f"seu valor de vale transporte é de {tran:.2f}")
print(f"o seu cargo é: {cargo}")
print(f"{nome} o seu bônus é de {bon:.2f}")
print(f"{nome}seu sálario liquido é de {Sall:.2f}")
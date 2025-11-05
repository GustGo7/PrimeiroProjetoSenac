
print("1 se é impar ou par")
print("2 qual é o maior número")
print("3 o dobro do número escolhido")
num = int(input("Escolha uma opção: "))
match num:
    case 1:
        x = int(input("Escolha um número: ")) 
        if x % 2 == 0:
            print(x," É número par")
        else:
            print(x," É número impar")
    case 2:
        x = int(input("digite o 1º número: "))
        y = int(input("digite o 2º número: "))
        if x>y:
            print(f"{x} é maior que {y}")
        elif x<y: 
            print(f"{x} é menor que {y}")
        else:
            print(f"{x} é igual a {y}")
    case 3:
        x = int(input("digite um número: "))
        dobro = x * 2
        print(f"O dobro de {x} é {dobro}")
    case _:
        print("opção inválida")




    
            
    
    
 

 

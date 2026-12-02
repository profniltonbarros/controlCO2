# Autor: Nilton Barros
# Projeto: Fatorial com Loop While

num = int(input("Digite oum número: "))
fatorial = 1

for i in range(1,num):
    fatorial = fatorial*i
    print(f'O fatorial é: {fatorial}')
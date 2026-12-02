# Autor: Nilton Barros
# Projeto: Fatorial com Loop While

num = int(input("Digite oum número: "))
fatorial = 1

while num >0:
    # fatorial de 6! = 6*5*4*3*2*1
    fatorial = fatorial * num
    num = num -1
    # print(f'A variável num vale: {num} e o fatorial vale {fatorial}')
print(f'O valor da fatorial é {fatorial}')
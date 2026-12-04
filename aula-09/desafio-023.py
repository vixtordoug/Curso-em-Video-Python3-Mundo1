num=str(input("Digite um número entre 0 e 9999: "))
cont=len(num)
uni=['Milhar', 'Centena','Dezena', 'Unidade']
aux=3

while cont>0:
    cont=cont-1
    print("{}: {}".format(uni[aux], num[cont]))
    aux=aux-1



    
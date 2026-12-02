import math
print("{:=^20}".format("Calculando Hipotenusa"))
catopost=float(input("Digite o comprimento do cateto oposto: "))
catadjac=float(input("Digite o comprimento do cateto adjacente: "))
print("O comprimento da hipotenusa é: {}".format(math.hypot(catopost, catadjac)))
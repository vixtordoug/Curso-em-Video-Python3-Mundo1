import random

print("{:=^50}".format(""))
print("{:^50}".format("JOGO DA ADIVINHAÇÃO"))
print("{:=^50}\n".format(""))

randomPC=int(random.randint(0,5))
user=int(input("Adivinhe o número que o PC pensou entre 0 e 5: "))

print("\nResposta: \n")
if randomPC==user:
    print("Parabés, você acertou, era o número {}".format(randomPC))
else:
    print("Que pena, você errou, era o número {}".format(randomPC))
    
print("{:=^50}".format("FIM"))
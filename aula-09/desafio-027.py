print("{:=^50}".format(""))
print("{:^50}".format("PRIMEIRO E ÚLTIMO NOME"))
print("{:=^50}\n".format(""))

name=str(input("Digite seu nome completo: ")).upper().split()

print("\nResposta:")
print("Primeiro nome: {}".format(name[0].capitalize()))
print("Último nome: {}".format(name[len(name)-1].capitalize()))
print("\n{:=^50}".format("FIM"))
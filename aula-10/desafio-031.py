print("{:=^50}".format(""))
print("{:^50}".format("PASSAGEM"))
print("{:=^50}".format(""))

dist=float(input('Digite a distância em Km: '))
passagem=0

if dist<=200:
    passagem=dist*0.5
else:
    passagem=dist*0.45

print("\nPassagem: {}".format(passagem))
print("\n{:=^50}\n".format("FIM"))
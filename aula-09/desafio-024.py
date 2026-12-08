print("{:=^50}".format(""))
print("{:^50}".format("VERIFICANDO CIDADE"))
print("{:=^50}\n".format(""))

cidade=str.upper(input("Digite o nome da sua cidade: "))
firstName=cidade.split(" ")
if firstName[0]=="SANTO":
    print('Sua cidade começa com "Santo"')
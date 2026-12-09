print("{:=^50}".format(""))
print("{:^50}".format("PAR OU ÍMPAR"))
print("{:=^50}\n".format(""))

num=int(input("Digite um número inteiro: "))

print("\nResposta:")
if num%2==0:
    print("É par")
else:
    print("É ímpar")
    
print("\n{:=^50}\n".format(""))
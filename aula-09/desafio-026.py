print("{:=^50}".format(""))
print("{:^50}".format('VERIFICICANDO LETRAS "A"'))
print("{:=^50}\n".format(""))

name=str(input("Digite o seu nome completo: ")).upper()

firstA=int(-1)
lastA=int(-1)
aux=int(0)
auxbool=False

#Verificação da primeira letra A
while aux<len(name):
    while auxbool==False:
        if name[aux]=="A":
            firstA=aux+1
            auxbool=True
            aux=len(name)
        else: 
            aux=aux+1
        if aux==len(name):
            auxbool=True

auxbool=False
aux=int(0)
aux=len(name)-1

while aux>=0:
    while auxbool==False:
        if name[aux]=="A":
            lastA=aux+1
            auxbool=True
            aux=-1
        else:
            aux=aux-1
        if aux==-1:
            auxbool=True
            
print("\nRespota:")                
if firstA<0:
    print("Seu nome não tem a letra A")  
elif firstA==lastA and firstA>=0:
    print("A única letra A do seu nome se encontra na {}ª posição, considerando os espaços".format(firstA))
else:
    print("A primeira letra A se encontra na {}ª posição e a última letra A se encontra na {}ª posição, considerando os espaços".format(firstA, lastA))
    
print("\n{:=^50}\n".format("FIM"))
    
              

        
    
    
            


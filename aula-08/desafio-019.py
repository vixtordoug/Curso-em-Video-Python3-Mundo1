from random import randint

print("|{:-^49}|".format(""))
print(" {:=^49}".format(" SORTEIO DE ALUNOS "))
print("|{:-^49}|".format(""))

print("Parâmetros:")
qtAlunos=int(input("Digite a quantidade de alunos que participarão do sorteio: "))

while qtAlunos<2:
    print("Erro: Não posso fazer sorteio com menos de 2 alunos.")
    qtAlunos=int(input("Digite a quantidade de alunos que participarão do sorteio: "))

qtSorteAluno=int(input("Digite a quantiadde de alunos que você quer sortear: "))

while qtAlunos<=qtSorteAluno:
    print("Erro: A quantidade de sorteios é superior ou igual a quantidade de alunos.")
    qtSorteAluno=int(input("Digite a quantiadde de alunos que você quer sortear: "))

n=0
aluno=[]
numSorteUlt=0
numSorteList=[]

print("\nCadastro de Alunos:")
while n<qtAlunos :
    aluno.append(str(input('Digite o nome do {}° aluno: '.format(n+1))))
    n+=1

n=0
print("\n{:=^50}".format(" ALUNOS SORTEADOS "))

while n<qtSorteAluno :
    numSorteUlt=randint(0, (qtAlunos-1))
    #print(numSorteUlt)
    if numSorteUlt in numSorteList:
        #print("numSorteList: {}".format(numSorteList))
        n+=0 
    elif numSorteUlt not in numSorteList:
        numSorteList.append(numSorteUlt)
        #print("numSorteList: {}".format(numSorteList))
        print('{}º Aluno: {}'.format((n+1), aluno[numSorteUlt]))
        n+=1

print("\n{:=^50}".format(" FIM "))

#print(aluno)
#print(numSorteList)
#print(qtSorteAluno)
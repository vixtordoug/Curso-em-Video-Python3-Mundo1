import math

print("{:=^20}".format("Seno, Cosseno e Tangente"))
ang=math.radians(float(input("Digite o angulo: ")))
print("Seno de {}° é: {:.2f}".format(math.degrees(ang), math.sin(ang)))
print("Cosseno de {}° é :{:.2f}".format(math.degrees(ang), math.cos(ang)))
print("Tangente de {}° é :{:.2f}".format(math.degrees(ang), math.tan(ang)))
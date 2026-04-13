n=int(input("digite o número: "))
if(n%2==0):
    print("o número é par")
else:
    print("o número é ímpar")

    
n=float(input("digite o número: "))
if(n%5==0):
    print("o número é múltiplo de 5")
else:
    print("o número não é múltiplo de 5")

a=int(input("digite o número: "))
b=int(input("digite o número: "))
if(a==b):
    c=a+b
else:
    c=a*b
print("resultado: ",c)

s=float(input("salário: "))
if(s<500):
    r=s+(s*0.15)
else:
    if(s<=1000):
        r=s+(s*0.1)
    else:
        r=s+(s*0.05)
print(f"o reajuste será de: {r:.2f}")

n1=float(input("número 1:"))
n2=float(input("número 2:"))
if(n1%n2==0):
    print(f"o número {n1:.1f} é divisível por {n2:.1f}")
else:
    print(f"o número {n1:.1f} não é divisível por {n2:.1f}")

p=float(input("preço:"))
if(p>100):
    p-(p*0.1)
print("preço final: ",p)

s=int(input("digite a senha:"))
if(s==2026):
    print("logado")
else:
    print("erro")

s=float(input("digite o salário:"))
p=float(input("digite o valor da prestação:"))
limite=s*0.3
t=float(input("tempo de serviço:"))
if(p>limite):
    print("empréstimo negado")
if(t>2)and (p<limite):
     print("aprovado com bônus")
else:
     print("aprovado")


i=int(input("idade:"))
p=float(input("peso:"))
if(i<18):
 print("categoria juvenil")
if(p<=80):
 print("peso médio")
else:
 print("peso pesado")


s=float(input("salário:"))
if(s<1500):
    aumento=(s*0.15)
elif(s<3000):
    aumento=(s*0.1)
else:
    aumento=(s*0.05)
ns=s+aumento
print(f"novo salário: {ns:.2f}")


x=float(input("x:"))
y=float(input("ÿ:"))
if(x==0)and(y==0):
    print("origem")
elif(x==0):
    print("eixo y")
elif(y==0):
    print("eixo x")
elif(x<0)and(y>0):
    print("quadrante 1")
elif(x>0)and(y>0):
    print("quadrante 2")
elif(x<0)and(y<0):
    print("quadrante 3")
else:
    print("quadrante 4")



l1=float(input("lado 1"))
l2=float(input("lado 2"))
l3=float(input("lado 3"))
if(l1<(l2+l3))and(l2<(l1+l3))and(l3<(l1+l2)):
    if(l1==l2==l3):
        print("é equilátero")
    elif(l1==l2)or(l2==l3)or(l3==l1):
        print("é isósceles")
    else:
        print("é escaleno")
else:
    print("não forma um triângulo")




























    

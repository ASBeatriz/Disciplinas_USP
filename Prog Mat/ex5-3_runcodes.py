# a é uma matriz de constantes:
# 11 a 12 a 13
#  a 21 a 21 a 23 
# ...
# a m1 a m2 a m3
# Em que m é uma constante que representa a quantidade de restrições do
# problema
# Implemente e resolva o modelo a seguir:
# maxf (x) = 10x 1 + 5x 2 + x 3
# sujeito a
# a 11 x 1 + a 12 x 2 + a 13 x 3 ≤ 0
# a 21 x 1 + a 22 x 2 + a 23 x 3 ≤ 0
# .....
# a m1 x 1 + a m2 x 2 + a m3 x 3 ≤ 0
# x 1 , x 2 ∈ R + ; x 3 ∈ Z +
# Caso o solver não encontre solução factı́vel, imprima: INFACTÍVEL
# Caso o solver perceba que o problema é ilimitado, imprima: ILIMITADO


from pyscipopt import Model

m = int(input())
a = []
for _ in range(m):
    row = [float(x) for x in input().split()]
    a.append(row)

# Cria o modelo
modelo = Model("Ex5-3")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="C", name="x2")
x3 = modelo.addVar(vtype="I", name="x3")

# Função objetivo
modelo.setObjective(10*x1 + 5*x2 + x3, sense="maximize")

# Restrições
modelo.addCons(x1 >= 0, name="R1")
modelo.addCons(x2 >= 0, name="R2")
modelo.addCons(x3 >= 0, name="R3")
for i in range(m):
    modelo.addCons(a[i][0]*x1 + a[i][1]*x2 + a[i][2]*x3 <= 0, name=f"R{i+4}")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
elif modelo.getStatus() == "unbounded":
    print("ILIMITADO")
else:
    print("INFACTÍVEL")
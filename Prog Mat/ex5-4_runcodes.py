# a é uma matriz de constantes:
# 11 a 12 a 13 ... a1n
#  a 21 a 21 a 23 ... a2n
# ...
# a m1 a m2 a m3 ... amn
# Em que m é uma constante que representa a quantidade de restrições do
# problema e n a quantidade de variáveis.
# Implemente e resolva o modelo a seguir:
# maxf (x) = x 1 + x 2 + ... + x n
# sujeito a
# a 11 x 1 + a 12 x 2 + ... + a 1n x n ≤ 10
# a 21 x 1 + a 22 x 2 + ... + a 2n x n ≤ 10
# .....
# a m1 x 1 + a m2 x 2 + ... + a mn x n ≤ 10
# x 1 , x 2 , ..., x n ∈ R +
# Caso o solver não encontre solução factı́vel, imprima: INFACTÍVEL
# Caso o solver perceba que o problema é ilimitado, imprima: ILIMITADO


from pyscipopt import Model

n = int(input())
m = int(input())
a = []
for _ in range(m):
    row = [float(x) for x in input().split()]
    a.append(row)

# Cria o modelo
modelo = Model("Ex5-3")
modelo.hideOutput()

# Variáveis de decisão
for i in range(n):
    globals()[f"x{i+1}"] = modelo.addVar(vtype="C", name=f"x{i+1}")

# Função objetivo
modelo.setObjective(sum(globals()[f"x{i+1}"] for i in range(n)), sense="maximize")

# Restrições
for i in range(m):
    modelo.addCons(sum(a[i][j] * globals()[f"x{j+1}"] for j in range(n)) <= 10, name=f"R{i+1}")

for i in range(n):
    modelo.addCons(globals()[f"x{i+1}"] >= 0, name=f"NonNegativity_{i+1}")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
elif modelo.getStatus() == "unbounded":
    print("ILIMITADO")
else:
    print("INFACTÍVEL")
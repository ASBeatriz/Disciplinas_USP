# maxf (x) = x 1 − 0.99x 2 + 1.01x 3
# sujeito a:
# a11 x 1 + a12 x 2 + a13 x 3 ≤ 8
# a21 x 1 + a22 x 2 + a23 x 3 ≥ 1
# x1 , x2 ∈ R + ; x3 ∈ Z +

from pyscipopt import Model

l1 = input()
l2 = input()
a11, a12, a13 = [float(x) for x in l1.split()]
a21, a22, a23 = [float(x) for x in l2.split()]

# Cria o modelo
modelo = Model("Ex5-2")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="C", name="x2")
x3 = modelo.addVar(vtype="I", name="x3")

# Função objetivo
modelo.setObjective(x1 - 0.99*x2 + 1.01*x3, sense="maximize")

# Restrições
modelo.addCons(x1 >= 0, name="R1")
modelo.addCons(x2 >= 0, name="R2")
modelo.addCons(x3 >= 0, name="R3")
modelo.addCons(a11*x1 + a12*x2 + a13*x3 <= 8, name="R4")
modelo.addCons(a21*x1 + a22*x2 + a23*x3 >= 1, name="R5")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
elif modelo.getStatus() == "unbounded":
    print("ILIMITADO")
else:
    print("INFACTÍVEL")
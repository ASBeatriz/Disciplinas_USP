# min f(x) = x1 - x2
# sujeito a:
# x1 + x2 <= b
# x1 <= 10
# x2 <= 10
# x1 ∈ R+
# x2 ∈ Z+
# b ∈ R+

from pyscipopt import Model

b = float(input())

# Cria o modelo
modelo = Model("Ex4-1")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="I", name="x2")

# Função objetivo
modelo.setObjective(x1 - x2, sense="minimize")

# Restrições
modelo.addCons(x1 + x2 <= b, name="R1")
modelo.addCons(x1 <= 10, name="R2")
modelo.addCons(x2 <= 10, name="R3")
modelo.addCons(x1 > 0, name="R4")
modelo.addCons(x2 > 0, name="R5")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
    print(round(modelo.getVal(x1), 2))
    print(round(modelo.getVal(x2), 2))
# z = max10x1 + 6x2
# sujeito a:
# 9x1 + 5x2 ≤ 45
# −4x1 + 5x2 ≤ 5
# x1 ∈ R1
# +, x2 ∈ Z1

from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex2_PL")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="I", name="x2")

# Função objetivo
modelo.setObjective(10*x1 + 6*x2, sense="maximize")

# Restrições
modelo.addCons(9*x1 + 5*x2 <= 45, name="R1")
modelo.addCons(-4*x1 + 5*x2 <= 5, name="R2")
modelo.addCons(x1 >= 0, name="R3")
modelo.addCons(x2 >= 0, name="R4")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
    print(round(modelo.getVal(x1), 2))
    print(round(modelo.getVal(x2), 2))
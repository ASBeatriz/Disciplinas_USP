from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex2_PL")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="B", name="x1")
x2 = modelo.addVar(vtype="B", name="x2")


# z = max2x1 + 3x2
# sujeito a:
# 6x1 + 8x2 ≤ 10


# Função objetivo
modelo.setObjective(2*x1 + 3*x2, sense="maximize")

# Restrições
modelo.addCons(6*x1 + 8*x2 <= 10, name="R1")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(modelo.getObjVal())
    print(modelo.getVal(x1))
    print(modelo.getVal(x2))
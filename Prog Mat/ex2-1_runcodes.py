from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex2_PL")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="I", name="x1")
x2 = modelo.addVar(vtype="I", name="x2")
# 9x1 + 5x2 ≤ 45   
# −4x1 + 5x2 ≤ 5

# Função objetivo
modelo.setObjective(10*x1 + 6*x2, sense="maximize")

# Restrições
modelo.addCons(9*x1 + 5*x2 <= 45, name="R1")
modelo.addCons(-4*x1 + 5*x2 <= 5, name="R2")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(modelo.getObjVal())
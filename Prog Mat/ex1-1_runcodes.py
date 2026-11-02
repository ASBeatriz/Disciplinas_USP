from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex1_PL")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="C", name="x2")

# Função objetivo
modelo.setObjective(x1 + 2*x2, sense="maximize")

# Restrições
modelo.addCons(x1 + x2 <= 4, name="R1")
modelo.addCons(x1 <= 2, name="R2")
modelo.addCons(x2 <= 3, name="R3")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(modelo.getObjVal())
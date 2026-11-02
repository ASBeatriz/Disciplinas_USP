from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex2_PL")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="C", name="x2")
x3 = modelo.addVar(vtype="C", name="x3")

# Função objetivo
modelo.setObjective(0.56*x1 + 0.81*x2 + 0.46*x3, sense="minimize")

# Restrições
modelo.addCons(0.2*x1 + 0.5*x2 + 0.4*x3 >= 0.3, name="R1")
modelo.addCons(0.6*x1 + 0.4*x2 + 0.4*x3 >= 0.5, name="R2")
modelo.addCons(x1 + x2 + x3 == 1, name="R3")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(modelo.getObjVal())
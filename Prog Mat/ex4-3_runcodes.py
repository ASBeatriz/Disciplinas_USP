# b é um vetor de constantes b = [b1, b2, b3, b4].
# min f(x) = x1 + 2x2
# sujeito a:
# −x1 + x2 ≥ b1
# x1 + x2 ≤ b2
# x1 ≥ b3
# x2 ≥ b4
# x1 ∈ R+; x2 ∈ Z+


from pyscipopt import Model

string = input()
b = [float(x) for x in string.split()]

# Cria o modelo
modelo = Model("Ex4-3")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="I", name="x2")

# Função objetivo
modelo.setObjective(x1 + 2*x2, sense="minimize")

# Restrições
modelo.addCons(-x1 + x2 >= b[0], name="R1")
modelo.addCons(x1 + x2 <= b[1], name="R2")
modelo.addCons(x1 >= b[2], name="R3")
modelo.addCons(x2 >= b[3], name="R4")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
    print(round(modelo.getVal(x1), 2))
    print(round(modelo.getVal(x2), 2))
else:
    print("INFACTÍVEL")
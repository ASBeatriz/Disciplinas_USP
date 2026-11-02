# maxf(x) = x1 + 2x2
# sujeito a:
# x1 + x2 ≤ 15
# x1 ≤ 10
# x2 ≤ b
# x1 ∈ R+; x2 ∈ Z+
# b ∈ R
# Caso o solver n˜ao encontre solucao factivel, imprima: INFACTIVEL


from pyscipopt import Model

b = float(input())

# Cria o modelo
modelo = Model("Ex4-2")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="I", name="x2")

# Função objetivo
modelo.setObjective(x1 + 2*x2, sense="maximize")

# Restrições
modelo.addCons(x1 + x2 <= 15, name="R1")
modelo.addCons(x1 <= 10, name="R2")
modelo.addCons(x2 <= b, name="R3")
modelo.addCons(x1 >= 0, name="R4")
modelo.addCons(x2 >= 0, name="R5")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
    print(round(modelo.getVal(x1), 2))
    print(round(modelo.getVal(x2), 2))
else:
    print("INFACTÍVEL")
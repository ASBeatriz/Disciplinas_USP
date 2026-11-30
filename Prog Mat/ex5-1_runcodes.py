# maxf (x) = 1.1x 1 + 1.2x 2 + 1.3x 3
# sujeito a:
# a1 x1 + a2 x2 + a3 x3 ≤ 12
# x1 ≤ 10
# x2 ≤ 10
# x3 ≤ 10
# x1 , x2 ∈ R + ; x 3 ∈ Z +
# toda ai é um real positivo ou negativo

from pyscipopt import Model

string = input()
a = [float(x) for x in string.split()]

# Cria o modelo
modelo = Model("Ex5-1")
modelo.hideOutput()

# Variáveis de decisão
x1 = modelo.addVar(vtype="C", name="x1")
x2 = modelo.addVar(vtype="C", name="x2")
x3 = modelo.addVar(vtype="I", name="x3")

# Função objetivo
modelo.setObjective(1.1*x1 + 1.2*x2 + 1.3*x3, sense="maximize")

# Restrições
modelo.addCons(x1 >= 0, name="R1")
modelo.addCons(x2 >= 0, name="R2")
modelo.addCons(x3 >= 0, name="R3")
modelo.addCons(x1 <= 10, name="R4")
modelo.addCons(x2 <= 10, name="R5")
modelo.addCons(x3 <= 10, name="R56")
modelo.addCons(a[0]*x1 + a[1]*x2 + a[2]*x3 <= 12, name="R6")

# Resolve o modelo
modelo.optimize()

# Exibe os resultados
if modelo.getStatus() == "optimal":
    print(round(modelo.getObjVal(), 2))
else:
    print("INFACTÍVEL")
from pyscipopt import Model

# Cria o modelo
modelo = Model("Ex2-4")
modelo.hideOutput()

# Dados
armazens = ["A", "B", "C", "D"]
clientes = ["a", "b", "c", "d", "e"]

capacidade = {
    "A": 35,
    "B": 28,
    "C": 22,
    "D": 28
}

custo_mensal = {
    "A": 50,
    "B": 32,
    "C": 28,
    "D": 36
}

demanda = {
    "a": 14,
    "b": 12,
    "c": 10,
    "d": 12,
    "e": 8
}

custo_transporte = {
    "A": {"a": 2, "b": 5, "c": 1, "d": 2, "e": 5},
    "B": {"a": 4, "b": 4, "c": 9, "d": 1, "e": 4},
    "C": {"a": 1, "b": 8, "c": 5, "d": 6, "e": 2},
    "D": {"a": 7, "b": 1, "c": 2, "d": 1, "e": 8}
}


# Variáveis de decisão

y = {}

for i in armazens:
    y[i] = modelo.addVar(vtype="B", name="y_" + i)

x = {}

for i in armazens:
    for j in clientes:
        x[i, j] = modelo.addVar(
            vtype="C",
            name="x_" + i + "_" + j
        )


# Função objetivo

modelo.setObjective(
    sum(custo_mensal[i] * y[i] for i in armazens)
    +
    sum(custo_transporte[i][j] * x[i, j]
        for i in armazens
        for j in clientes),
    sense="minimize"
)


# Restrições

for i in armazens:
    modelo.addCons(
        sum(x[i, j] for j in clientes)
        <= capacidade[i] * y[i],
        name="Capacidade_" + i
    )


for j in clientes:
    modelo.addCons(
        sum(x[i, j] for i in armazens)
        == demanda[j],
        name="Demanda_" + j
    )

modelo.optimize()

if modelo.getStatus() == "optimal":

    print(modelo.getObjVal())
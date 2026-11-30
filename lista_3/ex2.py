salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0]

salarios[2] = 2300.0

print("Lista atualizada:", salarios)

busca = float(input("Digite um salário para buscar: "))

if busca in salarios:
    salarios.remove(busca)
    print("Salário removido.")
else:
    print("Salário não encontrado.")

ultimo = salarios.pop()

print("Último elemento removido:", ultimo)
print("Lista final:", salarios)
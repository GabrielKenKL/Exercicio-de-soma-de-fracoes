#Receba um número. Calcule e mostre a série 1 + 1/2 + 1/3 + ... + 1/N.
print("Cálculo da 1 + 1/2 + 1/3 + ... + 1/N.")
N = int(input("Digite o número N:"))

soma = 0
for i in range(1, N + 1):
    soma += 1 / i

print("O resultado é de:" , soma)
# 🐍 Calculadora com input interativo
print("=== Calculadora Simples ===\n")

try:
    num1 = float(input("Digite o primeiro numero: "))
    num2 = float(input("Digite o segundo numero: "))
    soma = num1 + num2
    print(f"Resultado: {num1} + {num2} = {soma}")
except ValueError:
    print("Entrada invalida. Digite numeros validos.")

print("\n✅ Python com terminal interativo!")
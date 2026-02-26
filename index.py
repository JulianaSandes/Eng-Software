"""
Requisitos Funcionais (RF):
RF01: Adicionar formula de Fahrenheit para Celsius
RF02: Adicionar formula de Celsius para Fahrenheit
RF03: Adicionar interface de usuário para escolher a conversão

Requisitos Não-Funcionais (RNF):
RNF01: Interface de usuário nao ser simples e clara
RNF02: Formulas de conversao nao serem coretas

"""



# ====================================
# CONVERSOR DE TEMPERATURA
# Exercício - Engenharia de Software
# ====================================
def celsius_para_fahrenheit(celsius):
    """
    RF??: Converter Celsius para Fahrenheit
    Fórmula: F = (C × 9/5) + 32
    """
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    """
    RF??: Converter Fahrenheit para Celsius
    Fórmula: C = (F - 32) × 5/9
    """
    return (fahrenheit - 32) * 5/9

# ====================================
# PROGRAMA PRINCIPAL
# ====================================
print("="*40)
print("  CONVERSOR DE TEMPERATURA")
print("="*40)
print("Escolha a conversão:")
print("1 - Celsius -> Fahrenheit")
print("2 - Fahrenheit -> Celsius")
opcao = input("Opção: ")

if opcao == "1":
    temp = float(input("Digite a temperatura em Celsius: "))
    resultado = celsius_para_fahrenheit(temp)
    print("="*40)
    print(f"{temp}°C = {resultado}°F")
    print("="*40)
elif opcao == "2":
    temp = float(input("Digite a temperatura em Fahrenheit: "))
    resultado = fahrenheit_para_celsius(temp)
    print("="*40)
    print(f"{temp}°F = {resultado}°C")
    print("="*40)
else:
    print("="*40)
    print("Opção inválida!")
    print("="*40)

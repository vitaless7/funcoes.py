
#Soma de Valores
from unicodedata import numeric


print("Esse é meu print")

def soma(valor_1: float, valor_2: float) -> float:
    "Uma função simples de Soma tipo float"
    valor_3 = valor_1 + valor_2
    return valor_3

valor_3 = soma(9.6,10)
print(f"Essa é a soma: {valor_3}")

#Calcular Média de Valores
def media(a: float, b: float) -> float:
    """Calcula a média de dois valores."""
    return (a + b) / 2


print(media(3, 4))

#Maior valor
def maior(a: float, b: float) -> float:
    if a > b:
        return a
    else:
        return b

print(maior(3.5, 6.8))

#Média Listas
def media_lista(lista: list[float]) -> float:
    """Retorna média de valores de uma lista"""
    return sum(lista) / len(lista)

print(media_lista([1,5,7.8,9,10,5]))

#Função de Validação
def media_segura(valores: list[float]) -> float:
    if not valores:
        return 0
    return sum(valores) / len(valores)
print(media_segura([]))           # 0
print(media_segura([2, 4, 6]))    # 4.0

#Par ou Ímpar
def par_ou_impar(numero: int) -> str:
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"
print(par_ou_impar (2))

#Retorna mais de um valor
def min_max(valores2: list[float]) -> tuple[float, float]:
    if not valores2:
        return (0.0,0,0)
    else: 
        return (max(valores2),min(valores2))
print(min_max([1.5,6.1,50,5,7.9]))
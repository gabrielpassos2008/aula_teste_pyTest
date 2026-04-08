
def calcular_valor_total_desconto_para_estudante(valor):
    desconto = 0
    if valor >= 50:
        desconto = valor * 0.10
    resultado = valor - desconto
    print(resultado)
    return resultado

def calcular_valor_total_desconto_para_adulto(valor):
    print(valor)
    return valor

def calcular_valor_total_desconto_para_universitario(valor):
    desconto = 0
    desconto = valor * 0.15
    if desconto > 80:
        desconto = 80
    resultado = valor - desconto
    print(resultado)
    return resultado

def calcular_valor_total_desconto_para_idoso(valor):
    desconto = valor * 0.20
    resultado = valor - desconto
    return resultado
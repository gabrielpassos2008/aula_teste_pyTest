import pytest
from model import main as m

def test_calcular_valor_total_desconto_para_idoso():
    desconto = m.calcular_valor_total_desconto_para_idoso(100)
    assert desconto == 80

#----------
def test_calcular_valor_total_desconto_para_adulto():
    desconto = m.calcular_valor_total_desconto_para_adulto(100)
    assert desconto == 100

#----------
def test_calcular_valor_total_desconto_para_estudante():
    desconto = m.calcular_valor_total_desconto_para_estudante(100)
    assert desconto == 90
    
def test_calcular_valor_total_desconto_para_estudante_com_valor_menor_que_cinquenta():
    desconto = m.calcular_valor_total_desconto_para_estudante(49)
    assert desconto == 49
    
#----------
def test_calcular_valor_total_desconto_para_universitario():
    desconto = m.calcular_valor_total_desconto_para_universitario(1000)
    assert desconto == 920
    
def test_calcular_valor_total_desconto_para_universitario_com_teto_de_oitenta():
    desconto = m.calcular_valor_total_desconto_para_universitario(100)
    assert desconto == 85


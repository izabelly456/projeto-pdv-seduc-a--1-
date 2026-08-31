from app.models.produto import Produto

def test_verificar_esoque_baixo_quando_estoque_baixo():
    produto1 = Produto(nome="Camisa", estoque=0)
    assert produto1.estoque_baixo() is True

def test_verificar_estoque_baixo_quando_estoque_suficiente():
    produto2 = Produto(nome="Calça", estoque=10)
    assert produto2.estoque_baixo() is False                        

def test_verificar_estoque_baixo_quando_estoque_negativo():
    produto3 = Produto(nome="Sapato", estoque=-5)
    assert produto3.estoque_baixo() is True     






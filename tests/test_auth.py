from app.auth import hash_senha, verificar_senha        

def test_hash_senha_gera_string_diferente_original():
    senha = "minhasenha123"
    hash_gerado = hash_senha(senha)
    assert hash_gerado != senha
    assert hash_gerado.startswith("$2b$")  # Verifica se é um hash bcrypt válido

def test_verificar_senha_retorna_true_para_senha_correta():
    senha = "minhasenha123"
    hash_gerado = hash_senha(senha)
    resultado = verificar_senha(senha, hash_gerado)
    assert resultado is True

def test_verificar_senha_retorna_false_para_senha_incorreta():
    senha = "minhasenha123"
    hash_gerado = hash_senha(senha)
    resultado = verificar_senha("senhaerrada", hash_gerado)
    assert resultado is False 

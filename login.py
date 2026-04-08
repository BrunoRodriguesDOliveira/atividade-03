USUARIOS = {
    "aluno01": "senha123",
    "professor": "prof@2024",
}
 
def login(usuario, senha):
    if not usuario or not senha:
        raise ValueError("Usuário e senha são obrigatórios.")
    if usuario not in USUARIOS:
        raise ValueError("Usuário não encontrado.")
    if USUARIOS[usuario] != senha:
        raise ValueError("Senha incorreta.")
    return f"Bem-vindo, {usuario}!"
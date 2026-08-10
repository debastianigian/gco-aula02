def saudacao(nome):
    nome = nome.strip()
    if not nome:
        return "Ola, visitante!"
    return f"Ola, {nome}!"


print(saudacao("Gianluca"))

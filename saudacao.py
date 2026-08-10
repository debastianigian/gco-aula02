def saudacao(nome):
    if not nome:
        return "Ola, visitante!"
    return f"Ola, {nome}!"


print(saudacao("Gianluca"))

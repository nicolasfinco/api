

def validar_senha(senha: str):

    if not senha:
        return False, "Senha é obrigatória.",

    maiuscula = minuscula = numero = caracterpcd = False

    for s in senha:
        if s.isupper():
            maiuscula = True
        if s.islower():
            minuscula = True
        if s.isdigit():
            numero = True
        if not s.isalnum():
            caracterpcd = True

    # tamanho 8-12
    if len(senha) < 8 or len(senha) > 12:
        return False, "A senha deve ter entre 8 e 12 caracteres.",

    # critérios
    if not (maiuscula and minuscula and numero and caracterpcd):
        return False, "Senha fraca: precisa maiúscula, minúscula, número e caractere especial.",



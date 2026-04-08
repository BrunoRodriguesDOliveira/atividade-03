def cadastrar_cliente(nome, cpf, email, telefone):
    if not nome or not nome.strip():
        raise ValueError("Nome é obrigatório.")
    cpf_digits = cpf.replace(".", "").replace("-", "") if cpf else ""
    if not cpf_digits or len(cpf_digits) != 11 or not cpf_digits.isdigit():
        raise ValueError("CPF inválido.")
    if not email or "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("E-mail inválido.")
    tel_digits = telefone.replace("-","").replace("(","").replace(")","").replace(" ","") if telefone else ""
    if len(tel_digits) < 10:
        raise ValueError("Telefone inválido.")
    return "Cliente cadastrado com sucesso."
 
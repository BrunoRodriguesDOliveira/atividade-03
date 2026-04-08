from datetime import datetime
compromissos = []
 
def cadastrar(data, horario, descricao):
    try: datetime.strptime(data, "%d/%m/%Y")
    except ValueError: raise ValueError("Data inválida.")
    if not descricao: raise ValueError("Descrição obrigatória.")
    if any(c["data"] == data and c["horario"] == horario for c in compromissos):
        raise ValueError("Horário já ocupado.")
    compromissos.append({"data": data, "horario": horario, "descricao": descricao})
    return "Compromisso cadastrado."
 
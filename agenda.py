import pytest
import agenda
 
def setup_function():
    agenda.compromissos.clear()
 
def test_cadastrar_valido():
    assert agenda.cadastrar("15/06/2025", "09:00", "Reunião") == "Compromisso cadastrado."
 
def test_horario_duplicado():
    agenda.cadastrar("15/06/2025", "14:00", "Consulta")
    with pytest.raises(ValueError, match="Horário já ocupado."):
        agenda.cadastrar("15/06/2025", "14:00", "Dentista")
 
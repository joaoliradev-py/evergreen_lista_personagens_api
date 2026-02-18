# Importando as bibliotecas necessárias
from pydantic import BaseModel
from typing import Optional


# CIRANDO NOSSOS MODELOS AQUI
class Personagens(BaseModel):
    # Atributos
    nome: str
    descricao: str
    imagem: str
    patente: str
    disponivel: bool = True


class AtualizarPersonagem(BaseModel):
    # Atributos
    nome: Optional[str] = None
    descricao: Optional[str] = None
    imagem: Optional[str] = None
    patente: Optional[str] = None
    disponivel: Optional[bool] = None

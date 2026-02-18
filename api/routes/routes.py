# Imprtações de bibliotecas
from fastapi import APIRouter
from bson import ObjectId
# Importando o conector do mongodb
from api.config.database import conectar
# Importando os modelos
from api.models.personagens import Personagens, AtualizarPersonagem
# Imporando os schemas
from api.schemas.personagens import (formatar_lista_personages,
                                     formatar_personagem)


# Criando o userouter
kiri_person_router = APIRouter()


# Criando a nossa primeira rota
@kiri_person_router.get('/')
def home():
    return 'Oá Mundo!'


# Criando uma rota parea cadastrar um novo personagem
@kiri_person_router.post('/personagem/')
async def cadastrar_personagem(personagem: Personagens):
    """
    Essa função cadastrar um novo personagem
    """
    # Abrindo uma conexão do mongodb
    conexao = conectar()
    db = conexao.bancokiri
    # Inserindo um novo personagem
    db.personagens.insert_one(personagem.model_dump())

    # Retornando uma mensagem de sucesso
    return 'Personagem cadastrado com sucesso'


# Criando a rota para ler os arquivos do banco
@kiri_person_router.get('/personagem/')
async def listar_personagens():
    """
    Essa função lista os personagens registrados no banco de dados
    """
    # Abrindo um contexto do mongodb
    conexao = conectar()
    db = conexao.bancokiri
    # Listando os personagens e armazenando eles em uma variável
    cursor = db.personagens.find()
    # Fromtadando a lista de personagens
    lista_personagens = formatar_lista_personages(cursor)

    return lista_personagens


# Criando a rota para ler um personagem específico do banco de dados
@kiri_person_router.get('/personagem/{id_personagem}')
async def listar_personagem(id_personagem: str):
    """
    Essa função lista um personagem específico do banco de dados
    """
    # Abrindo uma conexão do mongodb
    conexao = conectar()
    db = conexao.bancokiri
    # Listando o personagem especifico e armazenando ele em uma variável
    personagem = formatar_personagem(
        db.personagens.find_one({'_id': ObjectId(id_personagem)})
    )

    # Retornando o personagem encontrado
    return personagem


@kiri_person_router.put('/personagem/{id_personagem}')
async def atualizar_personagens(id_personagem: str,
                                personagens: AtualizarPersonagem):
    """
    Essa função atualiza um personagem do banco de dados
    """
    # Criando uma conexão
    conexao = conectar()
    db = conexao.bancokiri
    # Atualizando o personagens e armazenando o resultado em um cursor
    db.personagens.update_one(
        {'_id': ObjectId(id_personagem)},
        {'$set': personagens.model_dump(exclude_unset=True)}
    )

    # Retornando o personagem atualizado:
    return 'Personagem atualizado com suceso'


@kiri_person_router.delete('/personagem/{id_personagem}')
async def deletar_personagem(id_personagem: str):
    """
    Essa função deleta um personagem registrado no banco de dados
    """
    # criando uma conexão
    conexao = conectar()
    db = conexao.bancokiri
    # Deletando o personagem e armazenando o valor em um cursor
    db.personagens.find_one_and_delete(
        {'_id': ObjectId(id_personagem)}
    )

    return 'Personagem deletado com sucesso'

# Importando a biblioteca do pymongo
from pymongo import MongoClient

# Criando a nossa url
url = 'mongodb+srv://joaogabriellira030:Parassaurolofo14@joao-dev-cluster.xrhr3o0.mongodb.net/?appName=joao-dev-cluster'

# Criando a função para conectar
def conectar():
    """
    Função para conectar a api ao banco de dados
    """
    conexao = MongoClient(url)

    # Retornando a conexão
    return conexao

# Aqui ficarão funções usadasd para tratar dados brutos do MongoDB
# Para um formato que a api entende

def formatar_lista_personages(lista_personagens_db) -> list:
    """
    Função usada para formatar uma lista de personagens vindo do MongoDB,
    normalmente pelo comando .findall()
    È uma forma de traduzir esses dados para um formato que a api entenda
    """
    lista_personagens = []

    # Formatando cada pesonagem da lista vindo do banco
    for personagem in lista_personagens_db:
        lista_personagens.append(formatar_personagem(personagem))

    # Retornando a lista de personagens formatada
    return lista_personagens


def formatar_personagem(personagem) -> dict:
    """
    Função usada para formatar um personagen vindo do MongoDB
    normalmente através da função .find_one() ou semelhantes
    É uma forma de traduzir esses dados para um formato que a api entenda
    """
    return {
        '_id': str(personagem.get('_id')),
        'nome': personagem.get('nome'),
        'descricao': personagem.get('descricao'),
        'imagem': personagem.get('imagem'),
        'patente': personagem.get('patente'),
        'disponivel': personagem.get('disponivel')
    }

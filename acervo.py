# acervo.py - so o que MEXE nos dados. nenhum input, nenhum print.

def cadastrar(acervo, titulo, autor, ano):
    livro = {"titulo": titulo, "autor": autor, "ano": ano}
    acervo.append(livro)


def buscar(acervo, titulo):
    titulo_busca = titulo.strip().lower()
    for livro in acervo:
        if livro["titulo"].strip().lower() == titulo_busca:
            return livro          # DEVOLVE o livro. nao imprime
    return None                   # percorreu tudo e nao achou


def listar(acervo):
    return acervo


def remover(acervo, titulo):
    titulo_busca = titulo.strip().lower()
    for i, livro in enumerate(acervo):
        if livro["titulo"].strip().lower() == titulo_busca:
            acervo.pop(i)
            return True
    return False


def mais_antigo(acervo):
    if not acervo:
        return None
    antigo = acervo[0]
    for livro in acervo:
        if livro.get("ano", 9999) < antigo.get("ano", 9999):
            antigo = livro
    return antigo


if __name__ == "__main__":
    # so roda se voce executar ESTE arquivo, nunca quando ele for importado
    teste = []
    cadastrar(teste, "Dom Casmurro", "Machado de Assis", 1899)
    cadastrar(teste, "Memorias Postumas", "Machado de Assis", 1881)

    print(buscar(teste, "Dom Casmurro"))
    print(buscar(teste, "Nao existe"))
    print(listar(teste))

    print(mais_antigo(teste))
    print(mais_antigo([]))

    print(remover(teste, "Dom Casmurro"))
    print(remover(teste, "Nao existe"))

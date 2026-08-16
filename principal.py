# principal.py - so o que CONVERSA com o usuario
from acervo import cadastrar, buscar, listar, remover, mais_antigo


def pedir_ano():
    # int() quebra se o usuario digitar letra. o try segura a queda
    while True:
        try:
            ano = int(input("Ano: "))
            return ano
        except ValueError:
            print("O ano precisa ser um numero. Tente de novo.")


def cadastrar_livro(acervo):
    titulo = input("Titulo: ")
    autor = input("Autor: ")
    ano = pedir_ano()
    cadastrar(acervo, titulo, autor, ano)
    print("Livro cadastrado.")


def consultar_livro(acervo):
    titulo = input("Titulo a consultar: ")
    encontrado = buscar(acervo, titulo)
    if encontrado:
        autor = encontrado.get("autor", "Autor desconhecido")
        ano = encontrado.get("ano", "ano desconhecido")
        print(f"Autor: {autor} | Ano: {ano}")
    else:
        print("Nao esta no acervo.")


def listar_livros(acervo):
    livros = listar(acervo)
    if not livros:
        print("Acervo vazio.")
        return
    for livro in livros:
        titulo = livro.get("titulo", "Titulo desconhecido")
        autor = livro.get("autor", "Autor desconhecido")
        ano = livro.get("ano", "ano desconhecido")
        print(f"{titulo} ({ano}) - {autor}")
    print(f"Total: {len(livros)} livros")


def remover_livro(acervo):
    titulo = input("Titulo a remover: ")
    if remover(acervo, titulo):
        print("Livro removido.")
    else:
        print("Nao esta no acervo.")


def mostrar_mais_antigo(acervo):
    antigo = mais_antigo(acervo)
    if antigo is None:
        print("Acervo vazio.")
        return
    titulo = antigo.get("titulo", "Titulo desconhecido")
    autor = antigo.get("autor", "Autor desconhecido")
    ano = antigo.get("ano", "ano desconhecido")
    print(f"Mais antigo: {titulo} ({ano}) - {autor}")


acervo_livros = []

while True:
    print("\n--- Acervo da Biblioteca ---")
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Listar")
    print("4 - Remover (desafio)")
    print("5 - Mais antigo (desafio)")
    print("0 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar_livro(acervo_livros)
    elif opcao == "2":
        consultar_livro(acervo_livros)
    elif opcao == "3":
        listar_livros(acervo_livros)
    elif opcao == "4":
        remover_livro(acervo_livros)
    elif opcao == "5":
        mostrar_mais_antigo(acervo_livros)
    elif opcao == "0":
        print("Encerrando.")
        break
    else:
        print("Opcao invalida. Tente novamente.")

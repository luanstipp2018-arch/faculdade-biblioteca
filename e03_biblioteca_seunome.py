"""
e03_biblioteca_luastipp.py

Sistema simples de acervo de biblioteca, controlado por menu no terminal.
Sem funcoes (def) - tudo dentro do laco while, usando if/elif pra cada opcao.
"""

acervo = []  # comeca vazio, sem livro fixo no codigo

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
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))

        livro = {"titulo": titulo, "autor": autor, "ano": ano}
        acervo.append(livro)
        print("Livro cadastrado.")

    elif opcao == "2":
        titulo_buscado = input("Titulo a consultar: ").strip().lower()

        encontrado = None
        for livro in acervo:
            if livro["titulo"].strip().lower() == titulo_buscado:
                encontrado = livro
                break

        if encontrado:
            autor = encontrado.get("autor", "Autor desconhecido")
            ano = encontrado.get("ano", "ano desconhecido")
            print(f"Autor: {autor} | Ano: {ano}")
        else:
            print("Nao esta no acervo.")

    elif opcao == "3":
        if not acervo:
            print("Acervo vazio.")
        else:
            for livro in acervo:
                titulo = livro.get("titulo", "Titulo desconhecido")
                autor = livro.get("autor", "Autor desconhecido")
                ano = livro.get("ano", "ano desconhecido")
                print(f"{titulo} ({ano}) - {autor}")

            print(f"Total: {len(acervo)} livros")

    elif opcao == "4":
        titulo_buscado = input("Titulo a remover: ").strip().lower()

        removido = False
        for i, livro in enumerate(acervo):
            if livro["titulo"].strip().lower() == titulo_buscado:
                acervo.pop(i)
                removido = True
                print("Livro removido.")
                break

        if not removido:
            print("Nao esta no acervo.")

    elif opcao == "5":
        if not acervo:
            print("Acervo vazio.")
        else:
            antigo = acervo[0]
            for livro in acervo:
                if livro.get("ano", 9999) < antigo.get("ano", 9999):
                    antigo = livro

            titulo = antigo.get("titulo", "Titulo desconhecido")
            autor = antigo.get("autor", "Autor desconhecido")
            ano = antigo.get("ano", "ano desconhecido")
            print(f"Mais antigo: {titulo} ({ano}) - {autor}")

    elif opcao == "0":
        print("Encerrando.")
        break

    else:
        print("Opcao invalida. Tente novamente.")



import json

def carregar_livros():
    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_livros(lista):
    with open("livros.json", "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, indent=4,ensure_ascii=False)

def adicionar_livro(titulo,paginas,lido):
    livros = carregar_livros()
    livro = {"titulo": titulo, "paginas": paginas, "lido": lido}
    livros.append(livro)
    salvar_livros(livros)
def listar_livros():
    livros = carregar_livros()
    for livro in livros:
        print(f"O livro {livro["titulo"]} tem {livro["paginas"]} de paginas. lido: {livro["lido"]}")

def marcar_como_lido(titulo_busca):
    livros = carregar_livros()
    for livro in livros:
        if livro["titulo"] == titulo_busca:
            livro["lido"] = True
            salvar_livros(livros)
            print("confirmado")
            return True
    return False

def remover_livro(titulo_busca):
    livros = carregar_livros()
    for livro in livros:
        if livro["titulo"] == titulo_busca:
            livros.remove(livro)
            salvar_livros(livros)
            return True
    return False

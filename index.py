def limpa_tela():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    print("Sistema Inicializado com sucesso... ")

    produto = {
        "codigo":"120",
        "nome": "Tenis preto",
        "preco": "1.90",
        "quantidade": "10",
        "categoria": "Calçados"
    }
    print(produto["codigo"])
    print(produto["nome"])
    print(produto["preco"])
    print(produto["quantidade"])
    print(produto["categoria"])
limpa_tela()
main()
import csv

path_arquivo = "vendas.csv"

def ler_csv(nome_do_arquivo_csv: str) -> list[dict]:
    """Função que lê um arquivo e retorna uma lista de dicionários"""
    lista = []
    with open(nome_do_arquivo_csv, mode="r", encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
    return lista


if __name__ == "__main__":
    # 1. Chama a função e guarda o resultado numa variável
    conteudo_csv = ler_csv(path_arquivo)
    
    # 2. Imprime o resultado na tela
    print(conteudo_csv)

def filtrar_produto_nao_entregue(lista: list[dict]) -> list[dict]:
    """Função que filtra produtos onde entrega = True"""
    lista_com_produtos_filtrados = []
    for produto in lista:
        if produto.get("entregue") == "True":
            lista_com_produtos_filtrados.append(produto)
    return lista_com_produtos_filtrados

lista_de_produtos = ler_csv(path_arquivo)
produtos_entregues = filtrar_produto_nao_entregue(lista_de_produtos)
print(produtos_entregues)

def somar_valores_dos_produtos(lista_com_produtos_filtrados: list[dict]) -> int:
    """Soma dos valores """
    valor_total = 0
    for produto in lista_com_produtos_filtrados:
        valor_total += int(produto.get("price"))
    return valor_total

lista_de_produtos = ler_csv(path_arquivo)
produtos_entregues = filtrar_produto_nao_entregue(lista_de_produtos)
valor_dos_produtos_entregues = somar_valores_dos_produtos(produtos_entregues)

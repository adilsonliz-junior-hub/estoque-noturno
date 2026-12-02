
# produtos/almoxarifado.py
# Classe que controla os produtos e as movimentações do estoque.


class Almoxarifado:

    # Construtor: cria o almoxarifado com o nome da unidade
    # e uma lista vazia de produtos.
    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []

    # Adiciona um produto ao almoxarifado.
    def adicionar(self, produto):
        self.produtos.append(produto)

    # Busca um produto pelo código.
    # Devolve o produto encontrado ou None.
    def buscar(self, codigo):
        for p in self.produtos:
            if p.codigo == codigo:
                return p
        return None

    # Registra a entrada de produtos no estoque.
    # Devolve False se o produto não existir.
    def entrada(self, codigo, qtd):
        p = self.buscar(codigo)

        if p is None:
            return False

        p.entrada(qtd)
        return True

    # Registra a saída de produtos do estoque.
    # Devolve False se não encontrar ou não houver estoque.
    def saida(self, codigo, qtd):
        p = self.buscar(codigo)

        if p is None:
            return False

        return p.saida(qtd)

    # Cria uma lista com os dados de todos os produtos.
    def listar(self):
        lista = []

        for p in self.produtos:
            lista.append(p.listar_produtos())

        return lista

    # Monta a solicitação de compra com produtos
    # que precisam de reposição ou estão em falta.
    def solicitacao_compra(self):
        lista = []

        for p in self.produtos:
            if p.situacao() != "OK":
                lista.append({
                    "codigo": p.codigo,
                    "nome": p.nome,
                    "situacao": p.situacao()
                })

        return lista

    # Calcula o valor total dos produtos em estoque.
    def valor_estoque(self):
        total = 0

        for p in self.produtos:
            total = total + (p.quantidade * p.preco)

        return total

    # Devolve todos os dados do almoxarifado em um dicionário.
    def para_dicionario(self):
        return {
            "unidade": self.unidade,
            "total_produtos": len(self.produtos),
            "produtos": self.listar()
        }



# produtos/almoxarifado.py — a classe Almoxarifado guarda os produtos de uma unidade
class Almoxarifado:
    # Construtor: o almoxarifado nasce com o nome da unidade e sem produtos
    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []

    # Guarda um objeto Produto no fim da lista
    def adicionar(self, produto):
        self.produtos.append(produto)

    # 1. buscar(codigo): Percorre a lista e devolve o Produto ou None
    def buscar(self, codigo):
        # Percorre cada produto na lista
        for p in self.produtos:
            # Se encontrar o código correspondente, devolve o objeto
            if p.codigo == codigo:
                return p
        # Se sair do laço e não encontrar nada, devolve None
        return None

    # 2. entrada(codigo, qtd): Adiciona estoque a um produto existente
    def entrada(self, codigo, qtd):
        # Usa o método buscar para encontrar o produto
        p = self.buscar(codigo)
        # Se não encontrar o produto, devolve False
        if p is None:
            return False
        # Se encontrar, chama o método entrada do produto e devolve True
        p.entrada(qtd)
        return True

    # 3. saida(codigo, qtd): Remove estoque de um produto se houver saldo
    def saida(self, codigo, qtd):
        # Usa o método buscar para encontrar o produto
        p = self.buscar(codigo)
        # Se não encontrar o produto, devolve False
        if p is None:
            return False
        # Devolve o retorno do método saida do próprio produto (True ou False)
        return p.saida(qtd)

    # 4. listar(): Devolve uma lista com o dicionário de todos os produtos
    def listar(self):
        lista = []
        # Percorre todos os produtos da unidade
        for p in self.produtos:
            # Adiciona o dicionário do produto gerado pelo método listar_produtos()
            lista.append(p.listar_produtos())
        return lista

    # 5. solicitacao_compra(): Lista produtos que precisam de reposição ou em falta
    def solicitacao_compra(self):
        pedido = []
        # Percorre a lista de produtos
        for p in self.produtos:
            # Verifica se a situação não está OK (ou seja, "Repor" ou "Em falta")
            if p.situacao() != "OK":
                # Cria o dicionário com as três chaves solicitadas
                item = {
                    "codigo": p.codigo,
                    "nome": p.nome,
                    "situacao": p.situacao()
                }
                pedido.append(item)
        return pedido

    # 6. valor_estoque(): Calcula o valor total financeiro em estoque
    def valor_estoque(self):
        total = 0.0
        # Percorre a lista de produtos
        for p in self.produtos:
            # Multiplica a quantidade pelo preço de cada produto e soma ao total
            total = total + (p.quantidade * p.preco)
        return total

    # 7. para_dicionario(): Devolve um resumo estruturado do almoxarifado inteiro
    def para_dicionario(self):
        return {
            "unidade": self.unidade,
            "total_produtos": len(self.produtos),
            "produtos": self.listar()
        }

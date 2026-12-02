class Produto:
   def __init__(self,nome = None,
     preco = 0.0, quantidade = 0,
     categoria = None, peso = 0,codigo
     = None):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.categoria = categoria
        self.peso = peso
        self.codigo = codigo

   def entrada (self,qtd):
      self.quantidade = self.quantidade + qtd

   def retirada(self,qtd):
     if qtd <=self.quantidade:
        self.quantidade + self.quantidade - qtd
        return True 

     return False

     



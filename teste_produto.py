from produto import Produto

p1 = Produto()
p1.nome = "macarrao parafuso"
p1. quantidade = 5 

p2 = Produto()
p2.nome = "molho de tomate"
p2.quantidade = 3

print (f" {p1.nome}: {p1.quantidade} un")
print (f"{p2.nome}: {p2.quantidade}un")


print(p1.listar_produtos())
print (p2.listar_produto())


p1.entrada(30)
print(p1.listar_produto())

p2.retirada(15)
print(p1.listar_produtos())

if p1.retirada(100):
    print("saida registrada")
else:
    print("saida recusada")

    print(p1.listar_produtos())
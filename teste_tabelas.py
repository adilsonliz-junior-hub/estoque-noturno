testes/teste_tabelas.py

# testes/teste_tabelas.py — o banco da avaliação está pronto?

# Só LÊ o banco (não apaga nada). Rode:   python -m testes.teste_tabelas

from banco.conexao import conectar

 

TABELAS = ["produtos", "usuarios", "usuario_papeis",

           "solicitacoes", "solicitacao_itens", "solicitacao_historico"]

 

with conectar() as conexao:

    with conexao.cursor() as cursor:

        cursor.execute("SELECT DATABASE()")

        print("Conectado ao banco:", cursor.fetchone()[0])

        for tabela in TABELAS:

            cursor.execute("SELECT COUNT(*) FROM " + tabela)

            print(tabela.ljust(22), cursor.fetchone()[0], "linha(s)")


testes/teste_repo_solicitacoes.py

# testes/teste_repo_solicitacoes.py — o repositório lê as solicitações do banco?

# Só LÊ o banco (não grava nada). Rode:   python -m testes.teste_repo_solicitacoes

from solicitacoes import repositorio as repo

 

print("Próximo número:", repo.proximo_numero())

 

pedido = repo.buscar("2026-0001")

print("Achou:", pedido.numero, "|", pedido.status)

print("Itens:")

for item in pedido.itens:

    print("  ", item["codigo"], item["nome"], item["quantidade"])

print("Histórico:", len(pedido.historico), "linha(s)")

 

print("Não existe:", repo.buscar("2026-9999"))

 

lista = repo.listar()

print("Total de solicitações:", len(lista))

for p in lista:

    print("  ", p.numero, p.status)
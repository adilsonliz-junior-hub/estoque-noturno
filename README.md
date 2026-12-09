# Entregas – Programação de Aplicativos

API do almoxarifado da **Empresa A**, construída nas aulas de Programação de Aplicativos (SENAI Lages), com Python e FastAPI.

Este repositório tem **tudo o que fizemos até a entrega da API (Aula 4)**. Cada aula está em um commit: use `git log --oneline` para ver a evolução do projeto.

| Aula | O que entrou |
|---|---|
| Aula 0 | Classes `Produto` e `Almoxarifado` |
| Aula 1 | Usuário e cargos com papéis |
| Aula 2 | Login e controle de acesso |
| Aula 3 | Solicitação de compra |
| Aula 4 | O back-end vira API (FastAPI) |

Por enquanto, **todos os dados ficam em listas**, na memória: desligou a API, os pedidos somem. Levar as solicitações de compra para o banco de dados é o trabalho da **Atividade Prática – Banco de Dados**: siga o passo a passo do caderno, a partir da etapa A.0. A pasta `banco/`, os testes novos e o `requirements.txt` completo vêm nos arquivos da atividade, no AVA.

## Como começar

1. Clique em **Fork** (canto superior direito) para criar uma cópia deste repositório na sua conta do GitHub. Se quiser, renomeie a sua cópia para `almoxarifado-seunome`.
2. Clone a **sua cópia** no computador:

   ```
   git clone https://github.com/SEU-USUARIO/entregas-programacao-apps.git
   ```

3. Abra a pasta no VS Code, crie o ambiente virtual e instale as bibliotecas:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Ligue a API para conferir que está tudo certo:

   ```
   python -m uvicorn main:app --reload
   ```

   Abra http://127.0.0.1:8000/docs no navegador.

5. Siga o caderno da atividade. Faça um commit a cada etapa e, no fim, envie com `git push` e cole o link da **sua cópia** no AVA.

## Estrutura

```
├── main.py            liga a API
├── requirements.txt   bibliotecas do projeto
├── api/               dependências e erros da API
├── produtos/          classe, repositório, serviço e rotas de produtos
├── usuarios/          classe, papéis, login, repositório, serviço e rotas de usuários
├── solicitacoes/      solicitação de compra (ainda em lista)
└── testes/            testes de cada parte
```

## Usuários de teste

| Matrícula | Nome | Senha | Papel |
|---|---|---|---|
| 1001 | Ana Souza | senai123 | solicitante (supervisor: 1002) |
| 1002 | Bruno Lima | senai123 | supervisor e solicitante |
| 1003 | Carla Mendes | senai123 | almoxarifado |
| 1004 | Diego Rocha | senai123 | admin |

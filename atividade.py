
# produtos/rotas.py
# Rotas do estoque

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from produtos import servico

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos e estoque"]
)


# Formato da quantidade recebida
class QuantidadeEntrada(BaseModel):
    quantidade: int


# Listar estoque
@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)


# Entrada de produtos
@router.post("/{codigo}/entrada", summary="Registrar entrada")
def entrada(
    codigo: str,
    dados: QuantidadeEntrada,
    quem: UsuarioAtual
):
    return servico.entrada(
        quem,
        codigo,
        dados.quantidade
    )


# Saída de produtos
@router.post("/{codigo}/saida", summary="Registrar saída")
def saida(
    codigo: str,
    dados: QuantidadeEntrada,
    quem: UsuarioAtual
):
    return servico.saida(
        quem,
        codigo,
        dados.quantidade
    )

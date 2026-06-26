from typing import Any, Dict, List

from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

console = Console()


def exibir_marcas(marcas: List[Dict[str, Any]]) -> None:
    tabela = Table(title="Marcas")
    tabela.add_column("ID", justify="right")
    tabela.add_column("Nome")
    tabela.add_column("País")
    for marca in marcas:
        tabela.add_row(str(marca["id"]), marca["name"], marca.get("country", ""))
    console.print(tabela)


def exibir_produtos(produtos: List[Dict[str, Any]], marcas: List[Dict[str, Any]]) -> None:
    mapa_marcas = {marca["id"]: marca["name"] for marca in marcas}
    tabela = Table(title="Produtos")
    tabela.add_column("ID", justify="right")
    tabela.add_column("Nome")
    tabela.add_column("Categoria")
    tabela.add_column("Marca")
    tabela.add_column("Preço", justify="right")
    tabela.add_column("Estoque", justify="right")
    for produto in produtos:
        tabela.add_row(
            str(produto["id"]),
            produto["name"],
            produto["category"],
            mapa_marcas.get(produto.get("brandId"), "-"),
            f"R$ {produto['price']:.2f}",
            str(produto.get("stock", 0)),
        )
    console.print(tabela)


def escolher_marca_por_id(marcas: List[Dict[str, Any]]) -> int:
    escolhas = [str(marca["id"]) for marca in marcas]
    resposta = Prompt.ask(
        "Escolha a marca pelo ID",
        choices=escolhas,
        show_choices=True,
    )
    return int(resposta)


def proximo_id(itens: List[Dict[str, Any]]) -> int:
    if not itens:
        return 1
    return max(item["id"] for item in itens) + 1

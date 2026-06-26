from typing import Dict, List, Optional

from rich.console import Console
from rich.prompt import IntPrompt, Prompt

from .api import criar, atualizar, buscar, excluir
from .marcas import obter_marcas
from .visualizacao import escolher_marca_por_id, exibir_produtos


def obter_produtos() -> List[Dict[str, object]]:
    return buscar("products") or []


def obter_produto(id_produto: int) -> Optional[Dict[str, object]]:
    return buscar(f"products/{id_produto}")


def selecionar_marca() -> Optional[int]:
    marcas = obter_marcas()
    if not marcas:
        Console().print("[yellow]Nenhuma marca cadastrada. Cadastre uma marca antes de criar produtos.[/yellow]")
        return None
    return escolher_marca_por_id(marcas)


def criar_produto() -> None:
    marcas = obter_marcas()
    if not marcas:
        return
    console = Console()
    console.print("[bold]Criar novo produto[/bold]")
    nome = Prompt.ask("Nome do produto").strip()
    categoria = Prompt.ask("Categoria").strip()
    id_marca = selecionar_marca()
    if id_marca is None:
        return
    preco = float(Prompt.ask("Preço", default="0").replace(",", "."))
    estoque = IntPrompt.ask("Estoque", default=0)
    dados = {
        "name": nome,
        "category": categoria,
        "brandId": id_marca,
        "price": preco,
        "stock": estoque,
    }
    criado = criar("products", dados)
    if criado:
        console.print(f"[green]Produto '{criado['name']}' criado com ID {criado['id']}.[/green]")


def atualizar_produto() -> None:
    produtos = obter_produtos()
    marcas = obter_marcas()
    if not produtos:
        Console().print("[yellow]Sem produtos para atualizar.[/yellow]")
        return
    exibir_produtos(produtos, marcas)
    id_produto = IntPrompt.ask("ID do produto a atualizar")
    produto = obter_produto(id_produto)
    if not produto:
        Console().print("[red]Produto não encontrado.[/red]")
        return
    nome = Prompt.ask("Nome", default=produto["name"]).strip()
    categoria = Prompt.ask("Categoria", default=produto["category"]).strip()
    id_marca = selecionar_marca()
    if id_marca is None:
        return
    preco = float(Prompt.ask("Preço", default=str(produto["price"])).replace(",", "."))
    estoque = IntPrompt.ask("Estoque", default=produto.get("stock", 0))
    dados = {
        "id": id_produto,
        "name": nome,
        "category": categoria,
        "brandId": id_marca,
        "price": preco,
        "stock": estoque,
    }
    atualizado = atualizar(f"products/{id_produto}", dados)
    if atualizado:
        Console().print(f"[green]Produto atualizado: {atualizado['name']}.[/green]")


def excluir_produto() -> None:
    produtos = obter_produtos()
    marcas = obter_marcas()
    if not produtos:
        Console().print("[yellow]Sem produtos para excluir.[/yellow]")
        return
    exibir_produtos(produtos, marcas)
    id_produto = IntPrompt.ask("ID do produto a excluir")
    if not Prompt.ask("Confirma exclusão do produto?", choices=["sim", "não"], default="não") == "sim":
        return
    if excluir(f"products/{id_produto}"):
        Console().print(f"[green]Produto {id_produto} excluído.[/green]")


def pesquisa_avancada_produtos() -> None:
    marcas = obter_marcas()
    produtos = obter_produtos()
    if not produtos:
        Console().print("[yellow]Nenhum produto cadastrado para pesquisa.[/yellow]")
        return
    console = Console()
    console.print("[bold]Pesquisa avançada de produtos[/bold]")
    termo_nome = Prompt.ask("Nome contém (deixe vazio para ignorar)", default="").strip().lower()
    termo_categoria = Prompt.ask("Categoria (deixe vazio para ignorar)", default="").strip().lower()
    termo_marca = Prompt.ask("Marca (deixe vazio para ignorar)", default="").strip().lower()
    preco_min = Prompt.ask("Preço mínimo (deixe vazio para ignorar)", default="").strip()
    preco_max = Prompt.ask("Preço máximo (deixe vazio para ignorar)", default="").strip()
    filtrados = []
    mapa_marcas = {marca["id"]: marca["name"] for marca in marcas}
    for produto in produtos:
        if termo_nome and termo_nome not in produto["name"].lower():
            continue
        if termo_categoria and termo_categoria not in produto["category"].lower():
            continue
        if termo_marca and termo_marca not in mapa_marcas.get(produto.get("brandId"), "").lower():
            continue
        if preco_min:
            try:
                if produto["price"] < float(preco_min.replace(",", ".")):
                    continue
            except ValueError:
                console.print("[red]Preço mínimo inválido. Ignorando filtro.[/red]")
        if preco_max:
            try:
                if produto["price"] > float(preco_max.replace(",", ".")):
                    continue
            except ValueError:
                console.print("[red]Preço máximo inválido. Ignorando filtro.[/red]")
        filtrados.append(produto)
    if not filtrados:
        console.print("[yellow]Nenhum produto encontrado com os filtros aplicados.[/yellow]")
        return
    exibir_produtos(filtrados, marcas)

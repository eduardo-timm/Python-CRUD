from typing import Dict, List, Optional

from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt

from .api import criar, atualizar, buscar, excluir
from .visualizacao import exibir_marcas

console = Console()


def obter_marcas() -> List[Dict[str, object]]:
    return buscar("brands") or []


def obter_marca(id_marca: int) -> Optional[Dict[str, object]]:
    return buscar(f"brands/{id_marca}")


def criar_marca() -> None:
    nome = Prompt.ask("Nome da marca").strip()
    pais = Prompt.ask("País de origem").strip()
    if not nome:
        console.print("[red]Nome inválido.[/red]")
        return
    dados = {"name": nome, "country": pais}
    criado = criar("brands", dados)
    if criado:
        console.print(f"[green]Marca '{criado['name']}' criada com ID {criado['id']}.[/green]")


def atualizar_marca() -> None:
    marcas = obter_marcas()
    if not marcas:
        console.print("[yellow]Sem marcas para atualizar.[/yellow]")
        return
    exibir_marcas(marcas)
    id_marca = IntPrompt.ask("ID da marca a atualizar")
    marca = obter_marca(id_marca)
    if not marca:
        console.print("[red]Marca não encontrada.[/red]")
        return
    nome = Prompt.ask("Novo nome", default=marca["name"]).strip()
    pais = Prompt.ask("Novo país", default=marca.get("country", "")).strip()
    dados = {"id": id_marca, "name": nome, "country": pais}
    atualizado = atualizar(f"brands/{id_marca}", dados)
    if atualizado:
        console.print(f"[green]Marca atualizada: {atualizado['name']} ({atualizado['country']}).[/green]")


def excluir_marca() -> None:
    marcas = obter_marcas()
    if not marcas:
        console.print("[yellow]Sem marcas para excluir.[/yellow]")
        return
    exibir_marcas(marcas)
    id_marca = IntPrompt.ask("ID da marca a excluir")
    if not Confirm.ask("Confirma exclusão da marca?"):
        return
    if excluir(f"brands/{id_marca}"):
        console.print(f"[green]Marca {id_marca} excluída.[/green]")

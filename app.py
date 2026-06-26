from rich.console import Console
from rich.prompt import Prompt

from loja.marcas import criar_marca, excluir_marca, atualizar_marca, obter_marcas
from loja.produtos import (
    criar_produto,
    excluir_produto,
    atualizar_produto,
    pesquisa_avancada_produtos,
    obter_produtos,
)
from loja.relatorios import exportar_backup, gerar_grafico, gerar_relatorio_web
from loja.visualizacao import exibir_marcas, exibir_produtos

console = Console()


def menu_principal() -> None:
    while True:
        console.print("\n[bold blue]Loja de Eletrônicos - Sistema de Gerenciamento[/bold blue]")
        console.print("1. CRUD Marca (tabela auxiliar)")
        console.print("2. CRUD Produto (tabela principal)")
        console.print("3. Pesquisa avançada em produtos")
        console.print("4. Gerar gráfico comparativo")
        console.print("5. Gerar página web de produtos")
        console.print("6. Gerar backup da tabela principal")
        console.print("7. Sair")
        escolha = Prompt.ask("Escolha uma opção", choices=[str(i) for i in range(1, 8)], default="1")
        if escolha == "1":
            menu_marcas()
        elif escolha == "2":
            menu_produtos()
        elif escolha == "3":
            pesquisa_avancada_produtos()
        elif escolha == "4":
            gerar_grafico()
        elif escolha == "5":
            gerar_grafico()
            gerar_relatorio_web()
        elif escolha == "6":
            exportar_backup()
        else:
            break


def menu_marcas() -> None:
    while True:
        console.print("\n[bold]Menu Marcas (Tabela Auxiliar)[/bold]")
        console.print("1. Listar marcas")
        console.print("2. Criar marca")
        console.print("3. Atualizar marca")
        console.print("4. Excluir marca")
        console.print("5. Voltar")
        escolha = Prompt.ask("Escolha uma opção", choices=["1", "2", "3", "4", "5"], default="1")
        if escolha == "1":
            console.print("\n")
            exibir_marcas(obter_marcas())
        elif escolha == "2":
            criar_marca()
        elif escolha == "3":
            atualizar_marca()
        elif escolha == "4":
            excluir_marca()
        else:
            break


def menu_produtos() -> None:
    while True:
        console.print("\n[bold]Menu Produtos (Tabela Principal)[/bold]")
        console.print("1. Listar produtos")
        console.print("2. Criar produto")
        console.print("3. Atualizar produto")
        console.print("4. Excluir produto")
        console.print("5. Voltar")
        escolha = Prompt.ask("Escolha uma opção", choices=["1", "2", "3", "4", "5"], default="1")
        if escolha == "1":
            exibir_produtos(obter_produtos(), obter_marcas())
        elif escolha == "2":
            criar_produto()
        elif escolha == "3":
            atualizar_produto()
        elif escolha == "4":
            excluir_produto()
        else:
            break


if __name__ == "__main__":
    menu_principal()

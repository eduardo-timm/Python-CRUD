import csv
import json
import os
import webbrowser

import plotly.graph_objects as go
from plotly.subplots import make_subplots
from rich.console import Console
from rich.prompt import Prompt

from .marcas import obter_marcas
from .produtos import obter_produtos


def gerar_grafico() -> None:
    produtos = obter_produtos()
    marcas = obter_marcas()
    console = Console()
    if not produtos:
        console.print("[yellow]Nenhum produto para gerar gráfico.[/yellow]")
        return
    mapa_marcas = {marca["id"]: marca["name"] for marca in marcas}
    categoria_contagem = {}
    marca_contagem = {}
    for produto in produtos:
        categoria_contagem[produto["category"]] = categoria_contagem.get(produto["category"], 0) + 1
        nome_marca = mapa_marcas.get(produto.get("brandId"), "Sem marca")
        marca_contagem[nome_marca] = marca_contagem.get(nome_marca, 0) + 1
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Produtos por Categoria", "Produtos por Marca"),
        specs=[[{"type": "bar"}, {"type": "bar"}]]
    )
    
    fig.add_trace(
        go.Bar(x=list(categoria_contagem.keys()), y=list(categoria_contagem.values()),
               marker_color="#2a9d8f", name="Categoria", showlegend=False),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=list(marca_contagem.keys()), y=list(marca_contagem.values()),
               marker_color="#264653", name="Marca", showlegend=False),
        row=1, col=2
    )
    
    fig.update_layout(height=500, showlegend=False, title_text="Análise de Produtos")
    fig.update_xaxes(title_text="Categoria", row=1, col=1)
    fig.update_xaxes(title_text="Marca", row=1, col=2)
    fig.update_yaxes(title_text="Quantidade", row=1, col=1)
    fig.update_yaxes(title_text="Quantidade", row=1, col=2)
    
    os.makedirs("output", exist_ok=True)
    caminho = os.path.join("output", "products_group.html")
    fig.write_html(caminho)
    
    console.print(f"[green]Gráfico interativo aberto no navegador![/green]")
    webbrowser.open(f"file://{os.path.abspath(caminho)}")


def gerar_relatorio_web() -> None:
    produtos = obter_produtos()
    marcas = obter_marcas()
    console = Console()
    if not produtos:
        console.print("[yellow]Nenhum produto para gerar relatório web.[/yellow]")
        return
    mapa_marcas = {marca["id"]: marca["name"] for marca in marcas}
    linhas_html = []
    for produto in produtos:
        linhas_html.append(
            "<tr>"
            f"<td>{produto['id']}</td>"
            f"<td>{produto['name']}</td>"
            f"<td>{produto['category']}</td>"
            f"<td>{mapa_marcas.get(produto.get('brandId'), 'Sem marca')}</td>"
            f"<td>R$ {produto['price']:.2f}</td>"
            f"<td>{produto.get('stock', 0)}</td>"
            "</tr>"
        )
    html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Relatório de Produtos - Loja de Eletrônicos</title>
  <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 1rem; }}
    table {{ border-collapse: collapse; width: 100%; margin-bottom: 2rem; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
    th {{ background: #293241; color: white; }}
    tr:nth-child(even) {{ background: #f3f3f3; }}
    .header {{ margin-bottom: 2rem; }}
    #grafico {{ width: 100%; height: 500px; }}
  </style>
</head>
<body>
  <div class="header">
    <h1>Relatório de Produtos</h1>
    <p>Dados atualizados da tabela principal de produtos da loja de eletrônicos.</p>
  </div>
  <table>
    <thead>
      <tr>
        <th>ID</th>
        <th>Nome</th>
        <th>Categoria</th>
        <th>Marca</th>
        <th>Preço</th>
        <th>Estoque</th>
      </tr>
    </thead>
    <tbody>
      {''.join(linhas_html)}
    </tbody>
  </table>
  <h2>Gráfico Comparativo</h2>
  <div id="grafico"></div>
  <script>
    var categorias = {json.dumps(list(dict.fromkeys([p['category'] for p in produtos])))};
    var marcas = {json.dumps(list(dict.fromkeys([mapa_marcas.get(p.get('brandId'), 'Sem marca') for p in produtos])))};
    
    var cat_contagem = {{}};
    var marca_contagem = {{}};
    
    {json.dumps(produtos)}.forEach(function(p) {{
      cat_contagem[p.category] = (cat_contagem[p.category] || 0) + 1;
      var marca = Object.entries({json.dumps(mapa_marcas)}).find(e => e[0] == p.brandId)?.[1] || "Sem marca";
      marca_contagem[marca] = (marca_contagem[marca] || 0) + 1;
    }});
    
    var trace1 = {{
      x: Object.keys(cat_contagem),
      y: Object.values(cat_contagem),
      type: 'bar',
      marker: {{color: '#2a9d8f'}},
      name: 'Por Categoria'
    }};
    
    var trace2 = {{
      x: Object.keys(marca_contagem),
      y: Object.values(marca_contagem),
      type: 'bar',
      marker: {{color: '#264653'}},
      name: 'Por Marca'
    }};
    
    var data = [trace1, trace2];
    var layout = {{
      title: 'Análise de Produtos',
      xaxis: {{title: 'Categoria / Marca'}},
      yaxis: {{title: 'Quantidade'}},
      barmode: 'group'
    }};
    
    Plotly.newPlot('grafico', data, layout);
  </script>
</body>
</html>
"""
    os.makedirs("output", exist_ok=True)
    caminho_html = os.path.join("output", "products_report.html")
    with open(caminho_html, "w", encoding="utf-8") as arquivo_html:
        arquivo_html.write(html)
    console.print(f"[green]Página web gerada em {caminho_html}[/green]")
    webbrowser.open(f"file://{os.path.abspath(caminho_html)}")


def exportar_backup() -> None:
    produtos = obter_produtos()
    console = Console()
    if not produtos:
        console.print("[yellow]Nenhum produto para exportar backup.[/yellow]")
        return
    tipo = Prompt.ask("Escolha o formato de backup", choices=["csv", "json"], default="json")
    os.makedirs("output", exist_ok=True)
    if tipo == "csv":
        caminho_csv = os.path.join("output", "backup_products.csv")
        with open(caminho_csv, "w", encoding="utf-8", newline="") as arquivo_csv:
            escritor = csv.writer(arquivo_csv)
            escritor.writerow(["id", "name", "category", "brandId", "price", "stock"])
            for produto in produtos:
                escritor.writerow([
                    produto["id"],
                    produto["name"],
                    produto["category"],
                    produto.get("brandId", ""),
                    produto["price"],
                    produto.get("stock", 0),
                ])
        console.print(f"[green]Backup CSV salvo em {caminho_csv}[/green]")
    else:
        caminho_json = os.path.join("output", "backup_products.json")
        with open(caminho_json, "w", encoding="utf-8") as arquivo_json:
            json.dump(produtos, arquivo_json, ensure_ascii=False, indent=2)
        console.print(f"[green]Backup JSON salvo em {caminho_json}[/green]")

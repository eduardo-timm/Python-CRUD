# Loja de Eletrônicos - Projeto Python + JSON Server

Este projeto implementa uma aplicação Python que manipula dados de uma API JSON Server para uma loja de eletrônicos.

## Estrutura do projeto

- `app.py` - entrada principal em Python e menu principal
- `loja/` - pacote Python com os módulos do sistema
	- `loja/api.py` - cliente HTTP para a API JSON Server
	- `loja/marcas.py` - CRUD e operações de marcas
	- `loja/produtos.py` - CRUD, pesquisa avançada e regras para produtos
	- `loja/relatorios.py` - gráfico, relatório web e backup
	- `loja/visualizacao.py` - exibição de tabelas e seleção de marca
- `data/db.json` - banco de dados JSON Server com tabelas `brands` e `products`
- `package.json` - dependência `json-server` para iniciar a API
- `requirements.txt` - dependências Python

## Requisitos atendidos

1. CRUD completo em tabela auxiliar `brands`
2. CRUD completo em tabela principal `products` com seleção de `brand` usando `Prompt.ask`
3. Pesquisa avançada em `products` com atributos como nome, categoria, marca e faixa de preço
4. Gráfico comparando produto por marca e categoria
5. Página web gerada em `products_report.html`
6. Backup de `products` em CSV (`backup_products.csv`) ou JSON (`backup_products.json`)

## Setup

### 1. Instalar dependências Node.js (JSON Server)

Se tiver Node.js instalado:

npm install
```powershell
cd "c:\Users\EDUARDOTIMMMENDES\Desktop\TrabalhoSegundaFinal"
npm install
```

### 2. Iniciar JSON Server

```powershell
npm run start:server
```

A API estará disponível em `http://localhost:3000`.

### 3. Instalar dependências Python

```powershell
python -m pip install -r requirements.txt
```

### 4. Executar a aplicação

```powershell
python app.py
```

## Observações

- O menu principal permite navegar entre operações de marcas, produtos, pesquisa, geração de gráficos, página HTML e backup.
- A página `products_report.html` é atualizada com os dados atuais de `products`.
- Os backups são salvos em `backup_products.csv` ou `backup_products.json`.

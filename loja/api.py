import requests
from typing import Any, Dict, Optional

from rich.console import Console

API_BASE_URL = "http://localhost:3000"
console = Console()


def buscar(endpoint: str, params: Dict[str, Any] = None) -> Optional[Any]:
    try:
        resposta = requests.get(f"{API_BASE_URL}/{endpoint}", params=params or {})
        resposta.raise_for_status()
        return resposta.json()
    except requests.RequestException as erro:
        console.print(f"[red]Erro na requisição GET {endpoint}: {erro}")
        return None


def criar(endpoint: str, dados: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    try:
        resposta = requests.post(f"{API_BASE_URL}/{endpoint}", json=dados)
        resposta.raise_for_status()
        return resposta.json()
    except requests.RequestException as erro:
        console.print(f"[red]Erro na requisição POST {endpoint}: {erro}")
        return None


def atualizar(endpoint: str, dados: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    try:
        resposta = requests.put(f"{API_BASE_URL}/{endpoint}", json=dados)
        resposta.raise_for_status()
        return resposta.json()
    except requests.RequestException as erro:
        console.print(f"[red]Erro na requisição PUT {endpoint}: {erro}")
        return None


def excluir(endpoint: str) -> bool:
    try:
        resposta = requests.delete(f"{API_BASE_URL}/{endpoint}")
        resposta.raise_for_status()
        return True
    except requests.RequestException as erro:
        console.print(f"[red]Erro na requisição DELETE {endpoint}: {erro}")
        return False

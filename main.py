from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Tuple, List, Optional

# GUI para escolher diretório (aparece só a caixa de diálogo)
try:
    from tkinter import Tk, filedialog  # stdlib
except Exception:  # headless? segue sem tkinter
    Tk = None
    filedialog = None

from openpyxl import Workbook  # precisa do pacote openpyxl


PROC_REGEX = re.compile(r"(?i)\bproc\.?\s*([0-9][0-9.\-]*)")


def parse_pasta(nome_pasta: str) -> Tuple[str, Optional[str]]:
    """
    Extrai "Nome" e "Processo" de um nome de pasta padronizado como:
    'Nome do Cliente - Proc 1234567-89.2024.1.11.0011'
    - Aceita 'Proc' ou 'Proc.' e espaçamentos.
    - Se não achar processo, retorna Processo=None.
    """
    m = PROC_REGEX.search(nome_pasta)
    processo = m.group(1) if m else None

    # Regra principal: tudo antes de " - " é o Nome
    if " - " in nome_pasta:
        nome = nome_pasta.split(" - ", 1)[0].strip()
    else:
        # Se não tem " - ", mas achou "Proc", pega o trecho antes do match
        if m:
            nome = nome_pasta[: m.start()].rstrip(" -").strip()
        else:
            nome = nome_pasta.strip()

    return nome, processo


def escolher_diretorio_interativo() -> Optional[Path]:
    if Tk is None or filedialog is None:  # ambiente sem GUI
        return None
    root = Tk()
    root.withdraw()
    caminho = filedialog.askdirectory(title="Selecione a pasta com as pastas de processos")
    root.update()
    root.destroy()
    return Path(caminho) if caminho else None


def coletar_pastas(base: Path) -> List[str]:
    """Lista nomes de subpastas imediatas (ignora arquivos)."""
    return sorted(p.name for p in base.iterdir() if p.is_dir())


def escrever_excel(saida: Path, linhas: List[Tuple[str, Optional[str]]]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Pastas"
    ws.append(["Nome", "Processo"])
    for nome, proc in linhas:
        ws.append([nome, proc or ""])
    # Larguras básicas
    ws.column_dimensions["A"].width = 50
    ws.column_dimensions["B"].width = 28
    wb.save(saida)


def main() -> None:
    parser = argparse.ArgumentParser(description="Lê nomes de pastas e gera Excel com Nome | Processo.")
    parser.add_argument("--dir", type=str, help="Caminho da pasta base (opcional; se não passar, abre seletor)")
    parser.add_argument("--out", type=str, default="pastas_processos.xlsx", help="Nome do arquivo Excel de saída")
    args = parser.parse_args()

    base = Path(args.dir).expanduser() if args.dir else escolher_diretorio_interativo()
    if not base:
        raise SystemExit("Nenhuma pasta selecionada.")
    if not base.exists() or not base.is_dir():
        raise SystemExit(f"Caminho inválido: {base}")

    nomes_pastas = coletar_pastas(base)
    linhas = [parse_pasta(p) for p in nomes_pastas]

    saida = Path(args.out).resolve()
    escrever_excel(saida, linhas)

    print(f"✅ Gerado: {saida}")
    print(f"Pastas lidas em: {base}")
    if any(proc is None for _, proc in linhas):
        faltantes = sum(1 for _, proc in linhas if proc is None)
        print(f"⚠️  {faltantes} pasta(s) sem número de processo detectado.")
        print("    Verifique o padrão esperado: 'Nome - Proc 0000000-00.0000.0.00.0000'.")


if __name__ == "__main__":
    main()

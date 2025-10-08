# 🗂️ Listar Pastas — Leitor de Pastas e Gerador de Planilha

Este utilitário em Python permite **ler automaticamente os nomes de subpastas** em um diretório e gerar um **arquivo Excel (.xlsx)** com duas colunas:

| Nome           | Processo                  |
| -------------- | ------------------------- |
| João da Silva | 5551234-99.2024.1.74.0111 |
| Maria Souza    | 1222249-12.2023.8.90.0321 |

---

## 🚀 Funcionalidades

- Seleciona uma pasta via interface gráfica (janela do Windows).
- Lê todas as subpastas (nível 1) e extrai:
  - **Nome** → antes do “ - ”
  - **Processo** → após “Proc” (ou “Proc.”).
- Gera um arquivo Excel `pastas_processos.xlsx` automaticamente.
- Compatível com Windows, WSL2 e Linux.

---

## 🧱 Estrutura do Projeto (padrão UV)

```
Listar_Pastas/
├── main.py 
├── pyproject.toml
└── README.md
```

---

## 🧩 Instalação e Execução

Este projeto usa o [**UV**](https://docs.astral.sh/uv/) como gerenciador moderno de ambientes e dependências (substitui `pip` e `venv`).

### 1️⃣ Criar o projeto

```bash
uv init --package pastas_excel
cd pastas_excel
uv add openpyxl
```

### 2️⃣ Executar o script

```bash
uv run pastas_excel
```

> 💡 Ao rodar, abrirá uma janela para escolher a pasta.
> O resultado será salvo como `pastas_processos.xlsx` no mesmo diretório.

---

## ⚙️ Gerar Executável (.exe)

Para gerar um executável independente de Python:

```bash
uv add pyinstaller
uv run pyinstaller --onefile --noconsole main.py
```

O executável será criado em:

```
dist/main.exe
```

### Renomear (opcional):

```bash
mv dist/main.exe dist/PastasProcessos.exe
```

### Personalizar nome e ícone:

```bash
uv run pyinstaller --onefile --noconsole --name "Pastas Processos" --icon "icon.ico" main.py
```

---

## 🧰 Estrutura do Excel Gerado

| Nome                        | Processo                  |
| --------------------------- | ------------------------- |
| Kevin teste de Paulo        | 5456779-44.2025.8.13.0116 |
| Laurencio teste Serra Filho | 1234195-80.2025.8.13.0116 |
| ...                         | ...                       |

O arquivo é salvo com:

- Planilha: **“Pastas”**
- Largura automática nas colunas
- Codificação UTF-8

---

## ⚠️ Observações

- Subpastas **sem número de processo** aparecerão com a coluna “Processo” vazia.
- O formato esperado é:
  ```
  Nome do Cliente - Proc 5000000-00.2025.1.11.0000
  ```
- O script lê **apenas o primeiro nível** de subpastas (não é recursivo).

---

## 📄 Licença

Distribuído sob a licença MIT.
Feito com 💙 em Python 3.12 + UV.

---

## 👨‍💻 Autor

**Caique** — Automação Legal Ops ⚖️
💼 Desenvolvido para otimizar rotinas de leitura e controle de pastas jurídicas.

# 🗂 Organizador de Downloads

💻 **Projeto Pessoal em Python**  
Script que organiza automaticamente sua pasta **Downloads** no Windows, separando arquivos por tipo e gerando relatórios diários. Ideal para quem busca **automação, organização e produtividade**.

---

## 🚀 Funcionalidades

- 📁 Criação automática de pastas reservadas:
  - Documentos, Imagens, Vídeos, Planilhas, Executáveis, Compactados e Relatório
- 🔄 Movimentação de arquivos de acordo com extensão
- 📝 Geração de **relatórios diários**:
  - Arquivos movidos
  - Arquivos duplicados (não movidos)
  - Contagem de arquivos por pasta
- ⚡ Execução automática no **login do Windows** via Agendador de Tarefas

---

## 🛠 Tecnologias e Habilidades

- Linguagem: **Python 3.x**
- Módulos padrão: `os`, `shutil`, `datetime`
- Automação de tarefas no **Windows**
- Boas práticas de organização e logs
- Pensamento em produtividade e processos repetitivos

---

## 📂 Estrutura de Pastas

| Pasta       | Extensões                                         |
|------------|--------------------------------------------------|
| Documentos  | `.pdf`, `.docx`, `.txt`                          |
| Imagens     | `.jpg`, `.jpeg`, `.png`                          |
| Vídeos      | `.mp4`, `.avi`                                   |
| Planilhas   | `.xlsx`, `.csv`                                  |
| Executáveis | `.exe`                                           |
| Compactados | `.zip`, `.rar`                                   |
| Relatório   | `.txt` (logs gerados diariamente)               |

---

## ⚡ Como usar

1. Baixe o script `main.py`.
2. Ajuste os caminhos se necessário:
```python
PASTA_RAIZ = r"C:\Users\PC\Downloads"
PASTA_RELATORIO = os.path.join(PASTA_RAIZ, "Relatorio")
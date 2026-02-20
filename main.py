import os
import shutil
from datetime import datetime

# ===== CONFIGURAÇÃO =====

PASTA_RAIZ = r"C:\Users\PC\Downloads"
PASTA_RELATORIO = os.path.join(PASTA_RAIZ, "Relatorio")

PASTAS_RESERVADAS = [
    "Documentos",
    "Imagens",
    "Videos",
    "Planilhas",
    "Executaveis",
    "Compactados",
    "Relatorio"
]

EXTENSOES_MAPA = {
    "Documentos": [".pdf", ".docx", ".txt"],
    "Imagens": [".jpg", ".png", ".jpeg"],
    "Videos": [".mp4", ".avi"],
    "Planilhas": [".xlsx", ".csv"],
    "Executaveis": [".exe"],
    "Compactados": [".zip", ".rar"]
}

# =========================

def criar_pastas_reservadas():
    for pasta in PASTAS_RESERVADAS:
        caminho = os.path.join(PASTA_RAIZ, pasta)
        os.makedirs(caminho, exist_ok=True)

def obter_pasta_destino(extensao):
    for pasta, extensoes in EXTENSOES_MAPA.items():
        if extensao.lower() in extensoes:
            return pasta
    return None

def organizar_pasta():

    arquivos_movidos = []
    arquivos_duplicados = []

    for item in os.listdir(PASTA_RAIZ):

        caminho_completo = os.path.join(PASTA_RAIZ, item)

        if os.path.isdir(caminho_completo):
            continue  # Ignorar pastas

        nome, extensao = os.path.splitext(item)
        pasta_destino = obter_pasta_destino(extensao)

        if pasta_destino:

            destino = os.path.join(PASTA_RAIZ, pasta_destino, item)

            if os.path.exists(destino):
                arquivos_duplicados.append(item)
            else:
                shutil.move(caminho_completo, destino)
                arquivos_movidos.append(item)

    return arquivos_movidos, arquivos_duplicados

def gerar_relatorio(movidos, duplicados):

    if not movidos and not duplicados:
        return  # Não gera relatório se nada mudou

    os.makedirs(PASTA_RELATORIO, exist_ok=True)

    data = datetime.now().strftime("%Y-%m-%d")
    caminho_relatorio = os.path.join(PASTA_RELATORIO, f"Relatorio_{data}.txt")

    with open(caminho_relatorio, "a", encoding="utf-8") as f:

        f.write(f"\n===== {datetime.now().strftime('%H:%M:%S')} =====\n")

        if movidos:
            f.write("\nArquivos Movidos:\n")
            for arq in movidos:
                f.write(f"- {arq}\n")

        if duplicados:
            f.write("\nArquivos Duplicados (não movidos):\n")
            for arq in duplicados:
                f.write(f"- {arq}\n")

        f.write("\nResumo:\n")
        for pasta in EXTENSOES_MAPA.keys():
            caminho = os.path.join(PASTA_RAIZ, pasta)
            total = len(os.listdir(caminho))
            f.write(f"{pasta}: {total} arquivos\n")

if __name__ == "__main__":

    criar_pastas_reservadas()

    movidos, duplicados = organizar_pasta()

    gerar_relatorio(movidos, duplicados)

    print("Processo finalizado.")

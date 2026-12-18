from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

BASE_DIR = Path(__file__).resolve().parent
ALVO_DIR = BASE_DIR / "arquivos_teste"
CHAVE_PATH = BASE_DIR / "chave.key"
ARQUIVOS_IGNORADOS = {"LEIA_ME_RESGATE.txt"}


def descriptografar_pasta(pasta_alvo: Path, caminho_chave: Path) -> None:
    if not caminho_chave.exists():
        raise FileNotFoundError("Arquivo 'chave.key' não encontrado.")
    if not pasta_alvo.exists():
        raise NotADirectoryError(f"Diretório alvo inválido: {pasta_alvo}")

    fernet = Fernet(caminho_chave.read_bytes())
    restaurados = 0

    for arquivo in pasta_alvo.rglob("*"):
        if not arquivo.is_file() or arquivo.name in ARQUIVOS_IGNORADOS:
            continue

        try:
            dados_decifrados = fernet.decrypt(arquivo.read_bytes())
            arquivo.write_bytes(dados_decifrados)
            restaurados += 1
            print(f"[RESTAURADO] {arquivo.name}")
        except InvalidToken:
            print(f"[IGNORADO / CHAVE INVÁLIDA OU JÁ ABERTO] {arquivo.name}")

    print(f"\n[+] Processo concluído. Arquivos restaurados: {restaurados}")


if __name__ == "__main__":
    descriptografar_pasta(ALVO_DIR, CHAVE_PATH)

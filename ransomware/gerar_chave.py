from pathlib import Path
from cryptography.fernet import Fernet


def gerar_chave(caminho_chave: Path) -> None:
    chave = Fernet.generate_key()
    caminho_chave.write_bytes(chave)
    print(f"[+] Chave gerada com sucesso em: {caminho_chave.resolve()}")


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent
    gerar_chave(BASE_DIR / "chave.key")

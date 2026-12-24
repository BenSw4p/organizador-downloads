import winreg
from pathlib import Path

def pasta_downloads():
    try:
        chave = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders",
        )
        caminho, _ = winreg.QueryValueEx(
            chave, "{374DE290-123F-4565-9164-39C4925E467B}"
        )
        return Path(caminho)
    except OSError:
        return Path.home() / "Downloads"

downloads = pasta_downloads()

categorias = {
    ".exe": "Programas",
    ".msi": "Programas",
    ".png": "Imagens",
    ".jpg": "Imagens",
    ".jpeg": "Imagens",
    ".webp": "Imagens",
    ".gif": "Imagens",
    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".xlsx": "Planilhas",
    ".csv": "Planilhas",
    ".mp4": "Vídeos",
    ".mkv": "Vídeos",
    ".mp3": "Áudios",
    ".wav": "Áudios",
    ".zip": "Compactados",
    ".rar": "Compactados",
    ".7z": "Compactados",
    ".py": "Código",
    ".html": "Código",
    ".css": "Código",
    ".js": "Código",
}

for arquivo in downloads.iterdir():
    if arquivo.is_file():
        extensao = arquivo.suffix.lower()
        categoria = categorias.get(extensao, "Outros")
        print(f"{arquivo.name} -> {categoria}")

confirmacao = input("\nMover os arquivos para as pastas? (s/n): ")

if confirmacao.lower() != "s":
    print("Cancelado, nada foi movido.")
else:
    for arquivo in list(downloads.iterdir()):
        if arquivo.is_file():
            extensao = arquivo.suffix.lower()
            categoria = categorias.get(extensao, "Outros")
            destino = downloads / categoria
            destino.mkdir(exist_ok=True)

            if (destino / arquivo.name).exists():
                print(f"Pulado, já existe: {arquivo.name}")
            else:
                arquivo.rename(destino / arquivo.name)
                print(f"Movido: {arquivo.name} -> {categoria}")

    print("Organização concluída!")

    input("\nAperte Enter para sair...")
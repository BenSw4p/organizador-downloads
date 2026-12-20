from pathlib import Path
import tkinter as tk
from tkinter import messagebox

downloads = Path.home() / "Downloads"

categorias = {
    ".exe": "Programas", ".msi": "Programas",
    ".png": "Imagens", ".jpg": "Imagens", ".jpeg": "Imagens",
    ".webp": "Imagens", ".gif": "Imagens",
    ".pdf": "Documentos", ".docx": "Documentos", ".txt": "Documentos",
    ".xlsx": "Planilhas", ".csv": "Planilhas",
    ".mp4": "Vídeos", ".mkv": "Vídeos",
    ".mp3": "Áudios", ".wav": "Áudios",
    ".zip": "Compactados", ".rar": "Compactados", ".7z": "Compactados",
    ".py": "Código", ".html": "Código", ".css": "Código", ".js": "Código",
}


def mostrar(texto):
    caixa.insert(tk.END, texto + "\n")
    caixa.see(tk.END)


def listar():
    caixa.delete("1.0", tk.END)
    arquivos = [a for a in downloads.iterdir() if a.is_file()]
    if not arquivos:
        mostrar("Nenhum arquivo solto na Downloads. Tudo organizado!")
        return
    for arquivo in arquivos:
        categoria = categorias.get(arquivo.suffix.lower(), "Outros")
        mostrar(f"{arquivo.name} -> {categoria}")


def organizar():
    if not messagebox.askyesno("Confirmar", "Mover os arquivos para as pastas?"):
        mostrar("Cancelado, nada foi movido.")
        return
    for arquivo in list(downloads.iterdir()):
        if arquivo.is_file():
            categoria = categorias.get(arquivo.suffix.lower(), "Outros")
            destino = downloads / categoria
            destino.mkdir(exist_ok=True)
            if (destino / arquivo.name).exists():
                mostrar(f"Pulado, já existe: {arquivo.name}")
            else:
                arquivo.rename(destino / arquivo.name)
                mostrar(f"Movido: {arquivo.name} -> {categoria}")
    mostrar("Organização concluída!")


janela = tk.Tk()
janela.title("Organizador de Downloads")
janela.geometry("640x480")

caixa = tk.Text(janela)
caixa.pack(fill="both", expand=True, padx=10, pady=10)

botoes = tk.Frame(janela)
botoes.pack(pady=(0, 10))

tk.Button(botoes, text="Listar arquivos", command=listar).pack(side="left", padx=5)
tk.Button(botoes, text="Organizar", command=organizar).pack(side="left", padx=5)

janela.mainloop()
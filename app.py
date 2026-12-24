from pathlib import Path
from pathlib import Path
from tkinter import filedialog
import winreg
import sys
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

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

def escolher_pasta():
    global downloads
    escolhida = filedialog.askdirectory(title="Escolha a pasta para organizar")
    if escolhida:
        downloads = Path(escolhida)
        mostrar(f"Pasta escolhida: {downloads}")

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
    caixa.insert("end", texto + "\n")
    caixa.see("end")


def listar():
    caixa.delete("1.0", "end")
    arquivos = [a for a in downloads.iterdir() if a.is_file()]
    if not arquivos:
        mostrar("Nenhum arquivo solto na Downloads. Tudo organizado!")
        return
    for arquivo in arquivos:
        categoria = categorias.get(arquivo.suffix.lower(), "Outros")
        mostrar(f"{arquivo.name} -> {categoria}")

def confirmar():
    resultado = {"valor": False}

    dialogo = ctk.CTkToplevel(janela)
    dialogo.title("Confirmar")
    dialogo.geometry("380x190")
    dialogo.resizable(False, False)
    dialogo.transient(janela)
    dialogo.grab_set()

    ctk.CTkLabel(
        dialogo,
        text="Mover os arquivos para as pastas?",
        font=("Segoe UI", 16, "bold"),
    ).pack(pady=(28, 8))

    ctk.CTkLabel(dialogo, text="Nada será apagado.").pack(pady=(0, 20))

    def responder(valor):
        resultado["valor"] = valor
        dialogo.destroy()

    botoes = ctk.CTkFrame(dialogo, fg_color="transparent")
    botoes.pack()

    ctk.CTkButton(botoes, text="Sim, organizar", width=140, height=38,
                  command=lambda: responder(True)).pack(side="left", padx=6)
    ctk.CTkButton(botoes, text="Não", width=100, height=38,
                  fg_color="gray40", hover_color="gray30",
                  command=lambda: responder(False)).pack(side="left", padx=6)

    janela.wait_window(dialogo)
    return resultado["valor"]

def organizar():
    if not confirmar():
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

def caminho_recurso(nome):
    base = getattr(sys, "_MEIPASS", Path(__file__).parent)
    return Path(base) / nome

janela = ctk.CTk()
janela.title("Organizador de Downloads")
janela.geometry("680x520")
janela.iconbitmap(caminho_recurso("icone.ico"))

titulo = ctk.CTkLabel(janela, text="Organizador de Downloads", font=("Segoe UI", 22, "bold"))
titulo.pack(pady=(16, 4))

subtitulo = ctk.CTkLabel(janela, text="Lista, categoriza e move com a sua confirmação. Não apaga nada.")
subtitulo.pack(pady=(0, 12))

caixa = ctk.CTkTextbox(janela, font=("Consolas", 13))
caixa.pack(fill="both", expand=True, padx=16, pady=(0, 12))

botoes = ctk.CTkFrame(janela, fg_color="transparent")
botoes.pack(pady=(0, 16))

ctk.CTkButton(botoes, text="Listar arquivos", command=listar, width=160, height=38).grid(row=0, column=0, padx=6)
ctk.CTkButton(botoes, text="Organizar", command=organizar, width=160, height=38).grid(row=0, column=1, padx=6)
ctk.CTkButton(botoes, text="Escolher pasta", command=escolher_pasta, width=160, height=38).grid(row=0, column=2, padx=6)

janela.mainloop()
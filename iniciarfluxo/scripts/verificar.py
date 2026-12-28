"""Mostra o que está instalado e o que falta para o fluxo. Não instala nada."""
import importlib.util, re, shutil, subprocess, sys

falta = []

def diz(nome, ok, detalhe=""):
    print(("OK    " if ok else "FALTA ") + nome + (f" ({detalhe})" if detalhe else ""))
    if not ok:
        falta.append(nome)

def versao(cmd):
    caminho = shutil.which(cmd[0])
    if not caminho:
        return None
    try:
        r = subprocess.run([caminho, *cmd[1:]], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    m = re.search(r"(\d+)\.(\d+)", r.stdout + r.stderr)
    return (int(m[1]), int(m[2])) if r.returncode == 0 and m else None

def main():
    v = sys.version_info
    diz("Python 3.11+", v >= (3, 11), f"{v.major}.{v.minor}")
    for nome, cmd, minimo in [("Node.js 22.19+", ["node", "--version"], (22, 19)),
                              ("npx", ["npx", "--version"], (0, 0)),
                              ("FFmpeg", ["ffmpeg", "-version"], (0, 0)),
                              ("ffprobe", ["ffprobe", "-version"], (0, 0))]:
        x = versao(cmd)
        diz(nome, x is not None and x >= minimo, "%d.%d" % x if x else "")
    for nome, modulo in [("faster-whisper", "faster_whisper"), ("numpy", "numpy"), ("pillow", "PIL"),
                         ("opencv-python", "cv2"), ("scenedetect", "scenedetect"), ("requests", "requests"),
                         ("yt-dlp", "yt_dlp"), ("playwright", "playwright")]:
        diz(nome, importlib.util.find_spec(modulo) is not None)
    print("\nTudo certo. Falta conferir o HyperFrames: npx --yes hyperframes doctor"
          if not falta else "\nFaltam: " + ", ".join(falta))
    return 1 if falta else 0

sys.exit(main())

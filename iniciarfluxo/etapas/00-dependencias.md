# Antes de começar: conferir as dependências

Faça isto na primeira vez, antes de qualquer pergunta sobre o vídeo. Se `Trabalho/estado.md` já disser que as dependências estão ok neste computador, pule.

## Conferir
Rode o script desta skill: `python scripts/verificar.py` (no Windows, `py`; o caminho é relativo à pasta da skill). Se o Python não existir, ele é o primeiro item a instalar.
Quando houver o ambiente `~/fluxo-python` (macOS e Linux), rode o script com o Python dele.

## Instalar o que faltar
1. Mostre em uma lista curta o que falta, para que serve e o tamanho aproximado do que der para saber.
2. Peça um único "sim" para instalar tudo.
3. Instale, rode o script de novo e diga o que ainda falta. Não finja que deu certo.

| Ferramenta | Para que serve | Windows | macOS | Linux |
|---|---|---|---|---|
| Python 3.11+ | Scripts | `winget install -e --id Python.Python.3.12` | `brew install python` | `sudo apt install python3 python3-venv python3-pip` |
| Node.js 22.19+ | HyperFrames | `winget install -e --id OpenJS.NodeJS.LTS` | `brew install node` | instalador de nodejs.org |
| FFmpeg | Corte, som e montagem | `winget install -e --id Gyan.FFmpeg` | `brew install ffmpeg` | `sudo apt install ffmpeg` |

Depois de instalar esses três no Windows, pode ser preciso abrir um terminal novo.

**Pacotes do Python** (no macOS e no Linux, dentro de `python3 -m venv ~/fluxo-python`):

`pip install faster-whisper numpy pillow opencv-python scenedetect requests yt-dlp playwright`

**Navegador para prints:** `python -m playwright install chromium`

**HyperFrames (animações, com GSAP):**
`npx --yes hyperframes browser ensure`, depois `npx --yes hyperframes skills update` e, para conferir, `npx --yes hyperframes doctor`.

## Depois
- Anote em `Trabalho/estado.md` que as dependências estão ok e a versão do HyperFrames. Use a mesma versão no vídeo inteiro.
- Se a pessoa não quiser instalar algo, diga qual etapa fica sem funcionar e combine uma alternativa.
- O yt-dlp serve só para estudar o vídeo de referência. Não coloque trechos dele no vídeo sem permissão.
- Se faltar outra ferramenta no meio do caminho, explique o que é e peça o "sim".

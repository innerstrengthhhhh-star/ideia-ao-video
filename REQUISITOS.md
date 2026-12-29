# O que instalar, passo a passo

Guia completo para deixar o computador pronto. Feito por **shiinyy** (Discord). Comandos conferidos em dezembro de 2026.

[← Voltar à página principal](README.md)

## Jeito mais fácil: a sua IA instala tudo

Depois de instalar o programa de IA (passo 1), copie e mande:

```text
Leia o arquivo REQUISITOS.md de
https://github.com/innerstrengthhhhh-star/ideia-ao-video
Veja o que já está instalado no meu computador,
me mostre o que falta, instale TUDO da lista
depois que eu autorizar e confira cada item.
```

<p><img src="imagens/ferramentas.png" alt="Ferramentas: Node.js, Python, FFmpeg, HyperFrames, GSAP, Chrome sem janela, faster-whisper, PySceneDetect, OpenCV, yt-dlp, Playwright, Pillow e NumPy" width="100%"></p>

## Lista completa

| Ferramenta | Para que serve | Etapas |
|---|---|:-:|
| Um programa de IA | Conduz o fluxo | todas |
| [Node.js](https://nodejs.org) 22.19 ou mais novo | Roda o HyperFrames | 8 |
| Python 3.11 ou mais novo | Roda os scripts | várias |
| [FFmpeg](https://ffmpeg.org) | Corte, som e montagem | várias |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Transforma cenas em HTML em vídeo | 8 |
| [GSAP](https://gsap.com) | Movimento dentro das cenas | 8 |
| Chrome sem janela | Desenha cada quadro das animações | 8 |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Transcreve a narração | 4 e 5 |
| [PySceneDetect](https://www.scenedetect.com) e OpenCV | Medem os cortes e analisam quadros | 1 e 11 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Baixa o vídeo de referência para estudo | 1 |
| [Playwright](https://playwright.dev/python/) | Print de páginas públicas | 7 |
| Pillow, NumPy e requests | Imagens, contas e downloads | várias |
| Placa de vídeo NVIDIA | Acelera a transcrição (opcional) | 4 |

Use o vídeo de referência só para estudar o estilo. Não copie trechos dele sem permissão.

## O computador

- **Sistema:** Windows 10 (versão 1809) ou mais novo, macOS 13 ou mais novo, ou Linux.
- **Memória:** o Claude Code pede no mínimo 4 GB. Para editar vídeo, o recomendado é 8 GB ou mais.
- **Espaço livre:** reserve uns 10 GB para as ferramentas e o modelo de transcrição, mais o espaço dos seus vídeos.
- **Internet:** para instalar, usar a IA e buscar imagens.

## 1. O programa de IA (escolha um)

| Programa | Conta necessária |
|---|---|
| [Claude Code](https://code.claude.com/docs/en/setup) | Plano pago do Claude (Pro ou superior) ou créditos de API |
| [Codex](https://github.com/openai/codex) | Conta do ChatGPT ou chave de API |
| [Antigravity](https://antigravity.google/download) | Conta Google, inclusive gratuita |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Só chave de API paga ou Google Cloud |
| [OpenCode](https://opencode.ai) | Conectado a um provedor de modelos |

Preços e limites mudam: confira no site de cada um. Escolha um modelo que **enxergue imagens**.

**Claude Code**, no Windows (PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

No macOS ou Linux:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Codex**, no Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

No macOS ou Linux:

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

**Antigravity:** baixe em [antigravity.google/download](https://antigravity.google/download).

**Gemini CLI** e **OpenCode** (precisam do [Node.js](https://nodejs.org) instalado):

```bash
npm install -g @google/gemini-cli
```

```bash
npm i -g @opencode/cli@latest
```

## 2. Base: Node.js, Python e FFmpeg

### Windows (PowerShell, um comando por vez)

```powershell
winget install -e --id OpenJS.NodeJS.LTS
```

```powershell
winget install -e --id Python.Python.3.12
```

```powershell
winget install -e --id Gyan.FFmpeg
```

**Feche e abra o PowerShell de novo.**

### macOS

Instale o [Homebrew](https://brew.sh) e depois:

```bash
brew install node python ffmpeg
```

### Linux (Ubuntu e Debian)

```bash
sudo apt update && sudo apt install -y ffmpeg python3 python3-venv python3-pip
```

Instale o Node.js pelo [site oficial](https://nodejs.org/en/download): o do `apt` costuma ser antigo.

## 3. Pacotes do Python

### Windows

```powershell
py -m pip install faster-whisper numpy pillow opencv-python scenedetect requests yt-dlp playwright
```

```powershell
py -m playwright install chromium
```

### macOS e Linux

```bash
python3 -m venv ~/fluxo-python
```

```bash
~/fluxo-python/bin/pip install faster-whisper numpy pillow opencv-python scenedetect requests yt-dlp playwright
```

```bash
~/fluxo-python/bin/python -m playwright install --with-deps chromium
```

Avise a IA: *"o Python do fluxo está em ~/fluxo-python"*.

## 4. HyperFrames (animações)

Baixar o navegador que desenha os quadros:

```bash
npx --yes hyperframes browser ensure
```

Ensinar a sua IA a usar o HyperFrames:

```bash
npx --yes hyperframes skills update
```

## 5. Conferir se deu certo

```bash
node --version
```

```bash
ffmpeg -version
```

```bash
npx --yes hyperframes doctor
```

No Windows:

```powershell
py -c "import faster_whisper, cv2, scenedetect, playwright, yt_dlp; print('pacotes ok')"
```

No macOS e no Linux:

```bash
~/fluxo-python/bin/python -c "import faster_whisper, cv2, scenedetect, playwright, yt_dlp; print('pacotes ok')"
```

## Sobre a transcrição

Na primeira vez que transcrever, o faster-whisper baixa um modelo. Os tamanhos são aproximados:

| Modelo | Download | Quando usar |
|---|---|---|
| `small` | 0,5 GB | Computador mais fraco |
| `medium` | 1,5 GB | Bom equilíbrio |
| `large-v3` | 3 GB | Melhor qualidade, mais lento sem placa de vídeo |

**Placa NVIDIA (opcional):** para usar a GPU são necessárias as bibliotecas cuBLAS e cuDNN 9 para CUDA 12. Veja o [passo a passo oficial](https://github.com/SYSTRAN/faster-whisper#gpu). Sem isso, a transcrição roda no processador.

## Problemas comuns

| Apareceu | O que fazer |
|---|---|
| `ffmpeg` não é reconhecido | Feche o terminal e abra outro. Se continuar, reinstale o FFmpeg |
| `py` não é reconhecido | Reinstale o Python e abra um terminal novo |
| `winget` não é reconhecido | Instale o "Instalador de Aplicativo" pela Microsoft Store |
| `externally-managed-environment` | Use os comandos com `venv` acima |
| A skill não aparece | Confira a pasta e abra uma conversa nova |

Durante a edição, a IA pode sugerir outra ferramenta. Ela deve explicar o que é e esperar o seu "sim".

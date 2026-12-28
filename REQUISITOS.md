# O que instalar, passo a passo

Guia completo para deixar o computador pronto. Feito por **shiinyy** (Discord). Comandos conferidos em dezembro de 2026.

[← Voltar à página principal](README.md)

## Resumo

| Item | Para que serve | Obrigatório? |
|---|---|:-:|
| Um programa de IA | Conduz o fluxo e executa o trabalho | Sim |
| FFmpeg | Corta, monta e trata o som | Sim |
| Python 3.9 ou mais novo | Roda os scripts que a IA escreve | Sim |
| faster-whisper | Transcreve a narração, com o tempo de cada palavra | Sim |
| Pillow e NumPy | Folhas de quadros e cenas em imagem | Recomendado |
| Placa de vídeo NVIDIA | Acelera a transcrição | Não |

Você **não** precisa de programa de edição: o fluxo monta o vídeo com FFmpeg. Se preferir editar à mão, use o [guia em PDF](Guia-de-Edicao.pdf).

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

## 2. FFmpeg, Python e transcrição

### Windows

Abra o **PowerShell** (menu Iniciar, digite "PowerShell") e rode um comando por vez:

```powershell
winget install -e --id Python.Python.3.12
```

```powershell
winget install -e --id Gyan.FFmpeg
```

**Feche e abra o PowerShell de novo** e instale os pacotes:

```powershell
py -m pip install faster-whisper pillow numpy
```

### macOS

Se não tiver o Homebrew, instale em [brew.sh](https://brew.sh). Depois:

```bash
brew install python ffmpeg
```

```bash
python3 -m venv ~/fluxo-python
```

```bash
~/fluxo-python/bin/pip install faster-whisper pillow numpy
```

### Linux (Ubuntu e Debian)

```bash
sudo apt update && sudo apt install -y ffmpeg python3 python3-venv python3-pip
```

```bash
python3 -m venv ~/fluxo-python
```

```bash
~/fluxo-python/bin/pip install faster-whisper pillow numpy
```

No macOS e no Linux, avise a IA: *"o Python do fluxo está em ~/fluxo-python"*.

## 3. Conferir se deu certo

```bash
ffmpeg -version
```

No Windows:

```powershell
py --version
```

```powershell
py -c "import faster_whisper; print('transcrição ok')"
```

No macOS e no Linux:

```bash
~/fluxo-python/bin/python -c "import faster_whisper; print('transcrição ok')"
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

## Se preferir, peça para a IA

Depois de instalar o programa de IA, mande:

```text
Leia o arquivo REQUISITOS.md de
https://github.com/innerstrengthhhhh-star/iniciarfluxo
Veja o que já está instalado, me diga o que falta
e instale só depois que eu autorizar.
```

Durante a edição, a IA pode sugerir outra ferramenta, por exemplo para animações. Ela deve explicar o que é e esperar o seu "sim".

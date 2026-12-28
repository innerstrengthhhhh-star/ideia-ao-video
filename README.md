<p align="center">
  <img src="imagens/capa2.png" alt="Edição de Vídeo com IA, por shiinyy" width="100%">
</p>

<p align="center">
  <a href="https://github.com/innerstrengthhhhh-star/iniciarfluxo/releases/latest/download/iniciarfluxo.zip"><img src="imagens/baixar.png" alt="Baixar o fluxo" width="260"></a>
</p>

<p align="center">
  Claude Code · Codex · Gemini CLI · Antigravity · OpenCode · Muse
</p>

Criado por **shiinyy** (Discord).

O **Edição de Vídeo com IA** é uma skill (comando `/iniciarfluxo`) que dirige a edição do seu vídeo narrado, do tema ao arquivo final. A IA estuda os vídeos que você admira, transforma o estilo deles em regras e segue essas regras em cada corte, cena e som.

Você decide, ela executa. Nenhuma etapa avança sem a sua aprovação.

## Como funciona

| | Etapa | O que você recebe |
|:-:|---|---|
| **1** | Ideia e referência de estilo | Briefing e ficha do estilo que o vídeo vai seguir |
| **2** | Roteiro | Texto feito para ser falado, com as fontes anotadas |
| **3** | Narração | Voz limpa, do começo ao fim |
| **4** | Preparar o material | Cada frase com o segundo em que é dita |
| **5** | Cortes | Voz com ritmo, sem erros nem pausas mortas |
| **6** | Plano visual | O que aparece em cada segundo |
| **7** | Buscar imagens e vídeos | Material separado, com licença e crédito |
| **8** | Animações | Cenas animadas, presas à palavra certa |
| **9** | Câmera e movimento | Fotos, vídeos e documentos com movimento |
| **10** | Som | Música e efeitos equilibrados com a voz |
| **11** | Montagem e conferência | O vídeo final, revisado |

O vídeo fica no seu computador. O fluxo não publica nada.

## Instalar

### Deixe a IA instalar

Copie o texto abaixo e mande para a sua IA (Claude Code, Codex, Gemini, OpenCode...):

```text
Instale a skill "iniciarfluxo" deste repositório: https://github.com/innerstrengthhhhh-star/iniciarfluxo
Copie a pasta iniciarfluxo para a sua pasta de skills. Se já existir uma com esse nome, me avise antes de substituir.
```

Ela baixa e coloca na pasta certa. Se pedir autorização, é só aprovar. Depois, abra uma conversa nova e chame a skill.

### Ou instale você mesmo

1. [Baixe o zip](https://github.com/innerstrengthhhhh-star/iniciarfluxo/releases/latest/download/iniciarfluxo.zip) e extraia.
2. Copie a pasta `skill/iniciarfluxo` para a pasta de skills do seu programa. Se ela não existir, crie.
3. Abra o programa na pasta do seu vídeo e chame a skill.

| Programa | Pasta de skills | Como chamar |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `/iniciarfluxo` |
| Codex | `~/.agents/skills/` | `$iniciarfluxo` |
| Gemini CLI | `~/.agents/skills/` | `use a skill iniciarfluxo` |
| Antigravity | `~/.gemini/config/skills/` | `use a skill iniciarfluxo` |
| OpenCode | `~/.agents/skills/` | `use a skill iniciarfluxo` |

No Windows, `~` é a sua pasta de usuário: `C:\Users\SEU-USUARIO`.

No Muse ou em outro programa que leia `SKILL.md`, use a pasta de skills dele. Escolha um modelo que enxergue imagens: é assim que a IA analisa a referência e confere as cenas.

> [!TIP]
> Separe de 1 a 3 vídeos com o estilo de edição que você quer. É uma das primeiras perguntas.

<details>
<summary><b>O que precisa estar instalado</b></summary>
<br>

FFmpeg e Python, para corte, som e montagem, e uma ferramenta de transcrição, como o faster-whisper. Na primeira vez, a IA confere o que já existe e pede autorização antes de instalar o resto.

</details>

## Prefere editar sem IA?

O guia em PDF ensina as mesmas 11 etapas para qualquer programa de edição. As [fichas em branco](modelos) acompanham cada fase do trabalho.

<p align="center">
  <a href="Guia-de-Edicao.pdf"><img src="imagens/guia.png" alt="Três páginas do guia de edição em PDF" width="100%"></a>
</p>

<p align="center"><a href="Guia-de-Edicao.pdf"><b>Abrir o guia em PDF</b></a></p>

## Licença

Use, compartilhe e adapte, dando o crédito. **Não é permitido vender**, nem sozinho nem dentro de curso, pacote ou produto pago. Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br), resumida no arquivo [LICENSE](LICENSE).

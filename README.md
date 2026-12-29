<p align="center">
  <img src="imagens/capa2.png" alt="Edição de Vídeo com IA, por shiinyy" width="100%">
</p>

<p align="center">
  <a href="https://github.com/innerstrengthhhhh-star/ideia-ao-video/releases/latest/download/iniciarfluxo.zip"><img src="imagens/baixar.png" alt="Baixar o fluxo" width="260"></a>
</p>

<p align="center">
  <a href="#como-funciona"><b>Como funciona</b></a> &nbsp;•&nbsp;
  <a href="#instalar"><b>Instalar</b></a> &nbsp;•&nbsp;
  <a href="CHANGELOG.md"><b>Novidades</b></a> &nbsp;•&nbsp;
  <a href="#licenca"><b>Licença</b></a>
</p>

<p align="center">
  <code>Claude Code</code> <code>Codex</code> <code>Gemini CLI</code> <code>Antigravity</code> <code>OpenCode</code> <code>Muse</code>
</p>

<br>

<p align="center"><img src="imagens/destaques.png" alt="Segue o seu estilo de referência. Você aprova cada etapa. O vídeo fica no seu computador e nada é publicado." width="100%"></p>

<p align="center">Criado por <b>shiinyy</b> (Discord). Uma skill (<code>/iniciarfluxo</code>) que dirige a edição do seu vídeo, para <b>canal dark</b> ou para <b>quem aparece na tela</b>.<br><b>Você decide, a IA executa.</b></p>

<br>

<p><img src="imagens/canais.png" alt="Serve para canal dark, em que você não aparece, e para canal em que você aparece na tela falando" width="100%"></p>

<a name="como-funciona"></a>
<p><img src="imagens/t-etapas.png" alt="Como funciona" width="100%"></p>

<p><img src="imagens/etapas5.png" alt="11 etapas. Preparar: ideia e referência, roteiro, narração, preparo. Montar o visual: cortes, plano visual, imagens e vídeos, animações. Finalizar: câmera, som, montagem." width="100%"></p>

<p align="center"><img src="imagens/conversa2.png" alt="Exemplo: a IA pergunta o tema e o vídeo de referência, depois mede os cortes e mostra o resumo do estilo." width="85%"></p>

<br>

### Narração do seu jeito

| Jeito | Como funciona |
|---|---|
| Sua voz | Você grava e a IA confere o áudio |
| Voz de IA, manual | Você gera no site que já usa, com o roteiro que a IA entrega pronto |
| Voz de IA, por API | ElevenLabs, OpenAI ou outro serviço: a IA gera depois de mostrar o custo |
| Áudio pronto | Você só entrega o arquivo |

A chave da API fica no seu computador e nunca é colada no chat.

<br>

<a name="instalar"></a>
<p><img src="imagens/t-instalar.png" alt="Instalar" width="100%"></p>

### Deixe a IA instalar

Copie o texto abaixo e mande para a sua IA (Claude Code, Codex, Gemini, OpenCode...):

```text
Instale a versão mais recente da skill "iniciarfluxo":
https://github.com/innerstrengthhhhh-star/ideia-ao-video
Siga o arquivo INSTALAR.md desse repositório.
```

Não precisa baixar o zip: a IA pega a versão mais nova direto do repositório. Depois, abra uma conversa nova e chame a skill.

**Atualização automática:** sempre que você iniciar o fluxo, a skill consulta este repositório sozinha; se houver uma versão nova, ela atualiza automaticamente e avisa você o que mudou. Você também pode mandar o texto acima quando quiser atualizar manualmente ou acompanhar tudo no **[histórico de atualizações (CHANGELOG.md)](CHANGELOG.md)**.

### Ou instale você mesmo

1. [Baixe o zip](https://github.com/innerstrengthhhhh-star/ideia-ao-video/releases/latest/download/iniciarfluxo.zip) e extraia.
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
> Separe de 1 a 3 vídeos com o estilo de edição que você quer. Não tem referência ainda? A skill traz um catálogo com **56 referências de motion graphics** (em `referencias/motion-graphics.md`) para você escolher e combinar logo no começo.

### O que a IA instala

<p><img src="imagens/ferramentas.png" alt="Node.js, Python, FFmpeg, HyperFrames, GSAP, Chrome sem janela, faster-whisper, PySceneDetect, OpenCV, yt-dlp, Playwright, Pillow e NumPy" width="100%"></p>

Na primeira vez, a IA confere o que já existe, mostra o que falta e instala tudo depois do seu "sim".

**[Ver o guia completo de instalação, comando por comando →](REQUISITOS.md)**

<br>

<a name="licenca"></a>
<p><img src="imagens/t-licenca.png" alt="Licença" width="100%"></p>

Use, compartilhe e adapte, dando o crédito. **Não é permitido vender**, nem sozinho nem dentro de curso, pacote ou produto pago. Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br), resumida no arquivo [LICENSE](LICENSE).

<br>

<p align="center">Feito por <b>shiinyy</b> · <a href="#top">Voltar ao topo ↑</a></p>

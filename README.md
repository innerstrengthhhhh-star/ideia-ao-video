# iniciarfluxo

Um fluxo de edição de vídeo narrado para o Claude Code, em 11 etapas: da ideia ao arquivo final.

O Claude faz as perguntas, analisa os vídeos que você escolher como referência de estilo e conduz uma etapa por vez, sempre esperando a sua aprovação.

## Etapas

1. Ideia e referência de estilo
2. Roteiro
3. Narração
4. Preparar o material
5. Cortes
6. Plano visual
7. Buscar imagens e vídeos
8. Animações
9. Câmera e movimento
10. Som
11. Montagem e conferência

O fluxo termina com o vídeo pronto no seu computador. Ele não publica nada.

## Instalar

1. Baixe este repositório em **Code > Download ZIP** e extraia.
2. Copie a pasta `iniciarfluxo` que está dentro dele (a que tem o arquivo `SKILL.md`) para a pasta de skills do Claude:
   - Windows: `C:\Users\SEU-USUARIO\.claude\skills\`
   - Mac e Linux: `~/.claude/skills/`

   Se a pasta `skills` não existir, crie.
3. Abra o Claude Code na pasta do seu vídeo e digite:

   ```
   /iniciarfluxo
   ```

Separe de 1 a 3 vídeos com o estilo de edição que você gosta. É uma das primeiras coisas que ele pergunta.

## O que ele usa

FFmpeg e Python para corte, som e montagem, e uma ferramenta de transcrição, como o faster-whisper. Na primeira vez, o Claude confere o que já está instalado e pede autorização antes de instalar o resto.

## Sem o Claude

O [Guia de edição em PDF](Guia-de-Edicao.pdf) explica as mesmas etapas para usar com qualquer programa. A pasta [`modelos`](modelos) tem as fichas em branco: briefing, referência de estilo, fontes, plano visual, créditos, revisão e conferência final.

## Licença

Você pode ver, baixar, usar, compartilhar e adaptar este material, dando o crédito. **Não é permitido vender**, nem sozinho nem dentro de curso, pacote ou produto pago.

Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br). Veja o arquivo [LICENSE](LICENSE).

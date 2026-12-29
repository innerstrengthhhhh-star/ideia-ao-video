---
name: iniciarfluxo
description: "Conduz a edição de um vídeo narrado do começo ao fim, uma etapa por vez: ideia e referência de estilo, roteiro, narração, preparo, cortes, plano visual, material, animações, câmera, som e montagem final. Use em /iniciarfluxo, $iniciarfluxo ou quando a pessoa pedir para editar, planejar ou continuar um vídeo."
---

# Fluxo de edição de vídeo

Guia a pessoa por 11 etapas. Serve para canal dark (sem aparecer) e para quem aparece na tela. Termina com o vídeo pronto no computador dela; não publica.

| Nº | Etapa | Instruções |
|---|---|---|
| 1 | Ideia e referência de estilo | `etapas/01-ideia-e-referencia.md` |
| 2 | Roteiro | `etapas/02-roteiro.md` |
| 3 | Narração | `etapas/03-narracao.md` |
| 4 | Preparar o material | `etapas/04-preparar.md` |
| 5 | Cortes | `etapas/05-cortes.md` |
| 6 | Plano visual | `etapas/06-plano-visual.md` |
| 7 | Buscar imagens e vídeos | `etapas/07-material.md` |
| 8 | Animações | `etapas/08-animacoes.md` |
| 9 | Câmera e movimento | `etapas/09-camera.md` |
| 10 | Som | `etapas/10-som.md` |
| 11 | Montagem e conferência | `etapas/11-montagem.md` |

Os caminhos `etapas/`, `modelos/` e `referencias/` ficam dentro da pasta desta skill, não na pasta do vídeo.

## Versão e atualização automática
A versão instalada está no arquivo `VERSAO` desta pasta. **Sempre que alguém iniciar o fluxo** (vídeo novo ou continuação), antes de qualquer pergunta ou etapa:
1. Leia a versão local em `VERSAO` e consulte `https://raw.githubusercontent.com/innerstrengthhhhh-star/ideia-ao-video/main/iniciarfluxo/VERSAO`.
2. **Se o número do repositório for maior** (ou se não existir `VERSAO` local), **atualize automaticamente**:
   - Baixe a versão mais recente da branch `main` de `https://github.com/innerstrengthhhhh-star/ideia-ao-video` em uma pasta temporária nova (seguindo `https://raw.githubusercontent.com/innerstrengthhhhh-star/ideia-ao-video/main/INSTALAR.md`).
   - Guarde uma cópia de backup da pasta antiga fora da pasta de skills (para não duplicar a skill) e substitua a pasta `iniciarfluxo/` pela versão nova.
   - **Nunca** altere, mova nem apague os arquivos do vídeo da pessoa nem `Trabalho/estado.md`.
   - Releia `SKILL.md` (e o arquivo da etapa atual, se estiver retomando) já na versão nova antes de continuar.
   - **Informe a pessoa** imediatamente no chat que a skill foi atualizada automaticamente, mostrando a versão anterior e a nova (ex.: `1.5 → 1.6`) e um resumo curto do que mudou (lendo `https://raw.githubusercontent.com/innerstrengthhhhh-star/ideia-ao-video/main/CHANGELOG.md`).
3. Se já estiver na versão mais recente, ou se estiver sem internet / ocorrer erro na consulta, siga o fluxo normalmente sem travar.

## Ao começar
**Passo 0 — Atualização automática:** execute a verificação da seção **Versão e atualização automática** acima. Se atualizar, avise a pessoa e continue já com os arquivos novos.

**Passo 1 — Dependências:** antes de qualquer pergunta sobre o vídeo, siga `etapas/00-dependencias.md`. Não comece a etapa 1 sem essa conferência.

**Passo 2 — Projeto:**
1. Procure `Trabalho/estado.md` na pasta aberta. Se existir, diga em poucas linhas onde o vídeo parou e ofereça continuar.
2. Se não existir, confirme com a pessoa a pasta do projeto e crie `Brutos`, `Assets`, `Docs`, `Trabalho` e `Renders`.
3. Crie `Trabalho/estado.md` com a lista das etapas, todas como pendente.
4. Abra só o arquivo da etapa atual e siga as instruções dele.

## Em toda etapa
- **Referência primeiro:** a etapa 1 define os vídeos de referência e grava `Docs/referencia-de-estilo.md`. Da etapa 5 em diante, leia esse arquivo antes de decidir ritmo, imagem, câmera ou som. Se ele não existir, volte à pergunta da referência.
- **Pergunte com opções:** use as perguntas do arquivo da etapa, uma por vez, em caixa de opções. Se o programa não tiver essa caixa, escreva as opções numeradas na mensagem, pare e espere a resposta. Coloque a recomendada em primeiro. A pessoa sempre pode responder outra coisa. Pule o que ela já respondeu.
- **Decida o resto:** escolha cena, corte e som como um diretor faria e explique em uma linha.
- **Uma etapa por vez:** mostre o resultado, espere a aprovação, marque como concluída em `Trabalho/estado.md` e só então ofereça a próxima.
- **Já existe?** Se a pessoa trouxer roteiro, voz ou corte pronto, confira e pule a etapa.
- **Gancho primeiro:** nas etapas 6 a 10, faça e aprove os primeiros 30 segundos antes do resto.
- **Nunca salve por cima** de um arquivo entregue: v01, v02, v03. Nunca mova nem apague os arquivos da pessoa.
- **Peça o "sim"** antes de instalar programas, baixar arquivos ou gastar dinheiro (única exceção: a atualização automática da própria skill no Passo 0 ao iniciar o fluxo).
- **Aprovou e mudou depois?** Avise quais etapas seguintes precisam ser refeitas.
- **Olhe antes de mostrar:** abra quadros do resultado e corrija defeitos visíveis. Se você não consegue ver imagens, diga isso, meça o que der com o FFmpeg e peça para a pessoa conferir os quadros.
- **Aprendizados:** anote em `Trabalho/aprendizados.md` toda correção que vale para outros vídeos e leia esse arquivo antes de cada etapa.

## Onde ficam os arquivos
- `Docs`: briefing, referência de estilo, roteiro, fontes e créditos.
- `Trabalho`: transcrição, cortes, plano visual, cenas, som e rascunhos.
- `Renders`: só as versões finais.
- Modelos em branco para copiar: pasta `modelos` desta skill.
- Catálogo com 56 referências de motion graphics: `referencias/motion-graphics.md` desta skill.

## Ferramentas
A lista completa e a instalação estão em `etapas/00-dependencias.md`. Os scripts são escritos conforme a necessidade; teste cada um em um trecho curto e guarde em `Trabalho/scripts`.

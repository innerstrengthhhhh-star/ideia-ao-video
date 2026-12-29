# Instalar ou atualizar a skill iniciarfluxo

**Este arquivo é para a IA que está instalando.** Siga na ordem.

## 1. Pegue a versão mais recente
Use sempre a branch `main` deste repositório, nunca uma cópia antiga que já esteja no computador nem a memória de uma leitura anterior.

```bash
git clone --depth 1 https://github.com/innerstrengthhhhh-star/ideia-ao-video.git
```

Sem `git`, baixe e extraia: https://github.com/innerstrengthhhhh-star/ideia-ao-video/archive/refs/heads/main.zip

Faça isso numa pasta temporária nova.

## 2. Veja se já existe uma instalada
Pasta de skills do programa em que você está rodando:

| Programa | Pasta |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, OpenCode | `~/.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` |
| Outro que leia `SKILL.md` | a pasta de skills dele |

Se já houver `iniciarfluxo`, compare o número em `iniciarfluxo/VERSAO` (sem esse arquivo, ela é antiga). Guarde a antiga como cópia de backup **fora** da pasta de skills (para não duplicar a skill):
- **Se a atualização foi disparada automaticamente ao iniciar o fluxo (Passo 0 de `SKILL.md`):** substitua diretamente pela versão nova, sem travar pedindo permissão, e **informe a pessoa** qual versão foi atualizada (`antiga → nova`) e o que mudou.
- **Se a pessoa pediu uma instalação manual:** avise qual versão está instalada e peça o "sim" antes de substituir.

## 3. Copie
Copie a pasta `iniciarfluxo` inteira (com `etapas/`, `modelos/`, `referencias/`, `scripts/` e `VERSAO`) para a pasta de skills.

## 4. Confira
- Existem `SKILL.md`, `VERSAO`, `etapas/00-dependencias.md`, `referencias/motion-graphics.md` e `scripts/verificar.py`.
- Diga à pessoa qual versão foi instalada (ou de qual para qual foi atualizada).
- Na primeira instalação, peça para ela abrir uma conversa nova e chamar a skill. Na primeira vez, a skill confere as dependências e instala o que faltar depois do "sim". Em atualização automática durante o início do fluxo, releia `SKILL.md` atualizado e continue normalmente.

# Instalar ou atualizar a skill iniciarfluxo

**Este arquivo é para a IA que está instalando.** Siga na ordem.

## 1. Pegue a versão mais recente
Use sempre a branch `main` deste repositório, nunca uma cópia antiga que já esteja no computador nem a memória de uma leitura anterior.

```bash
git clone --depth 1 https://github.com/innerstrengthhhhh-star/iniciarfluxo.git
```

Sem `git`, baixe e extraia: https://github.com/innerstrengthhhhh-star/iniciarfluxo/archive/refs/heads/main.zip

Faça isso numa pasta temporária nova.

## 2. Veja se já existe uma instalada
Pasta de skills do programa em que você está rodando:

| Programa | Pasta |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex, Gemini CLI, OpenCode | `~/.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` |
| Outro que leia `SKILL.md` | a pasta de skills dele |

Se já houver `iniciarfluxo`, compare o número em `iniciarfluxo/VERSAO` (sem esse arquivo, ela é antiga). Avise a pessoa e peça o "sim" antes de substituir. Guarde a antiga como cópia fora da pasta de skills.

## 3. Copie
Copie a pasta `iniciarfluxo` inteira (com `etapas/`, `modelos/`, `scripts/` e `VERSAO`) para a pasta de skills.

## 4. Confira
- Existem `SKILL.md`, `VERSAO`, `etapas/00-dependencias.md` e `scripts/verificar.py`.
- Diga à pessoa qual versão foi instalada.
- Peça para ela abrir uma conversa nova e chamar a skill. Na primeira vez, a skill confere as dependências e instala o que faltar depois do "sim".

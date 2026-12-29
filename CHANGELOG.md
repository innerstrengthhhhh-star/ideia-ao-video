# Histórico de atualizações (Changelog)

Todas as novidades da skill **`iniciarfluxo`** (**Edição de Vídeo com IA**, criada por **shiinyy**).

[← Voltar à página principal](README.md)

---

## v1.6 — 2026-12-29
- **Atualização automática ao iniciar o fluxo:** toda vez que alguém inicia a skill (vídeo novo ou continuação), ela consulta automaticamente o arquivo `VERSAO` neste repositório; se houver versão mais nova, atualiza a pasta `iniciarfluxo/` com backup da versão antiga fora da pasta de skills, relê os arquivos novos e informa a pessoa no chat o que mudou (sem mexer nos arquivos do vídeo nem em `Trabalho/estado.md`).
- **Catálogo com 56 referências de motion graphics (`iniciarfluxo/referencias/motion-graphics.md`):** 8 categorias numeradas (`#01` a `#56`) cobrindo documentário editorial, colagem halftone, tipografia cinética, gráficos e mapas, UI/SaaS, 3D/paralaxe 2.5D, estéticas retrô/analógicas, transições e vinhetas — mais combos prontos por tipo de canal.
- **Integração nas etapas:** o catálogo agora aparece diretamente na Etapa 1 (`01-ideia-e-referencia.md`), na Etapa 6 (`06-plano-visual.md`), na Etapa 8 (`08-animacoes.md`) e na ficha de referência (`modelos/ficha-de-referencia.md`).
- **Links corrigidos:** todas as URLs de instalação, verificação e download atualizadas para `innerstrengthhhhh-star/ideia-ao-video`.
- **Histórico centralizado:** criação deste `CHANGELOG.md` para consulta humana e pela própria skill ao avisar atualizações.

## v1.5 — 2026-12-28
- **Narração com sub-etapas (`03-narracao.md`):** suporte estruturado para sua voz, voz de IA manual, voz de IA por API (mostrando custo antes, sem colar chave no chat) ou áudio pronto.

## v1.4 — 2026-12-28
- **Instalação e atualização pela IA sempre na versão mais recente:** criação do `INSTALAR.md` e do arquivo `iniciarfluxo/VERSAO` para controle de versão pela IA.

## v1.3 — 2026-12-28
- **Canal dark e canal com pessoa na tela:** adaptação do fluxo e dos materiais para ambos os formatos, remoção do guia em PDF e inclusão do `LEIA-PRIMEIRO.txt`.

## v1.2 — 2026-12-28
- **Conferência automática de dependências:** adição de `etapas/00-dependencias.md` e `scripts/verificar.py` para checar e instalar ferramentas antes de começar a Etapa 1.
- **Guia completo de requisitos (`REQUISITOS.md`)** e atualização visual dos painéis do `README.md`.

## v1.1 — 2026-12-28
- **Identidade e suporte multi-IA:** título *Edição de Vídeo com IA* por **shiinyy**, instruções para Claude Code, Codex, Gemini CLI, Antigravity, OpenCode e Muse, e opção de instalação direto pela IA.

## v1.0 — 2026-12-28
- **Primeira versão pública da skill `iniciarfluxo`:** fluxo completo em 11 etapas da ideia à montagem final, modelos em branco e pacote `iniciarfluxo.zip`.

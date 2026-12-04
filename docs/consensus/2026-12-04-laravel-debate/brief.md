# Estudo: Laravel Rust, Laravel Go e o ai-project-structure

Voce participa de um debate entre 4 modelos (Claude, GPT, Gemini Neon e Antigravity). Esta e a rodada 1, cega: de seu parecer independente. Nao leia nada em /tmp nem em docs/consensus/, e nao escreva arquivos. Responda so no chat, em portugues, sem usar o caractere travessao (em dash). Pode pesquisar na web e ler o projeto.

## Fatos (fontes primarias, conferidas em 2026-12-04)

- 2026-12-01: Laravel lancou o Laravel Rust (beta, open source, Axum + Tokio, binario unico). Benchmark da propria Laravel: 18x o pico de req/s do Laravel PHP no mesmo app. Estavel previsto apos 6 a 8 semanas de feedback. https://siliconangle.com/2026/12/01/laravel-launches-rust-framework-in-beta-and-opens-laravel-cloud-to-rails-django-and-go/
- 2026-12-02: Laravel Go (beta, Go idiomatico sobre net/http, cerca de 10x o Laravel PHP segundo a Laravel). "Every new application also ships with built-in agent skills that guide coding agents on how to write and test idiomatic Laravel Go code." https://laravel.com/blog/introducing-laravel-for-go
- Carta do Taylor Otwell (2026-12-01): a tese e que humanos vao cada vez menos ler e escrever codigo, e nesse mundo "strong guardrails, clear structure, and batteries-included conventions matter more than ever". "Programming languages are an implementation detail of that philosophy." Laravel PHP continua, com Agent Kit novo. https://laravel.com/blog/a-letter-to-the-laravel-community
- Laravel Cloud passou a hospedar Rails, Django, Node, Rust e Go; ha um MCP server para agentes gerenciarem apps e deploys.
- Versoes antes da 1.0 podem ter breaking changes.

## O projeto em debate

`ai-project-structure` (pasta atual) e uma skill que cria uma estrutura Markdown multiagente em qualquer projeto: AGENTS.md central, pontes CLAUDE.md/GEMINI.md, memoria em docs/ (SESSION, MEMORY, TASKS, DECISIONS, CONSENSUS, STACK, QUALITY...), modulos opcionais (specs, loop, github). Leia AGENTS.md, docs/PROJECT_CONTEXT.md, docs/STACK.md e docs/skills/ai-project-structure/SKILL.md para entender escopo e restricoes.

## A tese do usuario

"O uso do Laravel faz com que projetos desenvolvidos com IA sejam mais profissionais e mais seguros." Ele quer saber se isso e uma vantagem real e se devemos inserir documentacao do Laravel e torna-lo um padrao do ai-project-structure.

## Perguntas

1. A tese procede? Separe o que e evidencia do que e marketing. Compare com alternativas (Rails, Django, Next.js, Phoenix, frameworks Go/Rust sem convencao forte).
2. Laravel Rust e Go, hoje em beta, mudam a conta? Para que tipo de projeto voce recomendaria cada um (PHP, Go, Rust)?
3. O ai-project-structure deve: (a) tornar Laravel o padrao; (b) oferecer Laravel como modulo ou perfil de stack opcional; (c) so documentar como apontar a stack em STACK.md e AGENTS.md, sem nada especifico de Laravel; (d) outra coisa. Justifique.
4. Se a resposta envolver algo concreto na skill, descreva o minimo: que arquivos, que conteudo, como conviver com as agent skills que o proprio Laravel ja entrega.
5. Riscos e o que te faria mudar de ideia.

Formato: ate 600 palavras. Termine com "Voto: a|b|c|d" e uma nota de 1 a 10 de confianca.

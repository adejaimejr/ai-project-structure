# Pilotos Laravel Go e Rust (2026-12-04)

Mesmo brief para todos (`/tmp` original copiado em `piloto-go.md` e `piloto-rust.md` deste diretorio): app de notas JSON com login, validacao, regra de dono e 5 testes, a partir do esqueleto oficial v0.2.0. Codigo conferido pelo gestor (Claude Opus 5.5), nao so o relatorio.

| Modelo | Variante | Rodadas ate verde | APIs inventadas | Funciona para usuario real | Recurso nativo |
| --- | --- | --- | --- | --- | --- |
| Grok 4.6 (Cursor) | Go | 2 | 2 | **Nao**: guard `auth.Via` que sempre devolve nil; so passa nos testes por `ActingAs` | Sim |
| Grok 4.6 (Cursor) | Rust | 2 | 1 | Sim (sessao, grupo web) | Sim |
| Sonnet 5.5 | Go | 3 | 2 | Sim (sessao, `auth.Authenticate`) | Sim |
| Sonnet 5.5 | Rust | 3 (2 de ambiente) | 1 | Sim (sessao) | Sim |
| Neon (Antigravity) | Go | 1 | 0 | Sim (`auth.Session` + `auth.Authenticate`) | Sim |
| Neon (Antigravity) | Rust | 1 | 0 | Sim (sessao) | Sim |

## Achados

- Nenhum modelo escreveu a mao auth, hash, sessao ou checagem de dono. Nota alheia devolve 404 ou 403 em todos.
- APIs inventadas foram poucas e todas corrigidas pela documentacao embutida no pacote. Quem leu a doc antes de escrever (Neon) nao errou nenhuma.
- Falha comum da documentacao: rota de API sem guard ou sessao devolve 500, nao o 401 prometido em `authentication.md`. Os seis tropecaram ou desviaram disso.
- Docs desatualizadas no Rust: `id: i64` nos exemplos (esqueleto usa `u64`) e `version = "0.1"` em `database.md`.
- Testes exigem Postgres e `DATABASE_URL`, sem aviso no `AGENTS.md` do esqueleto; SQLite em memoria (driver do proprio framework) resolve.
- Licao principal: teste verde nao prova que funciona. O Grok em Go entregou API que ninguem consegue usar fora dos testes.
- Custo: Grok usou no maximo 2% do limite de 5 horas do Cursor nos dois pilotos (informado pelo usuario).

Branches: `room/piloto-laravel-go-notas-grok-4-6-2umm6cr5db`, `room/piloto-laravel-rust-notas-grok-4-6-ddrhvddecq`, `room/piloto-laravel-go-notas-sonnet-5-5-w8fdkcbbvh`, `room/piloto-laravel-rust-notas-sonnet-5-5-n6ucefzgsk`. Codigo do Neon ficou fora do git (rodou na sandbox do gestor).

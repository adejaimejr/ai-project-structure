# Piloto curto: Laravel Rust

Objetivo: medir se um agente de IA constroi algo pequeno e correto em Laravel Rust usando so a documentacao oficial da versao instalada. Economize tokens: nada alem do pedido, respostas curtas. Sem o caractere travessao (U+2014).

## Setup

1. Instale o toolchain que faltar (rust) na sandbox.
2. Na raiz do repositorio atual, crie `piloto/laravel-rust/` clonando o esqueleto oficial na tag v0.2.0: `git clone --depth 1 --branch v0.2.0 https://github.com/laravel/rust piloto/laravel-rust` e apague `piloto/laravel-rust/.git`. Se a tag nao existir, use a mais recente e diga qual.
3. Nao rode npm nem nada de frontend. Nao adicione dependencia nova.

## Regras

- Antes de escrever codigo, leia o `AGENTS.md` e as skills em `.agents/skills/` do esqueleto, e a documentacao da versao instalada (pasta docs/ do framework na tag, ou laravel.com/rust/docs). Nunca use API de memoria: confira.
- Use os recursos nativos do framework (autenticacao, modelo, migration, validacao, autorizacao). Nao escreva auth, hash, sessao ou checagem de dono a mao se o framework oferece.

## Feature (so isto)

Notas pessoais, via JSON:
- Usuario autenticado cria nota (`title` obrigatorio, max 100) e lista as suas.
- Usuario ve uma nota por id so se for dono; de outro usuario recebe 403 ou 404.

## Testes (obrigatorios, nos helpers de teste do framework)

1. cria nota valida;
2. titulo vazio falha na validacao;
3. lista so as notas do proprio usuario;
4. usuario B nao acessa nota do usuario A;
5. sem login, nao acessa.

Rode `cargo test` dentro de `piloto/laravel-rust` ate ficar verde. Se o mesmo erro persistir em 3 tentativas, pare e reporte.

## Entrega

Commit so de `piloto/laravel-rust/` (sem binarios, sem target/ nem vendor/) e push do seu branch. Responda com:
- hash do commit e saida final de `cargo test`;
- numero de rodadas de compilacao/teste ate verde;
- cada API que voce tentou e nao existia (o que tentou, o que era o certo, onde achou);
- o que leu (skills, docs) e se algo da documentacao estava errado ou faltando;
- se escreveu a mao algo que o framework ja oferecia, e por que;
- tempo aproximado de build.

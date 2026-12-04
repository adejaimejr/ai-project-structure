# Laravel

Referencia para quando o usuario escolhe Laravel na analise de stack (`../stack.md`). Formato em `README.md` desta pasta. So links oficiais e instrucoes: o conteudo vive nos links, e o agente le la, nao aqui.

## Quando Serve

- Candidato principal para app web e para API. Projeto que nao e app web (CLI, biblioteca, site de documentacao, script) recebe "nao se aplica".
- Tres variantes, todas Laravel: PHP, Go e Rust. Veja "Escolha Entre Variantes".
- Projeto existente em outra stack: padrao e nao migrar; adicionar testes e regras. Migrar so se o usuario pedir e a analise mostrar ganho que paga o custo.

## Links Oficiais

Antes de usar qualquer link, abra-o: paginas mudam de lugar. Se um link falhar, procure a pagina equivalente no site oficial e diga ao usuario que o link envelheceu; nao invente URL.

### Laravel PHP

- Documentacao: https://laravel.com/php/docs
- Notas de versao e politica de suporte (versoes de PHP suportadas, ate quando cada versao recebe correcao e seguranca): https://laravel.com/php/docs/releases
- Guia de atualizacao: https://laravel.com/php/docs/upgrade
- Releases do framework: https://github.com/laravel/framework/releases
- Pacote no Packagist (versao mais recente publicada): https://packagist.org/packages/laravel/framework
- Politica de seguranca: https://github.com/laravel/framework/security/policy
- Avisos de seguranca: https://github.com/laravel/framework/security/advisories
- Como relatar vulnerabilidade: https://laravel.com/php/docs/contributions
- Repositorios: https://github.com/laravel/framework e https://github.com/laravel/laravel (esqueleto da aplicacao)
- Starter kits (login, cadastro, perfil prontos): https://laravel.com/php/docs/starter-kits
- Novidades e anuncios: https://laravel.com/blog

### Laravel Go

- Pagina do produto: https://laravel.com/go
- Documentacao: https://laravel.com/go/docs
- Instalacao: https://laravel.com/go/docs/installation
- Atualizacao: https://laravel.com/go/docs/upgrading
- Fluxo de desenvolvimento, agentes e comandos de verificacao: https://laravel.com/go/docs/development
- Deploy: https://laravel.com/go/docs/deployment
- Repositorio: https://github.com/laravel/go
- Releases e tags: https://github.com/laravel/go/releases e https://github.com/laravel/go/tags
- Politica e avisos de seguranca: https://github.com/laravel/go/security/policy e https://github.com/laravel/go/security/advisories
- Modulo Go publicado: https://pkg.go.dev/go.laravel.com
- Anuncio: https://laravel.com/blog/introducing-laravel-for-go

### Laravel Rust

- Pagina do produto: https://laravel.com/rust
- Documentacao: https://laravel.com/rust/docs
- Instalacao: https://laravel.com/rust/docs/installation
- Atualizacao: https://laravel.com/rust/docs/upgrading
- Fluxo de desenvolvimento, agentes e comandos de verificacao: https://laravel.com/rust/docs/development
- Deploy: https://laravel.com/rust/docs/deployment
- Repositorio: https://github.com/laravel/rust
- Releases e tags: https://github.com/laravel/rust/releases e https://github.com/laravel/rust/tags
- Politica e avisos de seguranca: https://github.com/laravel/rust/security/policy e https://github.com/laravel/rust/security/advisories
- Anuncio: https://laravel.com/blog/introducing-laravel-for-rust
- Medicao de desempenho publicada pela propria Laravel (leia como informacao do fabricante, nao como medicao independente): https://laravel.com/blog/laravel-rust-benchmark

### Comum

- Carta do criador sobre a direcao do Laravel e o papel de cada variante: https://laravel.com/blog/a-letter-to-the-laravel-community
- Central de confianca e seguranca da Laravel: https://trust.laravel.com

Nao ha, nos sites oficiais conferidos, pagina propria de notas de versao nem de politica de suporte para Go e Rust: para saber a versao atual e o que mudou, use as releases e tags do repositorio e a pagina de atualizacao de cada um.

## Regra De Versao

Antes de instalar, atualizar ou responder sobre API, o agente:

1. le a versao instalada no projeto: `composer.json` e `composer.lock` (PHP), `go.mod` (Go) ou `Cargo.toml` e `Cargo.lock` (Rust);
2. le a versao atual e o que mudou nos links de "Links Oficiais" (releases, politica de suporte, guia de atualizacao e avisos de seguranca);
3. responde sobre API pela documentacao da versao instalada, nao pela atual nem pela que lembra do treino. Go e Rust trazem a documentacao da versao instalada junto do pacote: use-a (veja "Guias E Skills Oficiais").

Nunca confie na versao que lembra do treino: o framework muda toda semana. Numero de versao, estado e prazo nao ficam registrados neste arquivo: o agente reconfere nos links toda vez que isso entrar na conversa, e diz a data da conferencia.

Instalador do site oficial (`curl ... | sh` ou equivalente) baixa e executa codigo: mostre o comando ao usuario e so rode com o sim dele.

## Recursos Nativos

Antes de criar qualquer um destes, abra a pagina oficial da versao instalada e use o recurso. Cada linha traz a pagina de cada variante; "so PHP" ou "so Go e Rust" quer dizer que a pagina oficial existe apenas la.

- Autenticacao: PHP https://laravel.com/php/docs/authentication (login pronto: https://laravel.com/php/docs/starter-kits); Go https://laravel.com/go/docs/authentication; Rust https://laravel.com/rust/docs/authentication
- Login social: PHP https://laravel.com/php/docs/socialite; Go https://laravel.com/go/docs/social-login; Rust https://laravel.com/rust/docs/social-login
- Autorizacao e policies: PHP https://laravel.com/php/docs/authorization; Go https://laravel.com/go/docs/authorization; Rust https://laravel.com/rust/docs/authorization
- Validacao: PHP https://laravel.com/php/docs/validation; Go https://laravel.com/go/docs/validation; Rust https://laravel.com/rust/docs/validation
- Modelos e acesso a dados (ORM): PHP https://laravel.com/php/docs/eloquent; Go https://laravel.com/go/docs/models; Rust https://laravel.com/rust/docs/models
- Migrations: PHP https://laravel.com/php/docs/migrations; Go https://laravel.com/go/docs/migrations; Rust https://laravel.com/rust/docs/migrations
- Cache: PHP https://laravel.com/php/docs/cache; Go https://laravel.com/go/docs/cache; Rust https://laravel.com/rust/docs/cache
- Armazenamento de arquivos (storage): PHP https://laravel.com/php/docs/filesystem; Go https://laravel.com/go/docs/filesystem; Rust https://laravel.com/rust/docs/filesystem
- Filas: PHP https://laravel.com/php/docs/queues; Go https://laravel.com/go/docs/queues; Rust https://laravel.com/rust/docs/queues
- Fluxos de trabalho duraveis (workflows), so Go e Rust: https://laravel.com/go/docs/workflows e https://laravel.com/rust/docs/workflows
- Notificacoes: PHP https://laravel.com/php/docs/notifications; Go https://laravel.com/go/docs/notifications; Rust https://laravel.com/rust/docs/notifications
- E-mail: PHP https://laravel.com/php/docs/mail; Go https://laravel.com/go/docs/mail; Rust https://laravel.com/rust/docs/mail
- Agendamento: PHP https://laravel.com/php/docs/scheduling; Go https://laravel.com/go/docs/scheduling; Rust https://laravel.com/rust/docs/scheduling
- Testes: PHP https://laravel.com/php/docs/testing; Go https://laravel.com/go/docs/testing; Rust https://laravel.com/rust/docs/testing
- Criptografia e hash de senha (nunca a mao): PHP https://laravel.com/php/docs/encryption e https://laravel.com/php/docs/hashing; Go https://laravel.com/go/docs/encryption e https://laravel.com/go/docs/hashing; Rust https://laravel.com/rust/docs/encryption e https://laravel.com/rust/docs/hashing
- Sessao: PHP https://laravel.com/php/docs/session; Go https://laravel.com/go/docs/session; Rust https://laravel.com/rust/docs/session
- Formatacao de codigo, so PHP: https://laravel.com/php/docs/pint

Lacuna que a pagina oficial nao cobre: explique a lacuna ao usuario, peca confirmacao e registre em `docs/DECISIONS.md`, como manda o `AGENTS.md`.

## Guias E Skills Oficiais

- Laravel PHP: o **Laravel Boost** entrega diretrizes e skills para agentes de codigo e uma API de documentacao; instala-se como dependencia de desenvolvimento. Pagina: https://laravel.com/php/docs/boost; guia de desenvolvimento assistido por IA: https://laravel.com/php/docs/ai; repositorio e releases: https://github.com/laravel/boost e https://github.com/laravel/boost/releases. Antes de instalar, confirme com o usuario: o Boost acrescenta arquivos de instrucao ao projeto.
- O **Agent Kit** anunciado em https://laravel.com/blog/introducing-laravel-converse-and-agent-kit e outra coisa: e um starter kit para quem quer **construir** agentes de IA (Slack, Telegram, GitHub, web) em Laravel PHP. Nao e guia de codigo para o seu agente. So entra no projeto se o produto for um agente.
- Laravel Go e Laravel Rust: toda aplicacao nova ja traz na raiz um `AGENTS.md`, um `CLAUDE.md` que importa o `AGENTS.md` e a pasta `.agents/skills/` com skills por area (estrutura, banco e modelos, validacao, autenticacao, filas, testes, frontend e atualizacao), mais a documentacao da versao instalada empacotada. Detalhes: https://laravel.com/go/docs/development e https://laravel.com/rust/docs/development (secao "Developing with AI agents").
- **Convivencia com esta estrutura**: as skills e guias oficiais mandam em **codigo e API** (onde cada coisa fica, como escrever, como testar). O `AGENTS.md` do projeto manda em **processo, memoria e verificacao** (ordem de leitura, `docs/`, tarefas com `(verifica: ...)`, decisoes). Nao duplique um no outro. Projeto Go ou Rust que ja nasce com `AGENTS.md`: nao sobrescreva; mescle com a estrutura desta skill pelo fluxo de conflitos do `SKILL.md`, com confirmacao do usuario, e preserve as instrucoes oficiais fora dos blocos gerenciados.

## Linhas Para STACK.md E QUALITY.md

Preencha com a versao que o projeto realmente instalou (leia no arquivo de dependencias; nao copie daqui) e confirme cada comando na pagina oficial da versao.

Para `docs/STACK.md`, uma linha por item: tecnologia, versao instalada, papel, link da documentacao da variante escolhida e link das releases. Inclua a linguagem (PHP, Go ou Rust), o banco de dados e o que o projeto adotar de "Guias E Skills Oficiais".

Para `docs/QUALITY.md`, em "Testes E Validacao", um comando unico que o agente roda antes de dizer que terminou:

- PHP: testes `php artisan test`; formato `./vendor/bin/pint --test` (Pint); analise estatica com PHPStan ou Larastan, se o projeto adotar; auditoria de dependencias `composer audit`.
- Go: testes `go test ./...`; formato `test -z "$(gofmt -l .)"` (o `gofmt -l` sozinho sai 0 mesmo listando arquivos fora do formato); analise `go vet ./...`; auditoria `govulncheck ./...` (ferramenta oficial do projeto Go; confira a instalacao na documentacao dela).
- Rust: testes `cargo test`; formato `cargo fmt --check`; analise `cargo clippy --all-targets`; auditoria de dependencias com `cargo audit` ou `cargo deny`, o que o projeto adotar.
- Frontend (Go e Rust trazem `npm run types:check` e `npm run check`): inclua se o projeto tiver frontend.

Se o comando de teste ainda nao roda (projeto vazio), a tarefa de fazer rodar vem antes de qualquer feature, com `(verifica: <esse comando>)`. Framework nao dispensa teste: ele entrega ferramentas, e quem prova que nada quebrou e o comando.

## Escolha Entre Variantes

O que pesa, nesta ordem de pergunta ao usuario:

1. Quem vai manter o codigo e que linguagem essa pessoa ou equipe domina. Variante que ninguem do projeto le e risco a cada manutencao.
2. Recurso necessario: o projeto precisa de algo que so uma variante tem pagina oficial (veja "Recursos Nativos"; por exemplo, workflows duraveis so em Go e Rust, login pronto por starter kit e Socialite em PHP). Confira na documentacao da variante antes de recomendar.
3. Requisito de desempenho real, em numero, vindo do usuario. Sem numero, nao escolha variante por velocidade: o ganho de desempenho publicado e do fabricante e depende da carga.
4. Hospedagem e custo: o que o usuario ja paga ou quer pagar. Veja "Deploy" de cada variante nos links.
5. Conhecimento dos modelos de IA sobre a variante: Laravel PHP tem muito mais material publico que Go e Rust; as variantes Go e Rust compensam com a documentacao da versao instalada e as skills que trazem. Confira o que a versao instalada entrega.

Sem preferencia do usuario e sem requisito que aponte outra, a recomendacao e Laravel PHP, e o usuario decide.

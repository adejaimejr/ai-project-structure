# Laravel

Referencia para quando a analise de stack (`../stack.md`) chega a Laravel. Formato em `README.md` desta pasta. So links oficiais e instrucoes: o conteudo vive nos links, e o agente le la, nao aqui. As variantes sao **Laravel Rust** (prioridade) e **Laravel Go**.

## Quando Serve

- Candidato para app web, API e app com backend (cliente web, mobile ou desktop falando com um servidor). Projeto que e CLI, biblioteca, site de documentacao ou script recebe "nao se aplica" e a decisao registrada e "nenhum framework".
- A recomendacao inicial para projeto com cara de app web, API ou app com backend e **Laravel Rust**. **Laravel Go** entra quando os criterios de "Escolha Entre Variantes" apontam para ele. A decisao final e do usuario.
- Projeto existente em outra stack: padrao e nao migrar; adicionar testes e regras. Migrar so se o usuario pedir e a analise mostrar ganho que paga o custo.

## Links Oficiais

Antes de usar qualquer link, abra-o: paginas mudam de lugar. Se um link falhar, procure a pagina equivalente no site oficial e diga ao usuario que o link envelheceu; nao invente URL.

Dois tipos de repositorio, cada um para um uso: o do **framework** (`go-framework`, `rust-framework`) para tags, atualizacao e seguranca; o do **esqueleto** (`go`, `rust`) so para o esqueleto da aplicacao e as notas de release do starter.

### Laravel Rust

- Pagina do produto: https://laravel.com/rust
- Documentacao: https://laravel.com/rust/docs
- Instalacao: https://laravel.com/rust/docs/installation
- Atualizacao: https://laravel.com/rust/docs/upgrading
- Fluxo de desenvolvimento, agentes e comandos de verificacao: https://laravel.com/rust/docs/development
- Deploy: https://laravel.com/rust/docs/deployment
- Repositorio do framework: https://github.com/laravel/rust-framework
- Tags do framework (versao atual): https://github.com/laravel/rust-framework/tags e https://github.com/laravel/rust-framework/releases
- Guia de atualizacao do framework: https://github.com/laravel/rust-framework/blob/0.x/UPGRADE.md
- Politica e avisos de seguranca do framework: https://github.com/laravel/rust-framework/security/policy e https://github.com/laravel/rust-framework/security/advisories
- Esqueleto da aplicacao e notas de release do starter: https://github.com/laravel/rust e https://github.com/laravel/rust/releases
- Pacote publicado: https://docs.rs/laravel-rust (crate `laravel-rust`) e https://crates.io/api/v1/crates/laravel-rust
- Anuncio: https://laravel.com/blog/introducing-laravel-for-rust
- Medicao de desempenho publicada pela propria Laravel (informacao do fabricante, nao medicao independente): https://laravel.com/blog/laravel-rust-benchmark

### Laravel Go

- Pagina do produto: https://laravel.com/go
- Documentacao: https://laravel.com/go/docs
- Instalacao: https://laravel.com/go/docs/installation
- Atualizacao: https://laravel.com/go/docs/upgrading
- Fluxo de desenvolvimento, agentes e comandos de verificacao: https://laravel.com/go/docs/development
- Deploy: https://laravel.com/go/docs/deployment
- Repositorio do framework: https://github.com/laravel/go-framework
- Tags do framework (versao atual): https://github.com/laravel/go-framework/tags e https://github.com/laravel/go-framework/releases
- Politica e avisos de seguranca do framework: https://github.com/laravel/go-framework/security/policy e https://github.com/laravel/go-framework/security/advisories
- Esqueleto da aplicacao e notas de release do starter: https://github.com/laravel/go e https://github.com/laravel/go/releases
- Modulo publicado: https://pkg.go.dev/go.laravel.com (modulo `go.laravel.com`)
- Anuncio: https://laravel.com/blog/introducing-laravel-for-go

### Comum

- Como relatar vulnerabilidade: por e-mail, em privado, para security@laravel.com; politica da organizacao em https://github.com/laravel/.github/blob/main/SECURITY.md
- Carta do criador sobre a direcao do Laravel e o papel de cada variante: https://laravel.com/blog/a-letter-to-the-laravel-community
- Central de confianca e seguranca da Laravel: https://trust.laravel.com

Nao ha, nos sites oficiais conferidos, pagina propria de notas de versao nem de politica de suporte por versao: para saber a versao atual e o que mudou, use as tags e releases do repositorio do framework e a pagina de atualizacao.

## Regra De Versao

Antes de instalar, atualizar ou responder sobre API, o agente:

1. le a versao instalada no projeto: `go.mod` (Go) ou `Cargo.toml` e `Cargo.lock` (Rust);
2. le a versao atual e o que mudou nas tags, releases, guia de atualizacao e avisos de seguranca de "Links Oficiais";
3. **le a documentacao da versao instalada antes de escrever codigo, nao depois do erro.** Ela vem junto do pacote: o script `docs-path.sh` da skill `writing-laravel-go-apps` ou `writing-laravel-rust-apps` (em `.agents/skills/` do projeto) imprime a pasta `docs/` da versao do `go.mod` ou do `Cargo.lock`; sem o script, abra a pasta `docs/` do repositorio do framework na tag igual a versao instalada. Nos pilotos de 2026-12-04, quem fez isso errou zero APIs.

Nunca confie na versao que lembra do treino: o framework muda toda semana. Numero de versao, estado e prazo nao ficam registrados neste arquivo: o agente reconfere nos links toda vez que isso entrar na conversa, e diz a data da conferencia.

Instalador do site oficial (`curl ... | sh` ou equivalente) baixa e executa codigo: mostre o comando ao usuario e so rode com o sim dele.

## Recursos Nativos

Antes de criar qualquer um destes, abra a pagina oficial da versao instalada e use o recurso.

- Autenticacao: Go https://laravel.com/go/docs/authentication; Rust https://laravel.com/rust/docs/authentication
- Login social: Go https://laravel.com/go/docs/social-login; Rust https://laravel.com/rust/docs/social-login
- Autorizacao e policies: Go https://laravel.com/go/docs/authorization; Rust https://laravel.com/rust/docs/authorization
- Validacao: Go https://laravel.com/go/docs/validation; Rust https://laravel.com/rust/docs/validation
- Modelos e acesso a dados (ORM): Go https://laravel.com/go/docs/models; Rust https://laravel.com/rust/docs/models
- Migrations: Go https://laravel.com/go/docs/migrations; Rust https://laravel.com/rust/docs/migrations
- Cache: Go https://laravel.com/go/docs/cache; Rust https://laravel.com/rust/docs/cache
- Armazenamento de arquivos (storage): Go https://laravel.com/go/docs/filesystem; Rust https://laravel.com/rust/docs/filesystem
- Filas: Go https://laravel.com/go/docs/queues; Rust https://laravel.com/rust/docs/queues
- Fluxos de trabalho duraveis (workflows): Go https://laravel.com/go/docs/workflows; Rust https://laravel.com/rust/docs/workflows
- Notificacoes: Go https://laravel.com/go/docs/notifications; Rust https://laravel.com/rust/docs/notifications
- E-mail: Go https://laravel.com/go/docs/mail; Rust https://laravel.com/rust/docs/mail
- Agendamento: Go https://laravel.com/go/docs/scheduling; Rust https://laravel.com/rust/docs/scheduling
- Testes: Go https://laravel.com/go/docs/testing; Rust https://laravel.com/rust/docs/testing
- Criptografia e hash de senha (nunca a mao): Go https://laravel.com/go/docs/encryption e https://laravel.com/go/docs/hashing; Rust https://laravel.com/rust/docs/encryption e https://laravel.com/rust/docs/hashing
- Sessao: Go https://laravel.com/go/docs/session; Rust https://laravel.com/rust/docs/session
- Protecao CSRF: Go https://laravel.com/go/docs/csrf; Rust https://laravel.com/rust/docs/csrf
- Limite de requisicoes: Go https://laravel.com/go/docs/rate-limiting; Rust https://laravel.com/rust/docs/rate-limiting

Lacuna que a pagina oficial nao cobre: explique a lacuna ao usuario, peca confirmacao e registre em `docs/DECISIONS.md`, como manda o `AGENTS.md`.

## Guias E Skills Oficiais

- Toda aplicacao nova, em Go ou Rust, ja traz na raiz um `AGENTS.md`, um `CLAUDE.md` que importa o `AGENTS.md` e a pasta `.agents/skills/` com skills por area (estrutura, banco e modelos, validacao, autenticacao, filas, testes, frontend e atualizacao), mais a documentacao da versao instalada empacotada. Detalhes: https://laravel.com/go/docs/development e https://laravel.com/rust/docs/development (secao "Developing with AI agents").
- O servidor MCP oficial para o fluxo de hospedagem e o Laravel Cloud MCP (veja "Ecossistema"). Nos links conferidos nao ha servidor MCP oficial de desenvolvimento local para Go e Rust.
- **Convivencia com esta estrutura**: as skills e guias oficiais mandam em **codigo e API** (onde cada coisa fica, como escrever, como testar). O `AGENTS.md` do projeto manda em **processo, memoria e verificacao** (ordem de leitura, `docs/`, tarefas com `(verifica: ...)`, decisoes). Nao duplique um no outro. Como o projeto ja nasce com `AGENTS.md`, nao sobrescreva: mescle com a estrutura desta skill pelo fluxo de conflitos do `SKILL.md`, com confirmacao do usuario, e preserve as instrucoes oficiais fora dos blocos gerenciados.

### Armadilhas Conhecidas

Achadas nos pilotos de 2026-12-04 (seis execucoes, esqueleto da versao entao atual; detalhe em `docs/consensus/2026-12-04-laravel-debate/pilotos.md` no repositorio da skill). Podem ja ter sido corrigidas: **reconfira na documentacao da versao instalada e diga a data da conferencia** antes de contar com qualquer uma.

- Rota de API sem guard nem sessao devolve erro 500, nao o 401 que `authentication.md` promete. Teste esse caso de proposito e proteja a rota com guard ou sessao.
- Os testes exigem Postgres e a variavel `DATABASE_URL`, sem aviso no `AGENTS.md` do esqueleto. SQLite em memoria, driver do proprio framework, resolve para teste local: confirme na pagina de testes e de banco da versao instalada.
- Exemplos desatualizados no Rust: o tipo do `id` nos exemplos da documentacao difere do esqueleto (`i64` contra `u64`) e a versao do crate em `database.md` esta velha. O esqueleto e o `Cargo.lock` mandam, nao o exemplo.

## Linhas Para STACK.md E QUALITY.md

Preencha com a versao que o projeto realmente instalou (leia no arquivo de dependencias; nao copie daqui) e confirme cada comando na pagina oficial da versao.

Para `docs/STACK.md`, uma linha por item: tecnologia, versao instalada, papel, link da documentacao da variante escolhida e link das tags. Inclua a linguagem (Go ou Rust), o banco de dados, a biblioteca de frontend e o que o projeto adotar de "Guias E Skills Oficiais" e de "Ecossistema".

Para `docs/QUALITY.md`, em "Testes E Validacao", um comando unico que o agente roda antes de dizer que terminou:

- Go: testes `go test ./...`; formato `test -z "$(gofmt -l .)"` (o `gofmt -l` sozinho sai 0 mesmo listando arquivos fora do formato); analise `go vet ./...`; auditoria `govulncheck ./...` (ferramenta oficial do projeto Go; confira a instalacao na documentacao dela).
- Rust: testes `cargo test`; formato `cargo fmt --check`; analise `cargo clippy --all-targets`; auditoria de dependencias com `cargo audit` ou `cargo deny`, o que o projeto adotar.
- Frontend (Go e Rust trazem `npm run types:check` e `npm run check`): inclua se o projeto tiver frontend.

**Teste verde nao basta.** Toda tarefa de feature prova o caminho real, sem usar o atalho de login de teste (`ActingAs` em Go, `acting_as` em Rust) como unica prova de autenticacao: ao menos um teste ou verificacao exercita o login ou o guard real (credencial valida entra, invalida e recusada, rota protegida sem login e recusada). Motivo: no piloto com Go, os testes passaram com um guard que sempre devolvia usuario nulo, e a API nao funcionava para ninguem fora dos testes.

Se o comando de teste ainda nao roda (projeto vazio), a tarefa de fazer rodar vem antes de qualquer feature, com `(verifica: <esse comando>)`. Framework nao dispensa teste: ele entrega ferramentas, e quem prova que nada quebrou e o comando.

## Escolha Entre Variantes

**Ponto de partida: Laravel Rust.** Para app web, API ou app com backend, a recomendacao inicial e Laravel Rust. Laravel Go entra quando os criterios abaixo apontam para ele. Pergunte o que falta (regra "Nunca Inferir"), pese e deixe o usuario decidir:

1. Quem mantem o codigo e que linguagem domina. Equipe que le Go e ninguem le Rust aponta para Go; o contrario aponta para Rust. Variante que ninguem do projeto le e risco a cada manutencao.
2. Clientes do projeto: so web; mobile (Android e iOS); desktop (Windows, macOS e Linux). O servidor atende qualquer cliente. Para app desktop ou mobile na mesma linguagem do backend, Rust tem o Tauri 2; Go tem o Wails (so desktop). Links em "Ecossistema".
3. Frontend: as duas variantes usam Inertia com React, Vue ou Svelte. Pergunte a preferencia da equipe; nao muda a variante.
4. Robustez: o quanto o projeto precisa que o compilador recuse erro antes de rodar. Pese com o que a equipe sabe manter.
5. Desempenho: so com numero vindo do usuario. O ganho publicado pela Laravel e do fabricante e depende da carga.
6. Hospedagem e custo: o que o usuario ja paga ou quer pagar. Veja "Deploy" de cada variante e o Laravel Cloud em "Ecossistema".
7. Velocidade de build: **criterio de menor peso**. O ciclo de compilacao do Go costuma ser mais curto; so decide quando for requisito explicito do usuario.
8. Recurso necessario: confira se a pagina oficial do recurso existe nas duas variantes (veja "Recursos Nativos") antes de recomendar.

Quando nada aponta para outra, a recomendacao e Laravel Rust.

## Ecossistema

O que cerca cada variante e ajuda a escolher e a trabalhar. Confira cada pagina na versao instalada antes de afirmar algo ao usuario.

### Frontend e build

- Inertia (paginas em React, Vue ou Svelte sem escrever uma API): Go https://laravel.com/go/docs/inertia; Rust https://laravel.com/rust/docs/inertia; projeto Inertia https://inertiajs.com
- Vite (build do frontend): Go https://laravel.com/go/docs/vite; Rust nao tem pagina propria, o uso aparece em https://laravel.com/rust/docs/inertia; Vite https://vite.dev; Vite Plus https://viteplus.dev. A pagina de instalacao diz o que o esqueleto novo ja traz: https://laravel.com/go/docs/installation e https://laravel.com/rust/docs/installation

### Tempo real

- Broadcasting: Go https://laravel.com/go/docs/broadcasting; Rust https://laravel.com/rust/docs/broadcasting
- WebSockets com o Reverb (servidor local de desenvolvimento): Go https://laravel.com/go/docs/websockets; Rust https://laravel.com/rust/docs/websockets; repositorio https://github.com/laravel/reverb
- Echo, biblioteca de cliente: https://github.com/laravel/echo

### Hospedagem

- Laravel Cloud: https://laravel.com/cloud e documentacao https://laravel.com/cloud/docs/intro
- Cloud MCP, servidor MCP oficial para gerenciar aplicacoes e deploys no Cloud: https://laravel.com/cloud/docs/mcp-server
- Recursos do Cloud: https://laravel.com/cloud/docs/resources/databases/postgres, https://laravel.com/cloud/docs/resources/object-storage, https://laravel.com/cloud/docs/resources/websockets e https://laravel.com/cloud/docs/queues
- Anuncio de Rust e Cloud para qualquer framework: https://laravel.com/blog/laravel-rust-and-laravel-cloud-for-every-framework

### Esqueletos e starter kits oficiais

- Esqueleto base: https://github.com/laravel/rust e https://github.com/laravel/go
- Laravel Rust com Flux e React, com autenticacao pronta: https://github.com/laravel/laravel-rust-flux-react
- Starters para o Laravel Cloud: https://github.com/laravel/cloud-starter-laravel-rust e https://github.com/laravel/cloud-starter-laravel-go
- Antes de adotar um starter, leia o `README` dele e confirme com o usuario; starter e ponto de partida, nao dispensa teste.

### Apps cliente

- Rust: Tauri 2 para app desktop e mobile na mesma linguagem do backend: https://v2.tauri.app/, pre-requisitos em https://v2.tauri.app/start/prerequisites/ e repositorio https://github.com/tauri-apps/tauri
- Go: Wails para app desktop: https://github.com/wailsapp/wails
- Mobile para qualquer backend, inclusive este: Flutter https://flutter.dev ou React Native https://reactnative.dev

### Token De API Para App Mobile Ou Desktop

Go e Rust **nao trazem token de API pronto**. A documentacao manda o app escrever um request guard: Go https://laravel.com/go/docs/authentication#stateless-authentication; Rust https://laravel.com/rust/docs/authentication#request-guards (o mesmo texto esta em `docs/authentication.md` do pacote instalado). **Avise o usuario disso sempre que o projeto tiver cliente mobile ou desktop.** Regra:

- Guard de token so com a lacuna explicada ao usuario, o sim dele e o registro em `docs/DECISIONS.md`.
- Testes de seguranca obrigatorios: token invalido, token revogado e token de outro usuario, cada um recusado.
- Revisao por outro modelo antes de dar a tarefa como pronta.
- Nunca um guard que sempre devolve usuario nulo ou fixo: foi o defeito do piloto, e passou nos testes (veja "Teste verde nao basta").

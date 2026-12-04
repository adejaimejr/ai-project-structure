# Spec 0009 - Decisao de stack no scaffold, com Laravel Rust e Go como candidatos

**Status:** Concluida
**Nota de status:** T-112 a T-115 concluidas em 2026-12-04; em 2026-12-04 o usuario revisou a spec (DEC-011 a DEC-018: Laravel PHP sai, a decisao de stack deixa de ser opcional, Laravel Rust e prioridade, ecossistema, token de API, armadilhas, prova real) e a T-117 refaz os textos e portoes. Falta T-116 (PR, tag e Release; nada foi publicado e a skill continua em 2.16.0, nao lancada). `Concluida` fica para o usuario, como na spec 0008.
**Criada em:** 2026-12-04
**Esforco:** M, porque sao dois arquivos de referencia novos, uma pergunta na entrevista, uma regra no bloco core, bump e portoes; nenhum script, instalador ou dependencia.

## Problema E Resultado Esperado

- Problema: o usuario sofre em projetos sem padronizacao, sem certeza de que ha metodo, com medo de arrumar uma coisa e estragar outra e medo de seguranca (relato do usuario em 2026-12-04). A tese dele e que um framework opinativo, que ja entrega autenticacao, validacao, banco, filas e testes, deixa o trabalho dos agentes mais padronizado e mais seguro. O consenso de 2026-12-04 (quatro modelos, voto 4 a 0) rejeitou Laravel como **padrao** da skill: a skill serve tambem a CLI, biblioteca e docs, e doc de framework copiada envelhece. O usuario decidiu, depois do debate, entregar a documentacao e deixar a IA analisar e conversar para decidir caso a caso, de forma opcional.
- Resultado esperado: um roteiro de decisao de stack (`references/stack.md`), com a primeira (e por ora unica) referencia de framework suportado, `references/frameworks/laravel.md` (Laravel Rust e Laravel Go, com links oficiais para o agente conferir versao, ecossistema e armadilhas conhecidas), a pergunta 6 da entrevista e uma regra agnostica de "reaproveitar antes de criar" no bloco core. Quem passa pela decisao (todo scaffold, ou projeto existente a pedido) sai com decisao registrada, `STACK.md` e `QUALITY.md` preenchidos e **um comando de teste real**, qualquer que seja a stack.

## Escopo

### Incluido

- `SKILL.md`: pergunta 6 da entrevista (a decisao de stack, DEC-012), passo 6b do scaffold e rota "Analisar A Stack" para projeto existente.
- `references/stack.md`: roteiro da analise.
- `references/frameworks/README.md` (formato fixo de oito secoes, a oitava `## Ecossistema`, e como adicionar um framework) e `references/frameworks/laravel.md`.
- Regra agnostica em "Como Trabalhar" do bloco core (`assets/AGENTS.md` e `AGENTS.md` da raiz), com o texto aprovado no consenso.
- Etapa `verificar_frameworks` no verificador, evals 15 e 16, README e CHANGELOG da skill, bump 2.16.0.
- Conserto do teste I2 do adaptador Cloudroom (`BASH_ENV`), achado durante esta spec porque o verificador abria threads pagas.

### Fora Do Escopo

- Qualquer modulo ativo novo em `AGENTS.md` (sem bloco `stack`), instalador, template de projeto Laravel, dependencia nova.
- Tornar Laravel o padrao da skill ou obrigar framework: o consenso rejeitou, e "nenhum framework" e decisao valida (DEC-012). Laravel PHP: fora da skill (DEC-011).
- Copiar documentacao de framework para a skill ou para o projeto.
- Segundo framework (Rails, Django, Next.js e outros): o caminho esta pronto (DEC-002), nenhum e escrito aqui.
- Medir se Laravel reduz de fato bug ou falha de seguranca: nao ha comparacao controlada, e a skill nao afirma isso.

## Criterios De Aceite

Verificaveis por comando:

- `portao_t112.py` (ajustado pelas DEC-011 a DEC-018): `references/stack.md`, `references/frameworks/README.md` e `SKILL.md` com a pergunta 6 como decisao de stack em quatro degraus (usar framework ou nao, qual framework, qual variante, ou "nenhum framework"), as oito perguntas, os criterios explicitos, Laravel Rust como recomendacao inicial, nao migrar por padrao, "Avançar" que adia, as regras de prova real, de ler a documentacao instalada e do token de API, e o fechamento obrigatorio com comando de teste real e `(verifica: ...)`.
- `portao_t113.py` (ajustado): `references/frameworks/laravel.md` com as oito secoes (a oitava, `## Ecossistema`), links oficiais de Rust e Go (framework, esqueleto, pacote, seguranca), regra de versao com leitura da documentacao instalada antes de codar, os recursos nativos com pagina de Go e de Rust, linhas de `STACK.md` e `QUALITY.md` por variante, "teste verde nao basta", "Armadilhas Conhecidas", escolha entre variantes com Rust de ponto de partida, ecossistema, regra do token de API, sem Laravel PHP, Boost nem Agent Kit, sem aviso de maturidade nem numero de versao fixo.
- `portao_t117.py`: DEC-011 a DEC-018 na spec, decisao de stack nao opcional em `SKILL.md`, `stack.md` e evals 15 e 16, Laravel PHP fora, Rust como recomendacao inicial, formato de oito secoes no README, no verificador e em `laravel.md`, regras de prova real e token, portoes T-112 e T-113 verdes, memoria registrada e `--strict` limpo.
- `portao_t114.py`: regra no core (template e raiz identicos), bump 2.16.0 coerente, CHANGELOG, README, evals 15 e 16, `--strict` sem erros nem avisos e verificador em exit 0.
- `verify_repository.py` em exit 0 e `validate_structure.py . --strict` com 0 erros e 0 avisos.

Julgados na mao:

- Cada URL de `laravel.md` foi aberta com `curl` na data da escrita (status 200, ou redirect valido para a pagina certa). Registrado na evidencia da T-113, com as que nao foram achadas.
- Leitura de `stack.md` por outra pessoa ou modelo: o roteiro pede o que falta antes de recomendar e recomenda "nenhum framework" onde o projeto nao e app web, API ou app com backend (DEC-012).

## Decisoes

- **DEC-001 (opcional e por resposta explicita; substituida em parte pela DEC-012: no scaffold a decisao de stack nao e mais opcional, o resto vale):** a analise nao e padrao nem modulo ativo. Entra pela pergunta 6 da entrevista (so com "sim"; "Avançar" e silencio nao ativam; recomendada so quando a stack esta indefinida ou o projeto e app web) ou a pedido depois ("analisa a stack"). Motivo: consenso de 2026-12-04 e decisao do usuario. Rejeitada: tornar Laravel padrao.
- **DEC-002 (um framework hoje, caminho pronto para outros; ajuste do usuario em 2026-12-04; formato passou de sete para oito secoes pela DEC-014):** `references/frameworks/` e a lista de frameworks suportados; `laravel.md` e o primeiro e unico. `stack.md` le a pasta para saber quais existem e diz como adicionar um (arquivo novo com as oito secoes de `frameworks/README.md`, DEC-014). Stack sem arquivo ali segue o caminho generico (`STACK.md` com links oficiais). Rejeitada: embutir Laravel em `stack.md`, que obrigaria reescrever o roteiro a cada framework novo.
- **DEC-003 (Laravel principal para app web e API; ajuste do usuario; "nao se aplica" virou "nenhum framework" pela DEC-012 e a variante recomendada vem da DEC-013):** na triagem, Laravel e o candidato principal quando o projeto e app web ou API; alternativas (Rails, Django, Next.js e outras) aparecem so quando o caso claramente pede outra coisa, em uma linha. Projeto que nao e app web (CLI, biblioteca, docs, script) recebe a recomendacao "nenhum framework" (DEC-012). Projeto existente em outra stack: padrao nao migrar, adicionar testes e regras; migrar so a pedido, com o custo dito. A decisao e sempre do usuario.
- **DEC-004 (sem aviso de maturidade; ajuste do usuario):** estado de beta nao e criterio de risco da analise nem texto de `laravel.md`: nada de aviso de maturidade nem data de beta. A regra de conferir a versao atual nos links oficiais antes de instalar, atualizar ou responder sobre API fica, e ja cobre a passagem de beta para estavel. Os criterios da analise sao seis: o que a stack ja entrega, maturidade do ecossistema, defaults de seguranca, facilidade de teste, conhecimento dos modelos de IA e custo de hospedagem.
- **DEC-005 (so links e instrucoes):** `laravel.md` nao copia documentacao nem fixa numero de versao; so aponta links oficiais conferidos e diz como o agente descobre a versao instalada (`composer.json`, `go.mod`, `Cargo.toml`) e a atual. Link que nao foi achado fica de fora, nunca inventado. Motivo: doc copiada envelhece, e o Laravel muda toda semana.
- **DEC-006 (o que Boost e Agent Kit sao; substituida pela DEC-011: Boost e Agent Kit sao de Laravel PHP e sairam de `laravel.md`; o que vale e que Go e Rust trazem `AGENTS.md` e `.agents/skills/`):** a conferencia dos links mostrou que o "Agent Kit" anunciado por Laravel (2026-12-01) e um starter kit para **construir** agentes de IA em Laravel PHP (Slack, Telegram, GitHub, web), nao um guia de codigo para o agente que escreve o projeto. O guia de codigo em Laravel PHP e o **Laravel Boost**; Go e Rust trazem `AGENTS.md` e `.agents/skills/` em todo projeto novo. `laravel.md` separa os dois e so manda considerar o Agent Kit se o produto for um agente.
- **DEC-007 (a dor do usuario vira portao; "nao se aplica" virou "nenhum framework" pela DEC-012):** a analise sempre termina com um comando de teste real em `QUALITY.md` (rodado uma vez, com o resultado registrado) e tarefas com `(verifica: ...)`, qualquer que seja a stack, inclusive "nenhum framework" e "nao migrar". A skill nao promete que framework resolve sozinho o medo de quebrar e de falha de seguranca.
- **DEC-008 (regra no core, convivencia com skills oficiais):** a regra agnostica de reaproveitar antes de criar entra em "Como Trabalhar" com o texto do consenso, e declara que guias e agent skills oficiais da stack mandam em codigo e API, enquanto o `AGENTS.md` manda em processo, memoria e verificacao. Impacto de projeto: copiada para `docs/DECISIONS.md`.
- **DEC-009 (versao):** minor, 2.16.0, porque o bloco core muda (marcadores `core`, `specs`, `loop` e `github` sobem juntos).
- **DEC-010 (variante padrao; SUBSTITUIDA pelas DEC-011 e DEC-013: Laravel PHP saiu da skill e a prioridade e Laravel Rust):** sem preferencia do usuario nem requisito que aponte outra, `laravel.md` recomenda Laravel PHP (mais material publico para os modelos e ecossistema de primeira parte), e o usuario decide. Go e Rust entram quando a equipe, o recurso necessario ou um requisito de desempenho **em numero** apontarem para eles. Proposta do agente que escreveu a spec; o usuario discordou em 2026-12-04.

- **DEC-011 (Laravel PHP sai da skill; usuario, 2026-12-04):** Laravel PHP nao e mais candidato nem e citado como opcao em `stack.md` e `laravel.md`. As variantes sao Laravel Rust e Laravel Go. Saem junto o Laravel Boost e o Agent Kit (sao de PHP) e as paginas oficiais de PHP. Motivo: decisao do usuario. Substitui DEC-010 e, em parte, DEC-006.
- **DEC-012 (a decisao de stack nao e mais opcional no scaffold; usuario, 2026-12-04):** ao criar o projeto, agente e usuario sempre chegam juntos a uma decisao, nesta ordem: (a) usar framework ou nao; (b) se ha mais de um framework em `references/frameworks/`, qual; (c) a variante ou linguagem do framework escolhido; (d) ou "nenhum framework" (CLI, biblioteca, docs, script), que tambem e decisao valida e registrada. A pergunta 6 vira esse passo (opcoes: decidir agora, ja decidi, "Avançar"). "Avançar" adia: vira a tarefa "Decidir a stack do projeto" em `TASKS.md` e nunca autoriza o agente a decidir. A rota "analisa a stack" para projeto existente continua. Substitui DEC-001 no que ela dizia de opcional.
- **DEC-013 (Laravel Rust e a prioridade; criterios para Go; usuario, 2026-12-04):** quando o projeto tem cara de app web, API ou app com backend, a recomendacao inicial e Laravel Rust; Laravel Go entra quando os criterios apontam (equipe que domina Go, ciclo de compilacao rapido como requisito explicito). Os criterios da escolha: clientes do projeto (so web, mobile Android e iOS, desktop Windows, macOS e Linux), frontend, robustez, desempenho, quem mantem e hospedagem; velocidade de build e o de menor peso. Quando nada aponta, Laravel Rust. A decisao final e do usuario. Substitui DEC-010.
- **DEC-014 (ecossistema por variante; usuario, 2026-12-04):** `laravel.md` ganha a oitava secao obrigatoria `## Ecossistema` (o formato de `frameworks/README.md` passa de sete para oito secoes e `verificar_frameworks` confere): Inertia com React, Vue e Svelte, Vite, broadcasting e Reverb com Echo, Laravel Cloud e Cloud MCP, esqueletos e starter kits oficiais, apps cliente (Tauri 2 para Rust, Wails para Go, Flutter e React Native para qualquer backend). Cada link foi aberto antes de entrar; sem URL oficial, fica de fora e o relatorio diz.
- **DEC-015 (token de API para app mobile ou desktop; usuario, 2026-12-04):** Go e Rust nao trazem token de API pronto; as docs (`docs/authentication.md` de `laravel/go-framework` e `laravel/rust-framework`, secao stateless ou request guards) mandam o app escrever um request guard. A analise avisa isso quando o projeto tem cliente mobile ou desktop. Guard de token so com a lacuna explicada, o sim do usuario, registro em `DECISIONS.md`, testes de seguranca (token invalido, revogado, de outro usuario) e revisao por outro modelo. Nunca um guard que sempre devolve usuario nulo ou fixo.
- **DEC-016 (armadilhas conhecidas dos pilotos):** `laravel.md` ganha `### Armadilhas Conhecidas` (em "Guias E Skills Oficiais") com as licoes de `docs/consensus/2026-12-04-laravel-debate/pilotos.md`: rota de API sem guard nem sessao da 500 e nao o 401 da doc; testes exigem Postgres e `DATABASE_URL` e SQLite em memoria do proprio framework resolve; exemplos desatualizados no Rust (id `i64` contra `u64`, versao do crate). Com a data da conferencia e a instrucao de reconferir.
- **DEC-017 (teste verde nao basta; ler antes de escrever; usuario, 2026-12-04):** no passo 6 de `stack.md` e em `laravel.md`, toda tarefa de feature prova o caminho real, sem `ActingAs` ou `acting_as` como unica prova de autenticacao: ao menos um teste ou verificacao exercita o login ou o guard real (no piloto Grok em Go os testes passaram com um guard que sempre devolvia nulo). E o agente le a documentacao da versao instalada (pasta `docs/` do pacote, pelo script `docs-path` das skills do esqueleto, ou a tag do GitHub) antes de escrever codigo, nao depois do erro (nos pilotos, quem fez isso errou zero APIs).
- **DEC-018 (links oficiais de Go e Rust; usuario, 2026-12-04):** para tags, atualizacao e seguranca, os repositorios do framework (`laravel/go-framework`, `laravel/rust-framework`); os do esqueleto (`laravel/go`, `laravel/rust`) so para o esqueleto e as notas de release do starter; `pkg.go.dev/go.laravel.com`, `docs.rs` e a API do `crates.io` para `laravel-rust`; seguranca por `security@laravel.com` e `github.com/laravel/.github` (`SECURITY.md`). Lista conferida em `docs/consensus/2026-12-04-laravel-debate/links-go-rust-gpt.md`.

## Tarefas

- T-112: roteiro da analise (`stack.md`, `frameworks/README.md`) e pergunta 6 com rota no `SKILL.md`
- T-113: `references/frameworks/laravel.md` com URLs conferidas
- T-114: regra no core, bump 2.16.0, verificador, evals, README e CHANGELOG
- T-115: fechamento do consenso, decisoes e sessao
- T-116: publicar a skill 2.16.0 (PR, tag e Release); nao feita, por ordem do usuario
- T-117: revisao da spec com as DEC-011 a DEC-018 (stack.md, laravel.md, SKILL.md, evals, portoes T-112 e T-113 ajustados, portao novo `portao_t117.py`)

## Perguntas Abertas

- (Nenhuma.) A DEC-010 foi substituida pelo usuario em 2026-12-04 (DEC-011 e DEC-013).

## Evidencia De Conclusao

- Verificacao: `python3 docs/skills/ai-project-structure/evals/portao_t112.py`, `portao_t113.py`, `portao_t114.py`, `portao_t115.py` e `portao_t117.py`; `python3 docs/skills/ai-project-structure/evals/verify_repository.py`; `python3 docs/skills/ai-project-structure/scripts/validate_structure.py . --strict`. As URLs de `laravel.md` foram abertas com `curl` em 2026-12-04 (105 URLs, todas 200; ver a evidencia da T-117).
- Resultado: portoes 10/10, 10/10, 7/7, 6/6 e 9/9; verificador 95/95; `--strict` com 0 erros e 0 avisos. Julgamento humano e de outros modelos: duas revisoes somente leitura do GPT 6 Luna (achados corrigidos em `ad69ef0` e `f669072`) e a entrevista da pergunta 6 simulada com o Grok 4.6 (`docs/consensus/2026-12-04-laravel-debate/simulacao-entrevista.md`). Publicacao: PR #10 com CI verde em Linux e macOS, squash `c55632c`, tag `v2.16.0`, Release publicada pelo `release.yml` (T-116). `Concluida` em 2026-12-04, com a publicacao autorizada pelo usuario.

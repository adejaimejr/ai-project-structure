# Spec 0009 - Analise de stack opcional, com Laravel como candidato principal

**Status:** Em andamento
**Nota de status:** T-112 a T-114 concluidas e T-115 com portao verde em 2026-12-04; falta T-116 (PR, tag e Release) e a ratificacao de DEC-010. `Concluida` fica para o usuario, como na spec 0008.
**Criada em:** 2026-12-04
**Esforco:** M, porque sao dois arquivos de referencia novos, uma pergunta na entrevista, uma regra no bloco core, bump e portoes; nenhum script, instalador ou dependencia.

## Problema E Resultado Esperado

- Problema: o usuario sofre em projetos sem padronizacao, sem certeza de que ha metodo, com medo de arrumar uma coisa e estragar outra e medo de seguranca (relato do usuario em 2026-12-04). A tese dele e que um framework opinativo, que ja entrega autenticacao, validacao, banco, filas e testes, deixa o trabalho dos agentes mais padronizado e mais seguro. O consenso de 2026-12-04 (quatro modelos, voto 4 a 0) rejeitou Laravel como **padrao** da skill: a skill serve tambem a CLI, biblioteca e docs, e doc de framework copiada envelhece. O usuario decidiu, depois do debate, entregar a documentacao e deixar a IA analisar e conversar para decidir caso a caso, de forma opcional.
- Resultado esperado: um roteiro opcional de analise de stack (`references/stack.md`), com a primeira (e por ora unica) referencia de framework suportado, `references/frameworks/laravel.md` (Laravel PHP, Go e Rust, com links oficiais para o agente conferir versao), uma pergunta nova na entrevista e uma regra agnostica de "reaproveitar antes de criar" no bloco core. Quem aceita a analise sai com decisao registrada, `STACK.md` e `QUALITY.md` preenchidos e **um comando de teste real**, qualquer que seja a stack.

## Escopo

### Incluido

- `SKILL.md`: pergunta 6 da entrevista, passo 6b do scaffold e rota "Analisar A Stack" para projeto existente.
- `references/stack.md`: roteiro da analise.
- `references/frameworks/README.md` (formato fixo de sete secoes e como adicionar um framework) e `references/frameworks/laravel.md`.
- Regra agnostica em "Como Trabalhar" do bloco core (`assets/AGENTS.md` e `AGENTS.md` da raiz), com o texto aprovado no consenso.
- Etapa `verificar_frameworks` no verificador, evals 15 e 16, README e CHANGELOG da skill, bump 2.16.0.
- Conserto do teste I2 do adaptador Cloudroom (`BASH_ENV`), achado durante esta spec porque o verificador abria threads pagas.

### Fora Do Escopo

- Qualquer modulo ativo novo em `AGENTS.md` (sem bloco `stack`), instalador, template de projeto Laravel, dependencia nova.
- Tornar Laravel o padrao da skill ou obrigar framework: o consenso rejeitou, e a analise so entra com resposta explicita.
- Copiar documentacao de framework para a skill ou para o projeto.
- Segundo framework (Rails, Django, Next.js e outros): o caminho esta pronto (DEC-002), nenhum e escrito aqui.
- Medir se Laravel reduz de fato bug ou falha de seguranca: nao ha comparacao controlada, e a skill nao afirma isso.

## Criterios De Aceite

Verificaveis por comando:

- `portao_t112.py`: `references/stack.md`, `references/frameworks/README.md` e `SKILL.md` com a pergunta 6, a rota curta, os criterios explicitos, a triagem por tipo (Laravel principal para app web e API, "nao se aplica" para o resto, nao migrar por padrao) e o fechamento obrigatorio com comando de teste real e `(verifica: ...)`.
- `portao_t113.py`: `references/frameworks/laravel.md` com as sete secoes, links oficiais das tres variantes, regra de versao, os doze recursos nativos com pagina oficial, linhas de `STACK.md` e `QUALITY.md` por variante (testes, formato, analise estatica, auditoria), convivencia com `AGENTS.md`, nenhum aviso de maturidade nem data de beta, nenhum numero de versao fixo.
- `portao_t114.py`: regra no core (template e raiz identicos), bump 2.16.0 coerente, CHANGELOG, README, evals 15 e 16, `--strict` sem erros nem avisos e verificador em exit 0.
- `verify_repository.py` em exit 0 e `validate_structure.py . --strict` com 0 erros e 0 avisos.

Julgados na mao:

- Cada URL de `laravel.md` foi aberta com `curl` na data da escrita (status 200, ou redirect valido para a pagina certa). Registrado na evidencia da T-113, com as que nao foram achadas.
- Leitura de `stack.md` por outra pessoa ou modelo: o roteiro pede o que falta antes de recomendar e nao recomenda framework onde "nao se aplica".

## Decisoes

- **DEC-001 (opcional e por resposta explicita):** a analise nao e padrao nem modulo ativo. Entra pela pergunta 6 da entrevista (so com "sim"; "Avançar" e silencio nao ativam; recomendada so quando a stack esta indefinida ou o projeto e app web) ou a pedido depois ("analisa a stack"). Motivo: consenso de 2026-12-04 e decisao do usuario. Rejeitada: tornar Laravel padrao.
- **DEC-002 (um framework hoje, caminho pronto para outros; ajuste do usuario em 2026-12-04):** `references/frameworks/` e a lista de frameworks suportados; `laravel.md` e o primeiro e unico. `stack.md` le a pasta para saber quais existem e diz como adicionar um (arquivo novo com as sete secoes de `frameworks/README.md`). Stack sem arquivo ali segue o caminho generico (`STACK.md` com links oficiais). Rejeitada: embutir Laravel em `stack.md`, que obrigaria reescrever o roteiro a cada framework novo.
- **DEC-003 (Laravel principal para app web e API; ajuste do usuario):** na triagem, Laravel e o candidato principal quando o projeto e app web ou API; alternativas (Rails, Django, Next.js e outras) aparecem so quando o caso claramente pede outra coisa, em uma linha. Projeto que nao e app web (CLI, biblioteca, docs, script) recebe "nao se aplica". Projeto existente em outra stack: padrao nao migrar, adicionar testes e regras; migrar so a pedido, com o custo dito. A decisao e sempre do usuario.
- **DEC-004 (sem aviso de maturidade; ajuste do usuario):** estado de beta nao e criterio de risco da analise nem texto de `laravel.md`: nada de aviso de maturidade nem data de beta. A regra de conferir a versao atual nos links oficiais antes de instalar, atualizar ou responder sobre API fica, e ja cobre a passagem de beta para estavel. Os criterios da analise sao seis: o que a stack ja entrega, maturidade do ecossistema, defaults de seguranca, facilidade de teste, conhecimento dos modelos de IA e custo de hospedagem.
- **DEC-005 (so links e instrucoes):** `laravel.md` nao copia documentacao nem fixa numero de versao; so aponta links oficiais conferidos e diz como o agente descobre a versao instalada (`composer.json`, `go.mod`, `Cargo.toml`) e a atual. Link que nao foi achado fica de fora, nunca inventado. Motivo: doc copiada envelhece, e o Laravel muda toda semana.
- **DEC-006 (o que Boost e Agent Kit sao):** a conferencia dos links mostrou que o "Agent Kit" anunciado por Laravel (2026-12-01) e um starter kit para **construir** agentes de IA em Laravel PHP (Slack, Telegram, GitHub, web), nao um guia de codigo para o agente que escreve o projeto. O guia de codigo em Laravel PHP e o **Laravel Boost**; Go e Rust trazem `AGENTS.md` e `.agents/skills/` em todo projeto novo. `laravel.md` separa os dois e so manda considerar o Agent Kit se o produto for um agente.
- **DEC-007 (a dor do usuario vira portao):** a analise sempre termina com um comando de teste real em `QUALITY.md` (rodado uma vez, com o resultado registrado) e tarefas com `(verifica: ...)`, qualquer que seja a stack, inclusive "nao se aplica" e "nao migrar". A skill nao promete que framework resolve sozinho o medo de quebrar e de falha de seguranca.
- **DEC-008 (regra no core, convivencia com skills oficiais):** a regra agnostica de reaproveitar antes de criar entra em "Como Trabalhar" com o texto do consenso, e declara que guias e agent skills oficiais da stack mandam em codigo e API, enquanto o `AGENTS.md` manda em processo, memoria e verificacao. Impacto de projeto: copiada para `docs/DECISIONS.md`.
- **DEC-009 (versao):** minor, 2.16.0, porque o bloco core muda (marcadores `core`, `specs`, `loop` e `github` sobem juntos).
- **DEC-010 (variante padrao):** sem preferencia do usuario nem requisito que aponte outra, `laravel.md` recomenda Laravel PHP (mais material publico para os modelos e ecossistema de primeira parte), e o usuario decide. Go e Rust entram quando a equipe, o recurso necessario ou um requisito de desempenho **em numero** apontarem para eles. Proposta do agente que escreveu a spec; vale ate o usuario discordar.

## Tarefas

- T-112: roteiro da analise (`stack.md`, `frameworks/README.md`) e pergunta 6 com rota no `SKILL.md`
- T-113: `references/frameworks/laravel.md` com URLs conferidas
- T-114: regra no core, bump 2.16.0, verificador, evals, README e CHANGELOG
- T-115: fechamento do consenso, decisoes e sessao

## Perguntas Abertas

- DEC-010: o usuario ratifica Laravel PHP como variante recomendada quando nao ha preferencia nem requisito que aponte Go ou Rust? Enquanto nao responder, vale a proposta e `laravel.md` diz que o usuario decide.

## Evidencia De Conclusao

- Verificacao: `python3 docs/skills/ai-project-structure/evals/portao_t112.py`, `portao_t113.py`, `portao_t114.py` e `portao_t115.py`; `python3 docs/skills/ai-project-structure/evals/verify_repository.py`; `python3 docs/skills/ai-project-structure/scripts/validate_structure.py . --strict`. As URLs de `laravel.md` foram abertas com `curl` em 2026-12-04 (ver a evidencia da T-113).
- Resultado: portoes 10/10, 8/8, 7/7 e 6/6; verificador 95/95; `--strict` com 0 erros e 0 avisos. Falta o julgamento humano: leitura de `stack.md` por outra pessoa ou modelo, PR, tag e Release (T-116).

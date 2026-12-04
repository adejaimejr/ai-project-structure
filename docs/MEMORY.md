# MEMORY

Memoria persistente do projeto. Aqui ficam fatos consolidados que valem "a partir de agora, sempre" e que se acumulam ao longo do tempo.

## Diferenca Para Outros Arquivos

- `PROJECT_CONTEXT.md`: o que o projeto **e** (estrutural, raramente muda).
- `MEMORY.md`: o que o projeto **aprendeu** (acumula com o tempo).
- `SESSION.md`: o que **aconteceu** em data X (cronologico).
- `DECISIONS.md`: o que foi **decidido** formalmente.

Regra rapida: cronologico vai pro `SESSION.md`. Decisao formal vai pro `DECISIONS.md`. Fato persistente nao-decidido (preferencia, licao, ref externa) vai pro `MEMORY.md`. Estrutural permanente vai pro `PROJECT_CONTEXT.md`.

## Criterio De Promocao

Algo so sai de `SESSION.md` para `MEMORY.md` quando:

- e util para sessoes futuras (nao apenas para a sessao corrente);
- e reutilizavel (nao e detalhe especifico de uma tarefa pontual);
- ja esta consolidado (nao e hipotese ou impressao recente).

Em duvida, deixe em `SESSION.md`. Memoria curta e melhor que memoria errada.

## Sobrescrita Ativa

Fatos podem ficar obsoletos. Quando isso acontecer:

- marque o fato antigo como `~~texto~~ (substituido em AAAA-MM-DD)`;
- adicione o fato novo logo em seguida;
- nao apague o historico - registrar a mudanca ajuda a entender por que mudou.

Se um fato em `MEMORY.md` virar contexto estrutural permanente, promova para `PROJECT_CONTEXT.md` e remova daqui.

## Dados Sensiveis

Nao registre credenciais, tokens, dados pessoais ou informacoes confidenciais. Em duvida, escreva no menor nivel de detalhe util.

## Tipos De Memoria

### User

Quem e o usuario, suas preferencias, contexto e expertise.

Exemplo de entrada: "Usuario prefere portugues claro e respostas curtas."

### Feedback

Guidance de "faca/nao faca isso". Cada item: regra, motivo e quando aplicar.

Exemplo de entrada:

- **Regra:** nao usar mocks em testes de migracao.
- **Por que:** mocks passaram em Q4/2025 mas migracao quebrou em producao.
- **Quando aplicar:** qualquer teste que envolva schema do banco.

### Project

Fatos sobre o projeto descobertos na pratica que nao estao em `PROJECT_CONTEXT.md`.

Exemplo de entrada: "Build em CI exige Node 20.x; 22.x quebra a etapa de bundling."

### Reference

Pointers para sistemas externos.

Exemplo de entrada: "Issues do produto X sao trackeadas no Linear projeto INGEST."

### Armadilha

Tentativa que falhou e por que, para ninguem repetir. E a casa permanente do campo "Nao repetir" do modelo de "Passagem De Trabalho" do `AGENTS.md`, que fora daqui so sobrevive em `SESSION.md`. Diferenca para Feedback: Feedback e regra a seguir; Armadilha e caminho a nao tomar, mesmo sem regra geral.

Cada item: o que se tentou, o que aconteceu, por que nao serve e a data.

Exemplo de entrada:

- **Tentou:** rodar a migracao com `--parallel` para ganhar tempo.
- **Aconteceu:** duas tabelas ficaram com a chave estrangeira apontando para linhas inexistentes.
- **Por que nao serve:** a ordem das tabelas importa e o modo paralelo a ignora.
- **Data:** 2026-10-20.

## Registros

### User

- Perfis de loop, por intencao e ferramenta. Registrados em 2026-09-02 a pedido do usuario, para nao ter que digitar o comando na hora de chamar o `loop.sh`. Executar tem tres niveis, escolhidos conforme a dificuldade da tarefa:
  - Claude, planejar: `claude -p --permission-mode bypassPermissions --model fable --effort max`
  - Claude, executar: `claude -p --permission-mode bypassPermissions --model opus --effort high`
  - Claude, executar-dificil: `claude -p --permission-mode bypassPermissions --model opus --effort xhigh`
  - Claude, executar-muito-dificil: `claude -p --permission-mode bypassPermissions --model opus --effort max`
  - Codex, planejar: `codex exec -s workspace-write --skip-git-repo-check -m gpt-5.6-sol -c model_reasoning_effort="high"`
  - Codex, executar: `codex exec -s workspace-write --skip-git-repo-check -m gpt-5.6-terra -c model_reasoning_effort="high"`
  - Codex, executar-dificil: `codex exec -s workspace-write --skip-git-repo-check -m gpt-5.6-terra -c model_reasoning_effort="xhigh"`
  - Codex, executar-muito-dificil: `codex exec -s workspace-write --skip-git-repo-check -m gpt-5.6-terra -c model_reasoning_effort="max"`
  - Codex, consenso: `codex exec -s read-only --skip-git-repo-check -m gpt-5.6-terra -c model_reasoning_effort="high"`. Perfil somente-leitura para `consenso.py` (spec 0006); registrado em 2026-10-21 para T-083, com confirmacao do usuario.
  - Codex Sol, consenso: `codex exec -s read-only --skip-git-repo-check -m gpt-6.1-sol -c model_reasoning_effort="high"`. Segundo agente da bancada de T-083, escolhido pelo usuario em 2026-10-21 no lugar do `cursor-agent` (Grok), que estava sem tokens. Slug conferido em `~/.codex/models_cache.json` (codex-cli 0.163.0). Sol e caro: use em consenso quando o usuario pedir, nao como padrao.
  - Codex Luna, consenso: `codex exec -s danger-full-access --skip-git-repo-check -m gpt-6-luna -c model_reasoning_effort="high"`. E a segunda opiniao padrao do usuario desde 2026-10-21. Slug conferido em `~/.codex/models_cache.json` (codex-cli 0.163.0; o Luna vai ate `max`, sem `ultra`). O `danger-full-access` vale so nesta sandbox Cloudroom, onde o read-only nao roda (Armadilha), e por escolha do usuario; no Mac, use `-s read-only`.
  - Cloudroom, executar: `python3 <skill>/scripts/cloudroom_agente.py --provider claude-code --model claude-sonnet-5-5`. Perfil de loop so para thread do Cloudroom (skill 2.15.0, spec 0008): a rodada aparece como thread filha visivel. Use com `--projeto` igual a pasta da thread (DEC-004); `<skill>` e o caminho da skill instalada ou de `docs/skills/ai-project-structure`. Nao serve ao consenso. Registrado em 2026-10-21 (T-103), com Sonnet pelos papeis abaixo.
- **Papeis de modelo, pedido do usuario em 2026-10-21:** Sonnet faz o trabalho de execucao (subagente Cloudroom `--provider claude-code --model claude-sonnet-5-5`, ou loop); Opus, no chat, valida e coordena; segunda opiniao e do Codex `gpt-6-luna` (perfil acima). Vale para o planejamento e a execucao da spec 0008 e como padrao enquanto o usuario nao mudar.
  - Grok, planejar: `grok --always-approve -m grok-4.6 --effort xhigh -p`. O `xhigh` e o teto do Grok, e planejar merece o teto.
  - Grok, executar: `grok --always-approve -m grok-4.6 --effort high -p`
  - Grok, executar-dificil: `grok --always-approve -m grok-4.6 --effort xhigh -p`
  - Grok, executar-muito-dificil: `grok --always-approve -m grok-4.6 --effort xhigh -p`. **E o mesmo comando de `executar-dificil`, por decisao do usuario em 2026-09-02**: a escada do Grok termina em `xhigh` (a interface chama de "Extra High"; confirmado no menu e nas strings do binario, que so trazem `low`, `medium`, `high` e `xhigh`), e ficar sem opcao no degrau mais alto era pior que repetir o teto. Ao cair nesse degrau no Grok, **diga que ja e o teto da ferramenta** e ofereca outra se a tarefa parecer precisar de mais.
  - ~~O usuario ainda nao tem plano no Grok; ate ter, roda em credito.~~ (substituido em 2026-09-03)
  - **`cursor-agent` e o caminho que funciona para o Grok, e para quase tudo.** Instalado em `~/.local/bin/cursor-agent`, autenticado em 2026-09-03 com a conta do usuario. `--list-models` traz `cursor-grok-4.6-{low,medium,high,xhigh}`, mais Codex, GPT, Claude, Gemini, Kimi e GLM, todos por uma assinatura so. Duas coisas praticas: os degraus de esforco vem **no nome do modelo**, e nao em flag separada; e o formato encaixa no `loop.sh` sem mudar nada, porque `loop.sh:141` anexa o prompt como ultimo argumento e o `-p` do `cursor-agent` e booleano. Perfil de consenso (read-only por construcao): `cursor-agent -p --mode ask --force --model cursor-grok-4.6-xhigh`. Perfil de loop: `cursor-agent -p --force --model cursor-grok-4.6-high`. Modelos marcados `(NO ZDR)` na lista retem dados: olhe o rotulo antes de rodar em projeto de cliente.
  - **O `cursor-agent -p` pode terminar o trabalho e ficar preso em reconexao sem sair** (2026-09-05, T-077): o processo `node` morreu numa serie de `Connection lost, reconnecting`, o wrapper `cursor-agent` ficou vivo sem filho por quase duas horas, e o `loop.sh` esperou, porque nao tem timeout de agente. Sinais de que e isso, e nao trabalho lento: nenhum arquivo tocado ha muito tempo, `pgrep -P <pid do wrapper>` vazio, log parado em `Retry attempt N`. Saida: `kill -TERM` no wrapper; o loop ve exit 143 com arquivos alterados e deixa o portao decidir (T-077 fechou verde assim). O timeout no `loop.sh` virou T-084.
  - Tanto o `grok` quanto o `cursor-agent` **se atualizam sozinhos**. Em 2026-09-03 o `grok` foi de `1.0.5` para `1.0.13` no meio de um diagnostico, e por pouco a mudanca de comportamento nao foi atribuida a coisa errada. Antes de concluir que algo mudou, confira a versao.
  - O usuario assinou o Grok em 2026-09-03, **e mesmo assim a CLI continua tratando a conta como free tier**. Cinco tentativas de rodada real naquele dia, com login refeito e a CLI se atualizando de `1.0.5` para `1.0.13` no meio, todas recusadas com `You've reached your free Grok Build usage limit`. Prompt curto passa de vez em quando, prompt de trabalho nao, e a diferenca e o momento e nao o tamanho: e franquia pequena que repoe com o tempo. `grok models` responde autenticado, entao nao e login. ~~**Nao existe, ate hoje, nenhuma rodada completa do Grok neste projeto**; o que esta registrado sobre ele e a escada de esforco e o nome do modelo, nunca desfecho.~~ (substituido em 2026-09-04) **A primeira rodada de loop completa do Grok neste projeto foi em 2026-09-04, pelo `cursor-agent` com o perfil de loop `cursor-agent -p --force --model cursor-grok-4.6-high`: T-075 (primitivo de `consenso.py`, 242 linhas mais bateria e bump) verde na tentativa 1, em cerca de 8 minutos.** A CLI propria do `grok` continua sem rodada completa. O que decidiu a troca: o Codex `terra` tinha acabado de morrer na cota na mesma tarefa, e falha por cota nao e sinal de dificuldade, entao trocou-se a ferramenta e manteve-se o degrau base. Antes de contar com a CLI propria do Grok para qualquer coisa, confirme com o usuario se a assinatura passou a valer para o produto de CLI, que a mensagem chama de Grok Build.
  - opencode, planejar: `opencode run --auto -m deepseek/deepseek-v4-pro`
  - opencode, executar: `opencode run --auto -m deepseek/deepseek-v4-flash`
  - opencode, executar-dificil: `opencode run --auto -m deepseek/deepseek-v4-flash`. Mesmo modelo do degrau base, por decisao do usuario em 2026-09-03: o `flash` deu conta da mesma tarefa que o `pro` na validacao, entao subir de modelo cedo demais so encarece.
  - opencode, executar-muito-dificil: `opencode run --auto -m deepseek/deepseek-v4-pro`. O `pro` e o topo do DeepSeek no catalogo do opencode; ao cair nesse degrau, diga que ja e o teto e ofereca outra ferramenta.
  - No opencode a escada e **por modelo, nao por esforco**: o catalogo nao declara conjunto de variantes para os modelos DeepSeek, entao `--variant` pode ser inerte ali. A rodada de validacao do `pro` usou `--variant high`, mas o flag foi retirado dos perfis: nao houve como confirmar que ele muda alguma coisa, e flag que aparenta controle sem ter e pior que flag nenhuma.
  - Os dois modelos foram exercitados em 2026-09-02 no subprojeto `durakit`: portao verde na tentativa 1 nos dois, e os dois acertaram os casos que as regras determinam e a suite nao cobre.
  - Comportamento observado em 2026-09-03, projeto de conteudo: com a regra "nao apague o que falha" apenas no bloco do `AGENTS.md`, o `deepseek-v4-flash` apagou a frase que continha um link quebrado, duas vezes, para o portao passar. Com a mesma regra no prompt do `loop.sh`, passou a perguntar. Claude e Codex perguntaram nas duas versoes. Se um dia a regra sair do prompt, e esse o modelo que quebra primeiro.
  - **Atencao ao custo:** DeepSeek entra por chave de API, entao e cobranca por token de verdade, diferente de Claude e Codex. Precos do catalogo em 2026-09-02, por 1M de tokens: `flash` 0,14 de entrada e 0,28 de saida; `pro` 0,435 e 0,87.
  - Rotulo de interface nao e o valor da CLI. No Claude, "Extra" e `xhigh`. No Codex, o menu mostra Light, Medium, High, Extra High e Ultra, que sao `low`, `medium`, `high`, `xhigh` e `ultra`; o nivel `max` existe no catalogo e nao aparece nesse menu.
  - `ultra` do Codex nao e so mais esforco: o catalogo o descreve como "maximum reasoning with automatic task delegation", ou seja, ele abre subagentes, e a interface avisa que consome limite mais rapido. Por isso os perfis param em `max`: dentro de uma rodada de loop, com ate 3 tentativas e sem ninguem olhando, delegacao automatica multiplica consumo de plano sem aviso.
- Nome de modelo e nivel de esforco envelhecem rapido. Os acima foram conferidos em 2026-09-02: `claude --help` da os aliases (`fable`, `opus`, `sonnet`) e os niveis (`low, medium, high, xhigh, max`); `~/.codex/models_cache.json` da os modelos e os niveis por modelo (`sol` e `terra` vao ate `ultra`). Confira de novo antes de confiar.
- O usuario usa Claude e Codex por assinatura, e pretende assinar o Grok.
- **Custo, pedido do usuario em 2026-09-03:** Codex e GPT `sol` sao caros para teste; tres `codex exec` em `xhigh` em paralelo estouraram a cota do plano em uma hora ("You've hit your usage limit"). Para rodada de teste ou verificacao, usar `gpt-5.6-terra`; `sol` so quando o usuario pedir. Fallback da mesma familia quando o Codex cair: `cursor-agent -p --mode ask --force --model gpt-5.6-sol-high` (assinatura separada). O custo em dolar que as CLIs imprimem e preco de tabela da API e nao corresponde ao que ele paga.

### Feedback

- **Regra:** portao novo so entra depois de voce quebrar de proposito o que ele deveria pegar, e ver ele acusar. **E portao antigo tambem**: em 2026-09-03, 16 de 24 mutacoes passaram verde num verificador que estava em 44 de 44 ha dias, inclusive desligar seis checks inteiros do validador e esvaziar a bateria do loop para 0/0 (REVAL-4). Total dinamico nunca comparado com nada nao e cobertura. **Por que:** em 2026-09-03, cinco mutacoes temporarias derrubaram duas verificacoes que pareciam boas: contar linhas `[AVISO]` aceitava regressao compensada, e o `strip_fences` podia quebrar sem nenhuma das cinco fixtures acusar. Nas duas vezes, o portao estava verde e cego, e nenhuma leitura do codigo tinha mostrado isso. **Quando aplicar:** ao escrever ou revisar qualquer check, fixture ou eval. Reverta a mutacao de um backup proprio, nunca de `git checkout` (regra abaixo), e registre na evidencia o que cada mutacao produziu.
- **Regra:** para reverter mutacao temporaria em arquivo versionado com trabalho **nao commitado** por cima, guarde o original com `cp` antes e restaure dele. Nunca `git checkout <arquivo>`. **Por que:** em 2026-09-03 isso apagou a reescrita inteira do `verify_repository.py`, que estava pronta e nao commitada; `git checkout` restaura do index, nao do estado anterior a mutacao. **Quando aplicar:** sempre que a mutacao de teste cair em arquivo que voce esta editando na mesma sessao.
- **Regra:** check que procura texto ou versao em prosa exige que **toda** ocorrencia bata, nunca "existe uma certa". **Por que:** em 2026-09-04 o `terra` satisfez "SKILL.md declara versao 2.6.0 em prosa" escrevendo uma frase nova e deixou a linha velha em 2.5.1; o portao estava verde e o arquivo contradizia a si mesmo. **Quando aplicar:** todo check do verificador que casa regex em documentacao, e todo portao de tarefa de loop.
- **Regra:** tarefa cuja saida exige editar arquivo que o prompt do loop proibe (`AGENTS.md`, `SESSION.md`, `MEMORY.md`, `DECISIONS.md`, `CONSENSUS.md`, specs) nao vai para o loop: essa parte e do agente de chat, e o loop recebe so o resto. **Por que:** em 2026-09-04 a T-055 mandava copiar os modelos para `docs/CONSENSUS.md` e o `terra` editou o arquivo proibido porque a tarefa dizia para editar; a proibicao do prompt nao resiste a instrucao contraria na propria tarefa. **Quando aplicar:** ao montar ou refinar qualquer tarefa que vai para o `loop.sh`.
- **Regra:** portao de tarefa que casa texto por regex e testado contra um texto de exemplo escrito por voce **antes** da rodada. **Por que:** em 2026-09-04 dois bugs de regex no portao de T-062 (`.*` no titulo com `re.S`, titulo sem `re.I`) fizeram o texto certo do agente reprovar; ele gastou uma tentativa e renomeou dois headings para satisfazer a regex em vez do leitor. **Quando aplicar:** todo `portao_t0NN.py` que confere prosa ou heading.
- **Regra:** antes de mandar uma tarefa para o loop, rode o comando declarado em verifica; se ele ja sai 0, escreva um portao proprio que falhe hoje e aponte a tarefa para ele. **Por que:** em 2026-09-04 a T-065 apontava para `verify_repository.py`, que ja passava com 46 de 46; o loop teria fechado a tarefa verde com trabalho zero, e a evidencia seria real e vazia ao mesmo tempo. **Quando aplicar:** toda tarefa cujo portao e um verificador geral do repositorio, e nao um teste do trabalho pedido.
- **Regra:** tudo que a skill distribui ou testa (scripts, baterias, fixtures de agente falso, comandos de exemplo) roda em Linux, macOS e Windows (Git Bash): nada de `sed -i` (sintaxe BSD e GNU divergem), `perl`, `timeout(1)` ou `setsid` (nao existem no macOS); edicao de arquivo em fixture e por `python3 -c`, e processo com limite de tempo e bash puro (`kill -0`, `kill -TERM`, `wait`). **Por que:** em 2026-10-21 o fixture H1 de `test_loop.py` usava `sed -i ""` e quebrava no GNU sed da sandbox Linux (73/74 no verificador), o conserto por `perl` foi recusado pelo usuario ("tem que rodar no linux, mac e windows"). **Quando aplicar:** ao escrever ou revisar qualquer script, teste ou fixture da skill, inclusive o que subagente entrega.
- **Regra:** portao de bancada real (rodada com agente de verdade) exige evidencia de que o agente leu o repositorio, por exemplo ao menos um comando executado no log dele, e nunca so tamanho de saida. **Por que:** em 2026-10-21 o `portao_t083.py` passou 4/4 com uma recusa de 503 bytes ("nao consegui ler a copia") e uma posicao escrita sem nenhum `exec`, porque o piso era 500 bytes; o sandbox read-only do Codex nao rodava no container e nada no portao via isso. **Quando aplicar:** todo portao que valida saida de modelo real (consenso, bancada, eval com agente), antes de declarar a rodada valida.
- **Regra:** nunca usar o caractere travessao (em dash, U+2014) em textos do projeto ou da skill; usar dois-pontos, ponto-e-virgula, virgula, parenteses ou hifen simples. **Por que:** pedido explicito do usuario em 2026-08-20; o validador da skill acusa ocorrencias como erro. **Quando aplicar:** qualquer texto escrito neste repositorio e nos templates que a skill gera.

### Project

- Ponte so existe para ferramenta que nao le `AGENTS.md` sozinha. Verificado em 2026-09-03 contando referencias dentro dos proprios binarios: Grok cita `AGENTS.md` 46 vezes e opencode 29, e nenhum dos dois procura `GROK.md` ou `OPENCODE.md`. Codex tambem le `AGENTS.md` direto, que e o padrao Agent Skills. Sobram Claude Code, que entra por `CLAUDE.md`, e Gemini CLI, por `GEMINI.md`. Criar ponte para as outras seria arquivo morto. Como bonus, Grok e opencode tambem olham `CLAUDE.md` por compatibilidade, e a nossa ponte so aponta para o `AGENTS.md`, entao isso ajuda.
- A skill fechou a versao 2.3.0 em 2026-09-02, com o modulo de loop: a estrutura passou a executar tarefa verificavel, nao so descreve-la. Publicada no GitHub e instalada nos tres destinos globais.
- Gemini CLI nao roda nesta maquina: a conta cai em `IneligibleTierError`, com o free tier do Gemini Code Assist descontinuado para este cliente, que foi mandado migrar para Antigravity. Nao e defeito do modulo de loop, e nao adianta reinvestigar sem mudar de conta.
- A evidencia de uma tarefa fechada pelo loop vale exatamente o que o portao dela vale. Numa bancada com tres ferramentas, duas fecharam tarefa com bug numa regra de borda que a suite nao cobria, e a evidencia estava correta. O argumento completo esta em `references/loop.md`, secao "A Evidencia Vale O Que O Portao Vale"; antes de declarar `(verifica:)` numa tarefa, pergunte se aquele comando falharia caso o trabalho saisse errado.

- Check novo que e AVISO nao separa fixture pelo exit code. O padrao de fixture do repositorio (par `valido`/`invalido` com exit code esperado no `FIXTURES`) so funciona porque os checks da 2.2.0 eram ERRO. Ao adicionar check de nivel AVISO, o par precisa rodar em `--strict` **e** conferir quais avisos sairam, por motivo e por entrada, nao so quantos. Contar linhas `[AVISO]` nao basta: aceita regressao compensada, em que um aviso certo some e outro errado aparece. Achado `0005-A1` em `docs/CONSENSUS.md`, revalidado pelo Codex na rodada 2; decisao de 2026-09-03 em `docs/DECISIONS.md`; implementado na 2.5.0, com identificador estavel por diagnostico e a flag `--codigos` (`NIVEL|CODIGO|ARQUIVO|SUJEITO`) como contrato do portao.
- Check que procura um caractere proibido tem de escrever esse caractere escapado no proprio codigo. O `verify_repository.py` foi escrito com o travessao literal na comparacao e se acusou na primeira execucao (2026-09-02). Use `"\u2014"`, como o `validate_structure.py` ja fazia.
- O `install.sh` da skill nao distribui tudo o que existe na fonte canonica: `evals/`, `install.sh`, `README.md` e `CHANGELOG.md` ficam apenas em `docs/skills/ai-project-structure/` e nao aparecem em `~/.claude/skills/`, `~/.agents/skills/` nem `~/.gemini/skills/` (verificado por `diff -rq` em 2026-09-02). Ferramenta que deve ficar restrita ao repositorio vai em `evals/`; o que vai em `scripts/` chega na maquina de todo usuario.

### Reference

- specsfy (inspiracao da v2 da skill): github.com/promovaweb/specsfy. Metodologia SDD pt-BR; analisada em 2026-08-20; o que importamos e o que descartamos esta em `docs/DECISIONS.md` e no CHANGELOG da skill.
- ai-memory (akitaonrails): github.com/akitaonrails/ai-memory. Memoria de longo prazo para CLIs de agente: binario Rust com servidor MCP/HTTP, hooks de ciclo de vida em mais de vinte harnesses, wiki Markdown propria fora do repo e indice SQLite FTS5; zero LLM e dado local por padrao. Analisado em 2026-10-20: camada complementar, nao mesclar (decisao em `docs/DECISIONS.md`); ideias importadas em T-087 a T-091. Precedencia que ele declara: usuario, rules file do repo, memoria dele, perfil cross-project; nunca edita `AGENTS.md` e nao duplica registro de decisao mantido no repo. Se um dia alguem instalar ao lado da estrutura: `ai-memory install-instructions --target AGENTS.md` (o auto-detect dele escreve em `CLAUDE.md` quando existe, o que fere "Arquivos-Ponte Sao Imutaveis"); o bloco dele fica entre `<!-- ai-memory:start -->` e `<!-- ai-memory:end -->`, fora dos nossos marcadores; regras, decisoes e tarefas seguem em `AGENTS.md`, `DECISIONS.md` e `TASKS.md`; nao exportar o `wikisync` dele para dentro de `docs/`.


### Armadilha

- **Tentou:** portoes de bump (T-082, T-109, T-110) que conferem "a secao mais recente do CHANGELOG da skill", em 2026-10-21.
- **Aconteceu:** cada bump seguinte envelhecia o portao da tarefa anterior: T-082 caiu para 7/8 depois da 2.13.0, T-109 e T-110 cairiam depois da 2.14.1 e da 2.15.0, sem defeito nenhum no produto.
- **Por que nao serve:** portao de tarefa fechada que fica vermelho sozinho ensina a ignorar vermelho.
- **Data:** 2026-10-21. Desfecho: T-109 e T-110 passaram a procurar a secao da propria versao (`## 2.14.0 - `, `## 2.14.1 - `). Portao novo de bump olha a secao da versao dele, nunca a mais recente.
- **Tentou:** confiar que o frontmatter do `SKILL.md` estava valido porque o Claude Code carregava a skill e os portoes passavam, ate a 2.14.0 (2026-10-21).
- **Aconteceu:** a T-108 pos no `description` a frase "camada GitHub do repositorio: comunidade"; o ": " num valor YAML sem aspas e invalido, e a 2.14.0 foi publicada assim. Nenhum portao fazia parse do frontmatter, e o Claude Code e tolerante. O `description` tambem passava do teto de 1024 do padrao Agent Skills desde a 2.13.0.
- **Por que nao serve:** "a ferramenta carregou" nao prova YAML valido, e Codex e Gemini podem usar parser estrito. Texto em prosa com dois-pontos e natural em pt-BR, entao o erro volta.
- **Data:** 2026-10-21. Desfecho: 2.14.1 com o texto sem ": " e a etapa `verificar_frontmatter` no verificador, que reprova o `SKILL.md` da 2.14.0. Ao editar o frontmatter, rode `yaml.safe_load` ou o verificador.
- **Tentou:** deixar o subagente Sonnet da T-109 rodar sozinho os portoes demorados (o verificador instala a skill nos tres destinos e leva minutos), em 2026-10-21.
- **Aconteceu:** ele mandou os portoes para segundo plano e encerrou o turno com "aguardo o resultado", sem saida nenhuma; a thread ficou ociosa e poderia acordar sozinha quando o segundo plano terminasse, mexendo nos arquivos durante o commit.
- **Por que nao serve:** o retorno de um subagente e o relatorio que o coordenador revisa; sem a saida do portao, nao ha o que revisar.
- **Data:** 2026-10-21. Desfecho: o coordenador rodou os portoes, conferiu 6/6 e parou a thread com `room-cli thread stop` antes do commit. Na mensagem de delegacao, peca os portoes em primeiro plano.
- **Tentou:** publicar a Release 2.13.0 pelo `release.yml` empurrando a tag `v2.13.0` em `a480ed0`, e depois disparar o workflow e criar o ruleset de `main` pelo token `gh` desta sandbox Cloudroom, em 2026-10-21.
- **Aconteceu:** a tag nao disparou nada, porque push de tag roda o workflow que existe no commit tagueado, e `a480ed0` e anterior ao `release.yml`. O `gh workflow run` e o `POST .../rulesets` deram HTTP 403: o token tem contents e pull requests, mas nao Actions: write nem Administration.
- **Por que nao serve:** tag em commit anterior ao workflow nunca o dispara; para publicar versao antiga existe o `workflow_dispatch` com entrada `tag`. Configuracao de repositorio e dispatch dependem do usuario conceder permissao ou agir pela UI.
- **Data:** 2026-10-21. Desfecho: o usuario concedeu as duas permissoes e T-094 e T-097 fecharam. O primeiro dispatch revelou outro defeito: `runner.temp` no `env` do job faz o GitHub recusar o workflow inteiro (HTTP 422), e rodar localmente o script de cada passo nao avalia as expressoes `${{ }}`. Workflow novo ou alterado passa por `actionlint` antes do merge; simulacao local dos passos nao substitui.
- **Tentou:** rodar a bancada real do consenso (T-083) nesta sandbox Cloudroom com os perfis somente-leitura do Codex (`codex exec -s read-only`), em 2026-10-21.
- **Aconteceu:** o sandbox read-only do Codex usa bubblewrap, que falha no container (`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`); o Sol recusou por nao conseguir ler a copia e o terra opinou sem executar nenhum comando. O portao de T-083 passou mesmo assim, por 3 bytes acima do piso de 500, e foi endurecido para exigir ao menos um `exec` no stderr de cada participante.
- **Por que nao serve:** parecer sem leitura do repositorio nao e segunda opiniao, e um piso de bytes nao distingue recusa de posicao. Neste container so `codex exec -s danger-full-access` executa comandos; a copia isolada e temporaria torna a escrita inofensiva, mas trocar o modo e decisao do usuario, nao do agente.
- **Data:** 2026-10-21. Desfecho: com autorizacao do usuario, a rodada foi refeita em `-s danger-full-access` e funcionou (6 e 15 comandos executados); os dois participantes cairam na varredura de segredo por falso positivo, porque o log do Codex (stderr) lista o codigo de `consenso.py` e a regex de chave PEM casa consigo mesma. Agente que le `consenso.py` ou `validate_structure.py` na copia vai disparar a varredura: e o fluxo da DEC-010 (conferir, mover a mao, `retomar`), nao defeito.
- **Tentou:** confiar que o PATH saneado do teste I2 do adaptador Cloudroom ("sem room-cli") escondia o `room-cli` real, e rodar o verificador varias vezes nesta sandbox, em 2026-12-04.
- **Aconteceu:** o `BASH_ENV` da sandbox (`/run/cloudroom/agent/bash-env.sh`) reinsere `/usr/local/bin` no PATH de todo `bash` nao interativo, entao o `loop.sh` achou o `room-cli` real e abriu uma thread paga ("loop T-019") a cada rodada da bateria; o teste I2 saia 0 em vez de 1, e o verificador reprovava a bateria sem explicar a causa no texto do check.
- **Por que nao serve:** sanear `PATH` so no `env` do `subprocess` nao basta quando um subprocesso `bash` recarrega o ambiente por `BASH_ENV`. O sinal foi mensagem "Child thread completed" que ninguem tinha pedido.
- **Data:** 2026-12-04. Desfecho: `evals/test_cloudroom_agente.py` remove `BASH_ENV` e `ENV` do ambiente no topo; 56/56 sem abrir filho. Teste que precisa esconder um binario pago deve conferir tambem o que o `bash` filho enxerga (`command -v`).

# Analise De Stack

Decisao de stack, conduzida pelo agente **junto com o usuario**. No scaffold ela nao e opcional: a pergunta 6 da entrevista e este passo, e o projeto so sai dele com uma decisao registrada (inclusive "nenhum framework") ou com a pendencia aberta em `docs/TASKS.md`. Em projeto existente, entra quando o usuario pede ("analisa a stack", "qual stack usar", "vale usar Laravel aqui?"). **O agente nunca decide sozinho**: "Avançar" ou silencio adiam a decisao e viram pendencia, nunca autorizam o agente a escolher.

O objetivo nao e vender framework. E o usuario sair com uma decisao registrada, uma stack que traz pronto o que o projeto precisa, e **um comando de teste real** que prova que nada quebrou. Framework nao resolve isso sozinho: quem protege o projeto de quebrar e de falha de seguranca e o conjunto de stack, testes que rodam e regras que o agente segue. Nunca prometa o contrario.

## Frameworks Suportados

Liste o diretorio `references/frameworks/`. Cada arquivo `.md` ali, fora `README.md`, e um framework com roteiro proprio (links oficiais, regra de versao, recursos nativos, linhas para `STACK.md` e `QUALITY.md`). Hoje: `laravel.md`, com duas variantes: Laravel Rust (prioridade) e Laravel Go.

Para adicionar outro framework: arquivo novo naquela pasta com as oito secoes de `frameworks/README.md`, e mais nada. Este roteiro nao muda.

Stack sem arquivo em `frameworks/` segue o **caminho generico**: o agente preenche `docs/STACK.md` com os links oficiais que o proprio usuario indicar ou que o agente achar e abrir, e `docs/QUALITY.md` com os comandos reais. Nao inventa link nem comando.

## Passo 1: Veja O Que Ja Se Sabe

Leia `docs/PROJECT_CONTEXT.md`, `docs/STACK.md` (se existir) e `docs/QUALITY.md`, e o codigo existente. Regra de ouro da entrevista: o que ja esta respondido nesses arquivos ou no pedido do usuario nao se pergunta de novo.

## Passo 2: Pergunte O Que Falta

Regra "Nunca Inferir" do `AGENTS.md`: faltou contexto, pergunte; resposta adiada fica como pendencia e nunca autoriza inferir. Perguntas numeradas, com opcoes numeradas e resposta livre:

```text
**1. Que tipo de projeto e?**
   1. App web (paginas, painel, area logada)
   2. API para outros sistemas ou para um app mobile ou desktop
   3. CLI, biblioteca, site de documentacao ou script
   4. Escrever outra resposta

**2. Quais clientes vao usar?** (pode marcar mais de um)
   1. So web (navegador)
   2. Mobile (Android, iOS)
   3. Desktop (Windows, macOS, Linux)

**3. Se ha telas, que frontend a equipe prefere?**
   1. React
   2. Vue
   3. Svelte
   4. Sem preferencia, ou nao ha telas

**4. Quem vai manter o codigo, e que linguagens essa pessoa ou equipe domina?**
   1. Escrever a resposta

**5. Onde vai rodar (hospedagem) e qual o custo aceitavel?**
   1. Ja tenho hospedagem: escrever qual
   2. Ainda nao decidi
   3. Escrever outra resposta

**6. Ja existe codigo?**
   1. Nao, projeto novo
   2. Sim: escrever a stack atual e se ela esta dando problema

**7. Ha requisito de desempenho em numero, ou de robustez?** (requisicoes por segundo, tempo de resposta, volume de dados, tolerancia a falha)
   1. Nao, o normal de uma aplicacao web
   2. Sim: escrever os numeros ou o requisito

**8. O projeto guarda ou processa dado sensivel?** (login, dados pessoais, pagamento, saude)
   1. Nao
   2. Sim: escrever quais
```

O que o pedido inicial ou os arquivos de `docs/` ja respondem nao se pergunta de novo. "Ainda nao decidi" e "Avançar" nao autorizam o agente a decidir pelo usuario: viram pendencia em `docs/TASKS.md` (ou "Aguardando Usuario", se travar a analise) e a analise segue so no que da.

## Passo 3: Decida Em Quatro Degraus, Nesta Ordem

Agente e usuario chegam juntos a cada degrau; o agente recomenda e o usuario decide. Cada degrau registrado conta como decisao.

1. **Usar framework ou nao?** Projeto que e CLI, biblioteca, docs ou script: a recomendacao e **"nenhum framework"**, dita ao usuario em uma frase, e a analise segue so para o passo 6 (comando de teste real e decisao registrada), com a stack que o usuario ja usa. "Nenhum framework" e decisao valida e registrada, nao ausencia de decisao. App web, API ou app com backend: o candidato e framework; siga.
2. **Qual framework?** Liste `references/frameworks/`. Com um so arquivo (hoje, `laravel.md`), diga ao usuario que ha um framework suportado e siga; com mais de um, compare pelos criterios do passo 4. Stack que o usuario ja usa ou quer e sem arquivo ali: caminho generico (ver acima).
3. **Qual variante ou linguagem?** O arquivo do framework traz a secao "Escolha Entre Variantes". Para Laravel, a recomendacao inicial e **Laravel Rust**; **Laravel Go** entra quando os criterios daquela secao apontam para ele.
4. **Ou nenhum framework**, em qualquer degrau, se o usuario preferir. Registre.

- **Projeto existente com outra stack:** avalie com honestidade se migrar compensa. **Padrao: nao migrar.** O caminho padrao e adicionar testes, `docs/QUALITY.md` com comando real e as regras do bloco core. Recomende migrar so se o usuario trouxer um problema que a stack atual nao resolve e o custo da migracao couber; diga o custo.

## Passo 4: Avalie Com Criterios Explicitos

Mostre ao usuario a avaliacao do candidato contra estes criterios, cada um com a fonte (link oficial aberto na hora, nunca memoria):

1. O que a stack ja entrega pronto para o que o projeto precisa (autenticacao, autorizacao, validacao, banco e migrations, filas, e-mail, notificacoes, agendamento, testes). Quanto mais vem pronto e padronizado, menos o agente cria do zero.
2. Maturidade do ecossistema: tempo de uso, pacotes, comunidade, quanto material existe.
3. Defaults de seguranca: protecao de formulario, hash de senha, criptografia, validacao de entrada e autorizacao vem ligados ou o agente precisa lembrar de ligar.
4. Facilidade de teste automatizado: ferramenta de teste oficial, banco de teste, como fingir e-mail e filas.
5. Quanto os modelos de IA conhecem a stack, e se ela entrega guias ou skills oficiais para agentes.
6. Custo de hospedagem e de operar, comparado com o que o usuario disse na pergunta 3.

Para o candidato, o arquivo do framework em `references/frameworks/` diz onde achar cada fonte. Para Laravel, abra `references/frameworks/laravel.md`: ele cobre Rust e Go, a secao "Escolha Entre Variantes" pesa clientes do projeto (so web, mobile, desktop), frontend, robustez, desempenho, quem mantem, hospedagem e velocidade de build (esta de menor peso), e a secao "Ecossistema" mostra o que cerca cada variante (Inertia, Vite, tempo real, Laravel Cloud, starters, apps cliente).

Antes de afirmar qualquer coisa sobre versao, estado ou recurso, confira nos links oficiais do arquivo do framework e diga a data da conferencia.

## Passo 5: Recomende E Deixe O Usuario Decidir

Apresente, curto:

- **Recomendacao:** a stack, a variante e o porque, ligado as respostas do usuario e aos criterios do passo 4. Para app web, API ou app com backend, a recomendacao inicial e Laravel Rust, a menos que os criterios apontem para Go.
- **Alternativas:** so quando o caso claramente pede outra coisa (por exemplo: equipe que domina so Python pede Django; app que e essencialmente front-end pede Next.js; equipe Ruby pede Rails; para Laravel, a outra variante quando os criterios apontam), em **uma linha** cada, com o motivo. Sem lista de comparacao quando nada aponta para outra.
- **O que a escolha nao resolve:** teste, revisao e comando de verificacao continuam sendo trabalho do projeto (passo 6).

A decisao e do usuario. Sem resposta, nada e registrado como decidido: fica como pendencia em `docs/TASKS.md`.

## Passo 6: Registre Sempre, Seja Qual For A Stack

Mesmo quando a resposta foi "nenhum framework", "nao migrar" ou "ficar como esta":

1. **`docs/DECISIONS.md`:** entrada com o resultado de cada degrau do passo 3 (usar framework ou nao, qual framework, qual variante, ou "nenhum framework"; ou a decisao de nao mudar), o motivo, as alternativas vistas e a data. Degrau sem resposta do usuario nao entra como decidido: vira tarefa em `docs/TASKS.md`. Se `DECISIONS.md` nao existir, e arquivo do nucleo: crie do template.
2. **`docs/STACK.md`:** preencha tecnologias, versoes **instaladas** (lidas do arquivo de dependencias, nao de memoria) e links oficiais. Se nao existir, crie de `assets/docs/STACK.md`.
3. **`docs/QUALITY.md`, secao "Testes E Validacao":** **um comando real de teste**, que o agente roda antes de dizer que terminou. Projeto novo sem teste ainda: o comando e o do framework escolhido (linhas sugeridas no arquivo do framework) e a primeira tarefa e fazer ele rodar. Projeto existente sem teste: a primeira tarefa e escrever o primeiro teste e o comando que o roda. **Comando inventado nao vale:** rode-o uma vez e registre o que saiu. Se nao for possivel rodar agora, diga isso e deixe tarefa.
4. **`docs/TASKS.md`:** pendencias da decisao (degrau adiado) e tarefas do que vem a seguir, cada uma com `(verifica: <comando>)` quando ja se sabe o comando que prova o resultado, para o usuario nao depender de memoria nem de fe. Tarefa de seguranca entra como tarefa (por exemplo, auditoria de dependencias com o comando do framework), nao como promessa.
5. **`docs/SESSION.md`:** entrada da sessao, como sempre.

Regras que o registro carrega para o trabalho que vem depois (detalhes no arquivo do framework):

- **Teste verde nao basta.** Toda tarefa de feature prova o caminho real: sem atalho de login de teste (`ActingAs` ou `acting_as`) como unica prova de autenticacao, ao menos um teste ou verificacao exercita o login ou o guard real. Escreva isso nas tarefas com `(verifica: ...)`.
- **Ler antes de escrever.** O agente le a documentacao da versao instalada (pasta `docs/` do pacote, pelo script `docs-path` das skills do esqueleto, ou a tag do GitHub) antes de escrever codigo, nao depois do erro.
- **Cliente mobile ou desktop.** Se o projeto tem esse cliente, avise ao usuario que o framework escolhido pode nao trazer token de API pronto; o arquivo do framework diz o que fazer. Guard de token so com a lacuna explicada, o sim do usuario, registro em `docs/DECISIONS.md`, testes de seguranca e revisao por outro modelo.

Fechar a analise sem `docs/QUALITY.md` com comando real e sem tarefas com `(verifica: ...)` e deixar o usuario com o mesmo medo de mexer num ponto e quebrar outro: nao feche.

## O Que A Analise Nunca Faz

- Escolher stack por inferencia, ou porque e a que o agente prefere, e tomar a decisao sozinho quando o usuario adiou: "Avançar" vira pendencia.
- Forcar Laravel (ou qualquer framework) em projeto que nao e app web, API ou app com backend, nem migrar projeto existente sem pedido e custo dito.
- Instalar framework, dependencia ou ferramenta de agente sem o sim do usuario no que vai instalar.
- Copiar documentacao de framework para o projeto: aponta o link, que envelhece menos que a copia.
- Registrar numero de versao, estado ou prazo do framework de memoria: le nos links, na hora, e diz a data.

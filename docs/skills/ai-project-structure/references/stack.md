# Analise De Stack

Fluxo opcional: o agente conversa com o usuario e analisa qual stack faz sentido para o projeto. **Nunca entra por conta propria.** Entra quando o usuario responde "sim" na pergunta 6 da entrevista do scaffold, ou quando pede depois, em projeto existente ("analisa a stack", "qual stack usar", "vale usar Laravel aqui?"). "Avançar" ou silencio na pergunta 6 nao ativam.

O objetivo nao e vender framework. E o usuario sair com uma decisao registrada, uma stack que traz pronto o que o projeto precisa, e **um comando de teste real** que prova que nada quebrou. Framework nao resolve isso sozinho: quem protege o projeto de quebrar e de falha de seguranca e o conjunto de stack, testes que rodam e regras que o agente segue. Nunca prometa o contrario.

## Frameworks Suportados

Liste o diretorio `references/frameworks/`. Cada arquivo `.md` ali, fora `README.md`, e um framework com roteiro proprio (links oficiais, regra de versao, recursos nativos, linhas para `STACK.md` e `QUALITY.md`). Hoje: `laravel.md`.

Para adicionar outro framework: arquivo novo naquela pasta com as sete secoes de `frameworks/README.md`, e mais nada. Este roteiro nao muda.

Stack sem arquivo em `frameworks/` segue o **caminho generico**: o agente preenche `docs/STACK.md` com os links oficiais que o proprio usuario indicar ou que o agente achar e abrir, e `docs/QUALITY.md` com os comandos reais. Nao inventa link nem comando.

## Passo 1: Veja O Que Ja Se Sabe

Leia `docs/PROJECT_CONTEXT.md`, `docs/STACK.md` (se existir) e `docs/QUALITY.md`, e o codigo existente. Regra de ouro da entrevista: o que ja esta respondido nesses arquivos ou no pedido do usuario nao se pergunta de novo.

## Passo 2: Pergunte O Que Falta

Regra "Nunca Inferir" do `AGENTS.md`: faltou contexto, pergunte; resposta adiada fica como pendencia e nunca autoriza inferir. Perguntas numeradas, com opcoes numeradas e resposta livre:

```text
**1. Que tipo de projeto e?**
   1. App web (paginas, painel, area logada)
   2. API para outros sistemas ou para um app mobile
   3. CLI, biblioteca, site de documentacao ou script
   4. Escrever outra resposta

**2. Quem vai manter o codigo, e que linguagens essa pessoa ou equipe domina?**
   1. Escrever a resposta

**3. Onde vai rodar (hospedagem) e qual o custo aceitavel?**
   1. Ja tenho hospedagem: escrever qual
   2. Ainda nao decidi
   3. Escrever outra resposta

**4. Ja existe codigo?**
   1. Nao, projeto novo
   2. Sim: escrever a stack atual e se ela esta dando problema

**5. Ha requisito de desempenho em numero?** (requisicoes por segundo, tempo de resposta, volume de dados)
   1. Nao, o normal de uma aplicacao web
   2. Sim: escrever os numeros

**6. O projeto guarda ou processa dado sensivel?** (login, dados pessoais, pagamento, saude)
   1. Nao
   2. Sim: escrever quais
```

"Ainda nao decidi" e "Avançar" nao autorizam o agente a decidir pelo usuario: viram pendencia em `docs/TASKS.md` (ou "Aguardando Usuario", se travar a analise) e a analise segue so no que da.

## Passo 3: Triagem Por Tipo

- **App web ou API (respostas 1 e 2 da pergunta 1):** Laravel e o candidato principal. Siga para o passo 4.
- **CLI, biblioteca, docs ou script:** Laravel recebe **"nao se aplica"**, dito ao usuario em uma frase. A analise termina aqui para framework web; siga so para o passo 6 (comando de teste real e decisao registrada), com a stack que o usuario ja usa.
- **Projeto existente com outra stack:** avalie com honestidade se migrar compensa. **Padrao: nao migrar.** O caminho padrao e adicionar testes, `docs/QUALITY.md` com comando real e as regras do bloco core. Recomende migrar so se o usuario trouxer um problema que a stack atual nao resolve e o custo da migracao couber; diga o custo.

## Passo 4: Avalie Com Criterios Explicitos

Mostre ao usuario a avaliacao do candidato principal contra estes criterios, cada um com a fonte (link oficial aberto na hora, nunca memoria):

1. O que a stack ja entrega pronto para o que o projeto precisa (autenticacao, autorizacao, validacao, banco e migrations, filas, e-mail, notificacoes, agendamento, testes). Quanto mais vem pronto e padronizado, menos o agente cria do zero.
2. Maturidade do ecossistema: tempo de uso, pacotes, comunidade, quanto material existe.
3. Defaults de seguranca: protecao de formulario, hash de senha, criptografia, validacao de entrada e autorizacao vem ligados ou o agente precisa lembrar de ligar.
4. Facilidade de teste automatizado: ferramenta de teste oficial, banco de teste, como fingir e-mail e filas.
5. Quanto os modelos de IA conhecem a stack, e se ela entrega guias ou skills oficiais para agentes.
6. Custo de hospedagem e de operar, comparado com o que o usuario disse na pergunta 3.

Para o candidato principal, o arquivo do framework em `references/frameworks/` diz onde achar cada fonte. Para Laravel, abra `references/frameworks/laravel.md`: ele cobre PHP, Go e Rust e a secao "Escolha Entre Variantes" decide qual variante recomendar.

Antes de afirmar qualquer coisa sobre versao, estado ou recurso, confira nos links oficiais do arquivo do framework e diga a data da conferencia.

## Passo 5: Recomende E Deixe O Usuario Decidir

Apresente, curto:

- **Recomendacao:** a stack, a variante e o porque, ligado as respostas do usuario e aos criterios do passo 4.
- **Alternativas:** so quando o caso claramente pede outra coisa (por exemplo: equipe que domina so Python pede Django; app que e essencialmente front-end pede Next.js; equipe Ruby pede Rails), em **uma linha** cada, com o motivo. Sem lista de comparacao quando nada aponta para outra.
- **O que a escolha nao resolve:** teste, revisao e comando de verificacao continuam sendo trabalho do projeto (passo 6).

A decisao e do usuario. Sem resposta, nada e registrado como decidido: fica como pendencia.

## Passo 6: Registre Sempre, Seja Qual For A Stack

Mesmo quando a resposta foi "nao se aplica", "nao migrar" ou "ficar como esta":

1. **`docs/DECISIONS.md`:** entrada com a stack escolhida (ou a decisao de nao mudar), o motivo, as alternativas vistas e a data. Se `DECISIONS.md` nao existir, e arquivo do nucleo: crie do template.
2. **`docs/STACK.md`:** preencha tecnologias, versoes **instaladas** (lidas do arquivo de dependencias, nao de memoria) e links oficiais. Se nao existir, crie de `assets/docs/STACK.md`.
3. **`docs/QUALITY.md`, secao "Testes E Validacao":** **um comando real de teste**, que o agente roda antes de dizer que terminou. Projeto novo sem teste ainda: o comando e o do framework escolhido (linhas sugeridas no arquivo do framework) e a primeira tarefa e fazer ele rodar. Projeto existente sem teste: a primeira tarefa e escrever o primeiro teste e o comando que o roda. **Comando inventado nao vale:** rode-o uma vez e registre o que saiu. Se nao for possivel rodar agora, diga isso e deixe tarefa.
4. **`docs/TASKS.md`:** tarefas do que vem a seguir, cada uma com `(verifica: <comando>)` quando ja se sabe o comando que prova o resultado, para o usuario nao depender de memoria nem de fe. Tarefa de seguranca entra como tarefa (por exemplo, auditoria de dependencias com o comando do framework), nao como promessa.
5. **`docs/SESSION.md`:** entrada da sessao, como sempre.

Fechar a analise sem `docs/QUALITY.md` com comando real e sem tarefas com `(verifica: ...)` e deixar o usuario com o mesmo medo de mexer num ponto e quebrar outro: nao feche.

## O Que A Analise Nunca Faz

- Escolher stack por inferencia, ou porque e a que o agente prefere.
- Forcar Laravel (ou qualquer framework) em projeto que nao e app web, nem migrar projeto existente sem pedido e custo dito.
- Instalar framework, dependencia ou ferramenta de agente sem o sim do usuario no que vai instalar.
- Copiar documentacao de framework para o projeto: aponta o link, que envelhece menos que a copia.
- Registrar numero de versao, estado ou prazo do framework de memoria: le nos links, na hora, e diz a data.

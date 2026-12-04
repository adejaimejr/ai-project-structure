# Frameworks Suportados

Cada arquivo desta pasta, fora este README, e a referencia de **um framework** que a analise de stack (`../stack.md`) sabe recomendar e depois conduzir. Hoje existe um so: `laravel.md` (variantes Rust e Go).

Esta pasta e a lista de frameworks suportados: o agente le o diretorio para saber quais existem. Stack sem arquivo aqui continua valendo, pelo caminho generico de `../stack.md` (links oficiais em `docs/STACK.md`, comandos em `docs/QUALITY.md`).

## Como Adicionar Um Framework

1. Crie `references/frameworks/<nome>.md`, em minusculas, sem acento.
2. Use exatamente as oito secoes abaixo (`##`), na mesma ordem e com os mesmos titulos; subsecoes `###` dentro delas sao livres. Secao sem conteudo escreve "Nao se aplica." e diz por que.
3. So links oficiais e instrucoes. Nao copie documentacao do framework: doc copiada envelhece. Nao fixe numero de versao: a regra e o agente conferir nos links.
4. Todo link foi aberto antes de entrar (status 200, ou redirect para a pagina certa). Se a URL oficial de algo nao for achada, deixe de fora; nunca invente.
5. Sem acento e sem o caractere travessao (U+2014), como os demais arquivos da skill.
6. Rode `python3 evals/verify_repository.py`: a etapa de frameworks confere o formato.

## As Oito Secoes

1. `## Quando Serve`: para que tipo de projeto o framework e candidato e quando a resposta e "nao se aplica".
2. `## Links Oficiais`: documentacao, notas de versao, politica de suporte e versoes, avisos de seguranca, repositorios, guia de atualizacao.
3. `## Regra De Versao`: como o agente descobre a versao instalada (arquivo do projeto) e a versao atual (links acima) antes de instalar, atualizar ou responder sobre API.
4. `## Recursos Nativos`: o que o framework ja entrega e o agente reaproveita em vez de criar, cada um com a pagina oficial.
5. `## Guias E Skills Oficiais`: guias, skills e servidores MCP que o proprio framework entrega, e quem manda em que quando convivem com `AGENTS.md`.
6. `## Linhas Para STACK.md E QUALITY.md`: o que copiar para `docs/STACK.md` e `docs/QUALITY.md` (testes, lint ou formato, analise estatica, auditoria de dependencias), sem fixar versoes.
7. `## Escolha Entre Variantes`: quando o framework tem mais de uma variante (por exemplo, mais de uma linguagem), qual e a recomendacao inicial e o que pesa na escolha. Sem variantes: "Nao se aplica."
8. `## Ecossistema`: o que cerca o framework e ajuda a escolher e a trabalhar (frontend e build, tempo real, hospedagem, esqueletos e starter kits oficiais, apps cliente, e avisos como o do token de API para app mobile ou desktop). So pagina oficial aberta; sem URL oficial, o item fica de fora.

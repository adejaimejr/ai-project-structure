#!/usr/bin/env python3
"""Portao da T-112 (spec 0009, ajustado pelas DEC-011 a DEC-018): roteiro da decisao de stack, formato dos frameworks e pergunta 6.

1. `references/stack.md` traz as oito perguntas numeradas (tipo, clientes, frontend, quem mantem, hospedagem,
   codigo existente, desempenho ou robustez, dado sensivel), a regra "Nunca Inferir" e os seis criterios;
2. a decisao em quatro degraus (usar framework ou nao; qual framework; qual variante; ou "nenhum framework"),
   Laravel Rust como recomendacao inicial para app web, API e app com backend, Go quando os criterios apontam,
   "nenhum framework" como decisao valida, projeto existente nao migra por padrao, decisao do usuario;
3. o fechamento exige decisao em DECISIONS.md, STACK.md, comando de teste real em QUALITY.md, tarefas com
   `(verifica: ...)`, as regras "teste verde nao basta", ler a documentacao instalada antes de codar e o aviso
   de token de API; diz que framework nao resolve sozinho;
4. nada de beta como risco e nada de Laravel PHP no roteiro;
5. `stack.md` lista os frameworks lendo `references/frameworks/`, diz como adicionar outro e cita o caminho
   generico; `frameworks/README.md` define as oito secoes;
6. `SKILL.md`: pergunta 6 e a decisao de stack e nao e opcional ("Avançar" adia e vira tarefa, o agente nao decide),
   passo 6b sempre roda, rota "Analisar A Stack" ("analisa a stack") continua, e a pergunta 6 no exemplo de
   resposta de uma vez; nada de Laravel PHP;
7. arquivos novos em ASCII e sem travessao.
"""

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portao_consenso_lib import SKILL, check, ler, norm, resumo  # noqa: E402

REF = SKILL / "references"
TRAVESSAO = chr(0x2014)


def main():
    stack = norm(ler(REF / "stack.md")) if (REF / "stack.md").is_file() else ""
    readme = norm(ler(REF / "frameworks" / "README.md")) if (REF / "frameworks" / "README.md").is_file() else ""
    skill = norm(ler(SKILL / "SKILL.md"))

    perguntas = re.findall(r"^\*\*(\d)\. ", ler(REF / "stack.md") if stack else "", re.M)
    temas = ["tipo de projeto", "clientes", "frontend", "manter o codigo", "hospedagem", "ja existe codigo",
             "desempenho em numero", "sensivel"]
    check(perguntas == list("12345678") and all(t in stack for t in temas) and "nunca inferir" in stack,
          "1. stack.md: oito perguntas numeradas (tipo, clientes, frontend, quem mantem, hospedagem, codigo existente, desempenho ou robustez, dado sensivel) e Nunca Inferir",
          "perguntas=%s" % perguntas)
    criterios = ["ja entrega pronto", "maturidade", "defaults de seguranca", "teste automatizado",
                 "modelos de ia conhecem", "custo de hospedagem"]
    check(all(c in stack for c in criterios), "1b. stack.md: os seis criterios explicitos",
          ", ".join(c for c in criterios if c not in stack))

    graus = ["usar framework ou nao", "qual framework", "qual variante", "nenhum framework"]
    check(all(g in stack for g in graus) and "quatro degraus" in stack and "nesta ordem" in stack
          and "laravel rust" in stack and "recomendacao inicial" in stack and "laravel go" in stack
          and "decisao valida" in stack and "padrao: nao migrar" in stack
          and "uma linha" in stack and "decisao e do usuario" in stack and "nunca decide sozinho" in stack,
          "2. quatro degraus, Laravel Rust como recomendacao inicial, Go quando os criterios apontam, nenhum framework como decisao valida, nao migrar, decisao do usuario")

    check("docs/decisions.md" in stack and "docs/stack.md" in stack and "docs/quality.md" in stack
          and "comando real de teste" in stack and "(verifica:" in stack
          and "nao resolve" in stack and "nunca prometa" in stack
          and "teste verde nao basta" in stack and "acting_as" in stack
          and "documentacao da versao instalada" in stack and "antes de escrever codigo" in stack
          and "token de api" in stack and "revisao por outro modelo" in stack,
          "3. fechamento: DECISIONS, STACK, comando real de teste, verifica, teste verde nao basta, ler a doc instalada antes de codar, token de API")

    check("beta" not in stack and "beta" not in readme and "php" not in stack and "php" not in readme,
          "4. sem beta como risco e sem Laravel PHP no roteiro (stack.md e frameworks/README.md)")

    check("references/frameworks/" in stack and "frameworks/readme.md" in stack and "oito secoes" in stack
          and "caminho generico" in stack and "laravel.md" in stack
          and "oito secoes" in readme and "como adicionar" in readme,
          "5. stack.md le references/frameworks/, diz como adicionar e cita o caminho generico; README define as oito secoes")
    secoes = ["quando serve", "links oficiais", "regra de versao", "recursos nativos", "guias e skills oficiais",
              "linhas para stack.md e quality.md", "escolha entre variantes", "ecossistema"]
    check(all(("## " + s) in readme for s in secoes), "5b. frameworks/README.md lista as oito secoes, a oitava e Ecossistema", "")

    p6 = re.search(r"\*\*6\. qual a decisao de stack do projeto\?\*\*.*?(?=\n```)", skill, re.S)
    p6t = p6.group(0) if p6 else ""
    check(bool(p6) and "usar framework ou nao" in p6t and "qual framework" in p6t and "variante" in p6t and "nenhum framework" in p6t
          and "decidir agora" in p6t and "ja decidi" in p6t and "avancar" in p6t and "tarefa" in p6t
          and re.search(r"pergunta 6.{0,500}adiam.{0,200}nunca decide", skill, re.S)
          and "6: 1" in skill and "analisar a stack do projeto?" not in skill,
          "6. SKILL.md: pergunta 6 e a decisao de stack em quatro degraus, Avancar adia e vira tarefa, o agente nao decide, exemplo de uma vez com 6")
    check("6b. decisao de stack (sempre" in skill and "## analisar a stack" in skill and "analisa a stack" in skill
          and "references/stack.md" in skill and "references/frameworks/" in skill and "php" not in skill.replace("phpstan", ""),
          "6b. SKILL.md: passo 6b sempre roda, rota 'Analisar A Stack' continua, aponta para stack.md e frameworks/, sem Laravel PHP")

    novos = [REF / "stack.md", REF / "frameworks" / "README.md"]
    ruins = [p.name for p in novos if p.is_file() and (TRAVESSAO in ler(p))]
    nao_ascii = [p.name for p in novos if p.is_file() and any(ord(c) > 127 for c in ler(p).replace("Avançar", "Avancar"))]
    check(not ruins and not nao_ascii, "7. arquivos novos sem travessao e so ASCII (fora o literal Avançar)", ", ".join(ruins + nao_ascii))
    return resumo("T-112")


if __name__ == "__main__":
    sys.exit(main())

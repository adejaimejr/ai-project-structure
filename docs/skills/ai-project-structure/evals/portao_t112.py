#!/usr/bin/env python3
"""Portao da T-112 (spec 0009): roteiro da analise de stack, formato dos frameworks e pergunta 6.

1. `references/stack.md` traz as seis perguntas numeradas, a regra "Nunca Inferir" e os seis criterios;
2. a triagem: Laravel candidato principal para app web e API, "nao se aplica" para CLI, biblioteca, docs
   e script, projeto existente nao migra por padrao, alternativas em uma linha, decisao do usuario;
3. o fechamento exige decisao em DECISIONS.md, STACK.md, comando de teste real em QUALITY.md, tarefas com
   `(verifica: ...)` e diz que framework nao resolve sozinho;
4. nada de beta como risco no roteiro;
5. `stack.md` lista os frameworks lendo `references/frameworks/`, diz como adicionar outro e cita o caminho
   generico; `frameworks/README.md` define as sete secoes;
6. `SKILL.md`: pergunta 6 (recomendada so com stack indefinida ou app web; "Avançar" e silencio nao ativam),
   passo 6b, rota "Analisar A Stack" ("analisa a stack") e a pergunta 6 no exemplo de resposta de uma vez;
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
    temas = ["tipo de projeto", "manter o codigo", "hospedagem", "codigo", "desempenho", "sensivel"]
    check(perguntas == list("123456") and all(t in stack for t in temas) and "nunca inferir" in stack,
          "1. stack.md: seis perguntas numeradas (tipo, quem mantem, hospedagem, codigo existente, desempenho, dado sensivel) e Nunca Inferir",
          "perguntas=%s" % perguntas)
    criterios = ["ja entrega pronto", "maturidade", "defaults de seguranca", "teste automatizado",
                 "modelos de ia conhecem", "custo de hospedagem"]
    check(all(c in stack for c in criterios), "1b. stack.md: os seis criterios explicitos",
          ", ".join(c for c in criterios if c not in stack))

    check("candidato principal" in stack and "app web ou api" in stack and "nao se aplica" in stack
          and re.search(r"cli, biblioteca, docs ou script", stack) and "padrao: nao migrar" in stack
          and "uma linha" in stack and "decisao e do usuario" in stack,
          "2. triagem: Laravel principal para app web e API, nao se aplica para o resto, nao migrar, alternativa em uma linha, decisao do usuario")

    check("docs/decisions.md" in stack and "docs/stack.md" in stack and "docs/quality.md" in stack
          and "comando real de teste" in stack and "(verifica:" in stack
          and "nao resolve" in stack and "nunca prometa" in stack,
          "3. fechamento: DECISIONS, STACK, comando real de teste em QUALITY, tarefas com verifica e nada de promessa de framework")

    check("beta" not in stack and "beta" not in readme, "4. sem beta como risco no roteiro (stack.md e frameworks/README.md)")

    check("references/frameworks/" in stack and "frameworks/readme.md" in stack and "sete secoes" in stack
          and "caminho generico" in stack and "laravel.md" in stack
          and "sete secoes" in readme and "como adicionar" in readme,
          "5. stack.md le references/frameworks/, diz como adicionar e cita o caminho generico; README define as sete secoes")
    secoes = ["quando serve", "links oficiais", "regra de versao", "recursos nativos", "guias e skills oficiais",
              "linhas para stack.md e quality.md", "escolha entre variantes"]
    check(all(("## " + s) in readme for s in secoes), "5b. frameworks/README.md lista as sete secoes", "")

    p6 = re.search(r"\*\*6\. analisar a stack do projeto\?\*\*.*?(?=\n```)", skill, re.S)
    check(bool(p6) and "nao" in p6.group(0) and "sim" in p6.group(0)
          and "so quando o projeto ainda nao tem stack definida ou e app web" in skill.replace("**so** quando", "so quando")
          and re.search(r"pergunta 6.{0,300}avancar.{0,80}silencio", skill, re.S)
          and "6: 1" in skill,
          "6. SKILL.md: pergunta 6, recomendada so com stack indefinida ou app web, Avancar e silencio nao ativam, exemplo de uma vez com 6")
    check("6b. analise de stack" in skill and "## analisar a stack" in skill and "analisa a stack" in skill
          and "references/stack.md" in skill and "references/frameworks/" in skill,
          "6b. SKILL.md: passo 6b, rota 'Analisar A Stack' com 'analisa a stack' e apontando para stack.md e frameworks/")

    novos = [REF / "stack.md", REF / "frameworks" / "README.md"]
    ruins = [p.name for p in novos if p.is_file() and (TRAVESSAO in ler(p))]
    nao_ascii = [p.name for p in novos if p.is_file() and any(ord(c) > 127 for c in ler(p).replace("Avançar", "Avancar"))]
    check(not ruins and not nao_ascii, "7. arquivos novos sem travessao e so ASCII (fora o literal Avançar)", ", ".join(ruins + nao_ascii))
    return resumo("T-112")


if __name__ == "__main__":
    sys.exit(main())

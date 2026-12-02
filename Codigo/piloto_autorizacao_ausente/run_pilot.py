"""Executor do piloto: classe autorização ausente no contrato token dos exemplos da SDF.

Uso:
  python3 run_pilot.py preparar            # cria original e mutantes em work/
  python3 run_pilot.py executar ID [ID...] # roda os testes de cada variante
  python3 run_pilot.py catalogo            # consolida resultados em catalog.csv

A base é o diretório token/ do repositório stellar/soroban-examples, no commit
03d42aa6b973dcf3a453a99d0c6a6e8d25a196e2. Por padrão, espera-se o clone em
../soroban-examples; outro caminho pode ser indicado na variável BASE_TOKEN.
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("BASE_TOKEN", os.path.join(AQUI, "..", "soroban-examples", "token"))
WORK = os.path.join(AQUI, "work")
ALVO = os.environ.get("CARGO_TARGET_DIR", os.path.join(WORK, "target"))
FUNCOES = ["mint", "set_admin", "approve", "transfer", "transfer_from", "burn", "burn_from"]
TESTE_RE = re.compile(r"^test (exploit|test)::(\S+)(?: - should panic)? \.\.\. (ok|FAILED)", re.M)


def ident(funcao):
    return f"MUT-AUTH-token-{funcao}"


def commit_base():
    return subprocess.run(["git", "-C", BASE, "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()


def copiar_base(destino):
    if os.path.exists(destino):
        shutil.rmtree(destino)
    shutil.copytree(BASE, destino, ignore=shutil.ignore_patterns("target"))
    shutil.copy(os.path.join(AQUI, "harness", "exploit.rs"), os.path.join(destino, "src", "exploit.rs"))
    lib = os.path.join(destino, "src", "lib.rs")
    with open(lib, encoding="utf-8") as f:
        texto = f.read()
    with open(lib, "w", encoding="utf-8") as f:
        f.write(texto.replace("mod test;\n", "mod test;\nmod exploit;\n", 1))


def preparar():
    os.makedirs(WORK, exist_ok=True)
    copiar_base(os.path.join(WORK, "ORIGINAL"))
    for funcao in FUNCOES:
        destino = os.path.join(WORK, ident(funcao))
        copiar_base(destino)
        contrato = os.path.join(destino, "src", "contract.rs")
        meta = os.path.join(destino, "meta.json")
        subprocess.run([sys.executable, os.path.join(AQUI, "operators", "rm_require_auth.py"),
                        contrato, funcao, contrato, meta], check=True)
        with open(meta, encoding="utf-8") as f:
            dados = json.load(f)
        dados.update({"id": ident(funcao), "base": f"stellar/soroban-examples@{commit_base()[:7]}",
                      "arquivo": "token/src/contract.rs", "exploit_test": f"exploit_{funcao}"})
        with open(meta, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    print("variantes preparadas:", sorted(os.listdir(WORK)))


def executar(ids):
    """Compila cada variante na mesma pasta de trabalho (work/_build), trocando
    apenas src/contract.rs. Variantes com o mesmo nome e versão de pacote
    compartilhariam o binário de teste se fossem compiladas em pastas
    diferentes com o mesmo diretório de saída; esta troca força a recompilação."""
    env = dict(os.environ, CARGO_TARGET_DIR=ALVO)
    build = os.path.join(WORK, "_build")
    if not os.path.exists(build):
        copiar_base(build)
    destino = os.path.join(build, "src", "contract.rs")
    for vid in ids:
        pasta = os.path.join(WORK, vid)
        shutil.copyfile(os.path.join(pasta, "src", "contract.rs"), destino)
        os.utime(destino, None)
        proc = subprocess.run(["cargo", "test", "--ignore-rust-version", "--lib", "--", "--test-threads=1"],
                              cwd=build, env=env, capture_output=True, text=True)
        saida = proc.stdout + proc.stderr
        if "Compiling soroban-token-contract" not in saida:
            raise SystemExit(f"{vid}: o contrato não foi recompilado; resultado descartado")
        resultados = {f"{grupo}::{nome}": estado for grupo, nome, estado in TESTE_RE.findall(saida)}
        if not resultados:
            print(saida[-3000:])
            raise SystemExit(f"{vid}: nenhum teste executado (verifique a compilação)")
        with open(os.path.join(pasta, "resultado.json"), "w", encoding="utf-8") as f:
            json.dump(resultados, f, ensure_ascii=False, indent=2)
        aprovados = sum(1 for v in resultados.values() if v == "ok")
        print(f"{vid}: {aprovados}/{len(resultados)} testes aprovados")


def catalogo():
    with open(os.path.join(WORK, "ORIGINAL", "resultado.json"), encoding="utf-8") as f:
        original = json.load(f)
    linhas = []
    for funcao in FUNCOES:
        vid = ident(funcao)
        with open(os.path.join(WORK, vid, "meta.json"), encoding="utf-8") as f:
            meta = json.load(f)
        with open(os.path.join(WORK, vid, "resultado.json"), encoding="utf-8") as f:
            res = json.load(f)
        chave = f"exploit::exploit_{funcao}"
        no_original = original[chave]
        no_mutante = res[chave]
        valido = no_original == "FAILED" and no_mutante == "ok"
        suite_falhas = sorted(k.split("::")[1] for k, v in res.items() if k.startswith("test::") and v == "FAILED")
        meta.update({"exploit_no_original": "falhou" if no_original == "FAILED" else "funcionou",
                     "exploit_no_mutante": "funcionou" if no_mutante == "ok" else "falhou",
                     "status": "valido" if valido else "descartado",
                     "suite_original_falhas": suite_falhas})
        with open(os.path.join(WORK, vid, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
        linhas.append(meta)
    campos = ["id", "classe", "classe_guia_sdf", "base", "arquivo", "funcao", "linha_original",
              "operador", "exploit_test", "exploit_no_original", "exploit_no_mutante", "status",
              "suite_original_falhas"]
    with open(os.path.join(AQUI, "catalog.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for m in linhas:
            m = dict(m, suite_original_falhas=";".join(m["suite_original_falhas"]) or "nenhuma")
            w.writerow({k: m[k] for k in campos})
    falhas_original = [k for k, v in original.items() if k.startswith("exploit::") and v == "ok"]
    print("exploits que funcionaram no ORIGINAL (esperado: nenhum):", falhas_original or "nenhum")
    for m in linhas:
        print(f"{m['id']}: original={m['exploit_no_original']}, mutante={m['exploit_no_mutante']}, "
              f"status={m['status']}, suite original falhou em: {m['suite_original_falhas'] or 'nenhum'}")


if __name__ == "__main__":
    comando = sys.argv[1]
    if comando == "preparar":
        preparar()
    elif comando == "executar":
        executar(sys.argv[2:])
    elif comando == "catalogo":
        catalogo()

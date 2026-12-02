"""Operador de mutação rm_require_auth (classe: autorização ausente).

Remove a primeira chamada `<identificador>.require_auth();` do corpo de uma
função pública do contrato. Cada aplicação gera um mutante com uma única falha.
Uso: python3 rm_require_auth.py <contract.rs> <funcao> <saida.rs> <meta.json>
"""
import json
import re
import sys

FN_RE = re.compile(r"^\s*(pub\s+)?fn\s+([a-z_][a-z0-9_]*)\s*\(")
AUTH_RE = re.compile(r"^\s*[A-Za-z_][A-Za-z0-9_]*\.require_auth\(\);\s*$")


def mutate(source: str, function: str):
    lines = source.splitlines(keepends=True)
    inside = False
    for i, line in enumerate(lines):
        match = FN_RE.match(line)
        if match:
            inside = match.group(2) == function
            continue
        if inside and AUTH_RE.match(line):
            removed = line.strip()
            del lines[i]
            return "".join(lines), i + 1, removed
    raise ValueError(f"nenhuma chamada require_auth encontrada em `{function}`")


def main():
    src_path, function, out_path, meta_path = sys.argv[1:5]
    with open(src_path, encoding="utf-8") as f:
        source = f.read()
    mutated, line_no, removed = mutate(source, function)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(mutated)
    meta = {
        "operador": "rm_require_auth",
        "classe": "autorizacao_ausente",
        "classe_guia_sdf": 1,
        "funcao": function,
        "linha_original": line_no,
        "trecho_removido": removed,
    }
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()

# Piloto: autorização ausente no contrato `token` dos exemplos da SDF

Piloto da Fase 2 do TCC (injeção e validação de falhas por mutação). O operador
`rm_require_auth` remove a chamada `require_auth()` de uma função por vez, e
cada mutante é validado por um teste de exploração diferencial: o caso só é
válido se o ataque falha no contrato original e funciona no mutante.

## Conteúdo

- `operators/rm_require_auth.py`: operador de mutação.
- `harness/exploit.rs`: um teste de ataque por função protegida; cada teste só
  passa se o ataque tem efeito concreto (perda da vítima ou ganho do atacante).
- `run_pilot.py`: prepara as variantes, roda os testes e gera o catálogo.
- `catalog.csv`: catálogo gerado na execução do piloto (10 nov. 2026).

## Como reproduzir

Requisitos: Rust instalado via `rustup` (o contrato declara versão mínima
1.92) e Python 3.

```bash
git clone https://github.com/stellar/soroban-examples
git -C soroban-examples checkout 03d42aa6b973dcf3a453a99d0c6a6e8d25a196e2
cd piloto_autorizacao_ausente
python3 run_pilot.py preparar
python3 run_pilot.py executar ORIGINAL MUT-AUTH-token-mint MUT-AUTH-token-set_admin \
  MUT-AUTH-token-approve MUT-AUTH-token-transfer MUT-AUTH-token-transfer_from \
  MUT-AUTH-token-burn MUT-AUTH-token-burn_from
python3 run_pilot.py catalogo
```

A primeira compilação baixa e compila as dependências do SDK e pode levar
vários minutos; as variantes seguintes recompilam só o contrato.

## Resultado da execução registrada

Ambiente: Ubuntu 24.04, Rust 1.91.1 (com `--ignore-rust-version`, pois o
contrato declara 1.92), soroban-sdk 28.0.0, soroban-examples@03d42aa.

- No ORIGINAL, nenhum dos 7 ataques funcionou, e os 6 testes da suíte original passaram.
- Os 7 mutantes são válidos: o ataque correspondente funcionou em cada um.
- A suíte original falhou em todos os mutantes (`test` ou `test_burn`).
- Observação: `exploit_set_admin` também passa no mutante de `mint`, pois seu
  segundo passo é cunhar tokens; por isso cada mutante é classificado apenas
  pelo teste da própria função.

## Próximo passo

Rodar os analisadores sobre as variantes em `work/`:

```bash
cargo install cargo-scout-audit --locked
cd work/MUT-AUTH-token-transfer && cargo scout-audit
```

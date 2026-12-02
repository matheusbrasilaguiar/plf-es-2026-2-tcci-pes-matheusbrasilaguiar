# Código do Projeto

Este diretório mantém o código da pesquisa. Cada classe de vulnerabilidade estudada tem um operador de mutação, um conjunto de testes de exploração e um executor que gera o catálogo de casos.

* `piloto_autorizacao_ausente/`: piloto da Fase 2 com a classe autorização ausente no contrato `token` dos exemplos da SDF.
	* `operators/rm_require_auth.py`: operador de mutação que remove a chamada `require_auth()` de uma função.
	* `harness/exploit.rs`: testes de exploração, um por função protegida.
	* `run_pilot.py`: executor que gera as variantes, roda os testes e consolida o catálogo.
	* `catalog.csv`: catálogo gerado na execução registrada do piloto.

As instruções de reprodução estão no README do piloto. As demais classes entram no TCC II, com a mesma organização.

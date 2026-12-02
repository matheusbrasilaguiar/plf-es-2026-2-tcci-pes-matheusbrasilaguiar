# Artefatos do projeto

Este diretório mantém os artefatos da pesquisa.

* **relatorios_auditoria_portal.csv**: lista dos 79 relatórios de auditoria de contratos Soroban reunidos no [Stellar Security Portal](https://stellarsecurityportal.com) em 1º de dezembro de 2026. É a entrada da Fase 1 do método, a classificação dos achados. As colunas são:
	* `report_id`: identificador do relatório no portal;
	* `titulo`, `auditor` e `protocolo`: título, empresa de auditoria e protocolo auditado;
	* `data` e `base_da_data`: data do relatório e a sua origem (data de publicação ou data de registro no portal);
	* `substituido_por`: relatório mais recente que substitui este, quando houver;
	* `escopo`: `contrato` ou `plataforma`; os dois relatórios que auditam a própria plataforma são excluídos da classificação;
	* `url`: endereço do relatório no portal.

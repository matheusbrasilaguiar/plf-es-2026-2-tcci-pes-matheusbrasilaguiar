# Detecção de vulnerabilidades em contratos inteligentes Soroban: um estudo comparativo entre analisadores estáticos e modelos de linguagem

Este repositório é o pacote de replicação do Trabalho de Conclusão de Curso (TCC) em Engenharia de Software da PUC Minas, na linha de pesquisa. O trabalho avalia a eficácia de analisadores estáticos e de modelos de linguagem de grande porte (LLMs) na detecção de vulnerabilidades em contratos inteligentes Soroban, a plataforma de contratos da rede Stellar. O estudo é um experimento controlado em três fases: de três a cinco classes de vulnerabilidade são selecionadas a partir de auditorias públicas; falhas dessas classes são injetadas por mutação em contratos de código aberto e validadas por testes de exploração; e as abordagens são comparadas por precisão e revocação em cada classe.

Os analisadores avaliados são os dois recomendados pelo guia de segurança da Stellar Development Foundation (SDF), o Scout e o Soroban Security Detectors SDK. Os LLMs são um modelo da família Claude e um da família GPT, cada um sem e com o guia de segurança da SDF no *prompt*. No TCC I, o corpus de auditorias foi identificado e um piloto da Fase 2 gerou sete casos válidos da classe autorização ausente.

## Alunos integrantes da equipe

* Matheus Brasil Aguiar

## Professores responsáveis

* Cleiton Silva Tavares (orientador acadêmico, TCC I)
* Filipe Torio (orientador de conteúdo, TCC I)
* Leonardo Vilela Cardoso (orientador de conteúdo, TCC I)

## Instruções de utilização

* **Artigo:** o PDF está em [`Artigo/`](Artigo/). Para compilar a fonte LaTeX, siga o [README da pasta](Artigo/README.md).
* **Piloto:** os requisitos e os comandos para reproduzir o piloto estão no [README do piloto](Codigo/piloto_autorizacao_ausente/README.md). É preciso ter Rust (via `rustup`) e Python 3.
* **Dados:** a lista dos relatórios de auditoria usados na Fase 1 está em [`Artefatos/`](Artefatos/).
* **Referências:** a lista das referências do artigo, com os links e um script que baixa as de acesso aberto, está em [`Artigo/Referencias/`](Artigo/Referencias/).

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| `Artigo/` | Artigo no formato da SBC: PDF, fonte LaTeX e referências |
| `Artefatos/` | Artefatos da pesquisa, como a lista dos relatórios de auditoria |
| `Codigo/` | Código da pesquisa: operador de mutação, testes de exploração e executor do piloto |
| `Documentacao/` | Documentação complementar do projeto |
| `Divulgacao/` | Apresentação e vídeo do trabalho |

## Situação

- [x] Artigo do TCC I, revisado após o retorno dos orientadores (dez. 2026)
- [x] Corpus de auditorias identificado: 79 relatórios no Stellar Security Portal (1º/12/2026)
- [x] Piloto da Fase 2 com a classe autorização ausente: sete casos válidos
- [ ] Execução dos analisadores e de um LLM sobre os casos do piloto
- [ ] TCC II: execução completa das Fases 1, 2 e 3

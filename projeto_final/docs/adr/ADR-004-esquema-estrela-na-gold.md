# ADR-004 — Esquema estrela na gold

- **Status:** aceito como hipótese, validação pendente. Registro posterior (10/12/2026): a gold já existia em `src/gold.py` (T-27, T-44).
- **Decisor:** CaioBarthasar23.
- **Requisitos:** RF-06, RF-07, RF-08, RF-10.

## Contexto
A especificação exige uma gold com fatos e dimensões. Uma tabela plana não representa as dimensões e calcular direto no dashboard misturaria transformação e apresentação.

## Decisão
A gold é um esquema estrela em Parquet, gravada em `gold/group_id=23651/<tabela>.parquet`, com seis tabelas: fatos `fato_preco_diario` e `fato_cambio_diario`, e dimensões `dim_produto`, `dim_colecao`, `dim_data` e `dim_acabamento`. A conversão USD/BRL reutiliza `src.fx_asof.converter_precos` (critério ASOF); a taxa padrão é `cotacao_compra`, e valores sem PTAX anterior permanecem nulos (nulo não é zero). As ferramentas específicas (Parquet, e DuckDB conforme o plano) são escolhas do aluno; a especificação exige a gold e suas relações, não essas ferramentas.

## Consequências
- O dashboard e as carteiras leem tabelas já preparadas; o cálculo fica separado da apresentação.
- A gold é reconstruível a partir da silver (ADR-003).

## Motivo
Atender RF-06 a RF-08 e RF-10 com dimensões explícitas e sem recalcular no dashboard (plan.md, tabela de decisões).

## Validação pendente
Este ADR descreve as seis tabelas conforme a docstring de `src/gold.py`; o detalhe das colunas está no código e nos testes.

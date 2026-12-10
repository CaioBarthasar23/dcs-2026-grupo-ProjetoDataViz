# ADR-002 — Chave de objeto raw por coleção, fonte e data

- **Status:** aceito como hipótese, validação pendente. Registro posterior: o código já seguia esta regra quando o ADR foi escrito (10/12/2026); a decisão estava prevista em `specs/plan.md`.
- **Decisor:** CaioBarthasar23.
- **Requisitos:** RF-02, RNF-03, OBJ-07, RES-02.

## Contexto
O bruto precisa ser imutável e identificável por coleção, fonte e dia, para que nenhum dia seja sobrescrito e para que silver e gold possam ser reconstruídas a partir dele.

## Decisão
Cada objeto raw é gravado em `raw/<fonte>/group_id=<id>/data=AAAA-MM-DD/<arquivo>`, com as fontes `tcgplayer`, `bcb_ptax` e `bcb_cdi`. A data da chave é a data de Brasília no momento da coleta. Antes de gravar, o coletor confere se a chave existe; se existir, responde "já existia" e não grava. Nunca se escreve no prefixo de outra coleção.

## Alternativas descartadas
- Chave só por data: poderia colidir entre coleções e fontes.
- Sobrescrever o objeto do dia: viola a imutabilidade do bruto.

## Consequências
- A série diária é auditável: a data da chave vale mesmo quando o objeto foi enviado depois (o `LastModified` pode ser posterior).
- Dia sem coleta fica como lacuna declarada; o preço de um dia passado não pode ser recuperado (só a PTAX, por ser registro público por data).
- A carga retroativa (ADR-009) segue a mesma regra de chaves e não sobrescreve.

## Motivo
Garantir imutabilidade, isolamento entre coleções e rastreabilidade do dado até a fonte (plan.md, tabela de decisões).

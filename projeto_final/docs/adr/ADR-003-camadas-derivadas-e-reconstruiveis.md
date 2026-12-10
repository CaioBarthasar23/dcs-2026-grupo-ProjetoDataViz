# ADR-003 — Camadas raw, silver e gold reconstruíveis

- **Status:** aceito como hipótese, validação pendente. Registro posterior (10/12/2026): a decisão já estava implementada; ver T-08, T-27, T-44 e T-46.
- **Decisor:** CaioBarthasar23.
- **Requisitos:** RF-02, RF-06, OBJ-07 e os invariantes do `AGENTS.md`.

## Contexto
Manter apenas a última camada derivada impediria reconstruir o dado; editar silver ou gold à mão perderia a rastreabilidade a partir do bruto.

## Decisão
- `raw/` é a única fonte da verdade e nunca é alterado.
- A silver é derivada do raw (`python -m src.silver rebuild`) e a gold é derivada da silver (`python -m src.gold build`); o pipeline único `python -m src.pipeline rebuild` executa as duas, com simulação por padrão.
- Nenhuma camada derivada é editada manualmente.
- No bucket, a gravação de derivados recusa chave existente por padrão. A substituição de derivados da própria coleção só ocorre com `--substituir-proprios` (T-46), em escopo fechado (tabelas da silver, seis tabelas da gold e a chave da carteira do `group_id=23651`), com backup local do objeto anterior antes de gravar e sem apagar nada.
- Objetos derivados que o pipeline não produz (órfãos) ficam intocados (ADR-014).

## Consequências
- Qualquer erro na silver ou na gold se corrige reconstruindo a partir do raw.
- A silver segue o contrato comum da turma (nomes e tipos exatos, colunas extras permitidas) e registros inválidos vão para quarentena com o motivo.

## Motivo
Preservar a rastreabilidade e permitir reprocessar sem perder dado (plan.md, tabela de decisões).

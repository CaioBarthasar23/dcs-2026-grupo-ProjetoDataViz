# ADR-014 — Perguntas abertas consolidadas (RASCUNHO)

- **Status:** rascunho com as respostas da mentoria de 05/12/2026 registradas a partir do relato do aluno (sem ata). Cada decisão só vale depois que o aluno conferir e assinar (AGENTS.md: o agente não encerra divergência nem aceita risco). Itens sem decisão seguem em branco.
- **Data do rascunho:** 2026-12-03 (atualizado em 2026-12-05).
- **Responsável:** CaioBarthasar23 (pendente de confirmação do professor).
- **Origem:** perguntas abertas registradas pelos agentes e pela revisão nas tarefas T-15 a T-27, T-39, T-42 e T-43 (`docs/prompts.md`, Prompts 44 a 59, e `docs/evidencias/`).
- **Regra:** o que tem número sem origem continua marcado "hipótese, validação pendente".
- Antes de salvar, confira o número livre com `ls projeto_final/docs/adr` (este rascunho usa ADR-014).

## 1. Coleta e dados

| # | Pergunta | Hipótese hoje | Recomendação da revisão | Decisão do aluno / Motivo |
|---|---|---|---|---|
| 1.1 | A cadência de atualização dos preços no TCGCSV é conhecida? | Hipótese (ADR-013): preços novos aparecem de madrugada e de dia ficam parados | Validar com a primeira execução real entre 00h00 e 05h59 (T-39) e registrar o resultado | |
| 1.2 | Os dias de preço perdidos (23, 24, 26, 27 e 30/11) ficam como lacuna? | Lacuna declarada, sem recuperação retroativa (a PTAX foi recuperada com `backfill-ptax`) | Manter como lacuna e declarar no README | Aceito como lacuna declarada. Motivo: troca de bucket (ADR-009). Fonte: Mentoria de 05/12/2026 (relato do aluno). |
| 1.3 | Qual janela define "lacuna" no relatório do pipeline? | Da primeira à última data de preço no raw (hipótese, validação pendente) | Manter; não estender até hoje | |
| 1.4 | O raw local (31/10 a 13/11) não cobre a silver completa (até 02/12): o pipeline deve ler o bucket? | `--fonte s3` recusado; pipeline só local | Decidir se autoriza leitura do bucket (só leitura, prefixo `group_id=23651`) para gerar a gold atual | Aluno quer silver e gold também no bucket, hoje só há raw (relato de 05/12/2026, 19h55). Falta a tarefa (T-44) e a autorização expressa de leitura do raw e de escrita de silver e gold no prefixo `group_id=23651`. |
| 1.5 | Derivados antigos (partições órfãs) devem ser apagados? | Preservados e listados | Manter preservados | |
| 1.6 | A coleta entra no pipeline? | Fica fora; o workflow `coleta-diaria` a executa | Manter fora | |
| 1.7 | `src.silver` e `src.gold` importam `src.collector`, que chama `load_dotenv` ao importar. Refatorar? | Mitigado com `PYTHON_DOTENV_DISABLED=true` no pipeline | Registrar como dívida; corrigir só se sobrar tempo | |
| 1.8 | O comando de aceite da T-27 era "rebuild"; hoje o padrão simula e `--gravar` grava. Aceitar? | Sim, documentado no README (T-28) | Aceitar e documentar | |
| 1.9 | ADR-002, ADR-003, ADR-004 e ADR-008 são citados em `specs/plan.md` mas não existem em `docs/adr/` | Ausentes | Escrever ou remover as referências | |
| 1.10 | A gold é persistida e consumida pelo dashboard? | O dashboard lê a silver; a gold é gerada pelo pipeline | Decidir e registrar (`specs/plan.md` deixa em aberto) | Aluno quer a gold persistida no bucket (relato de 05/12/2026, 19h55); consumo pelo dashboard segue em aberto. |

## 2. Dashboard (perguntas 1 a 5)

| # | Pergunta | Hipótese hoje | Recomendação da revisão | Decisão do aluno / Motivo |
|---|---|---|---|---|
| 2.1 | Lista padrão de raridades das telas | A que as tarefas T-15/T-21/T-22 adotaram | Confirmar | |
| 2.2 | Filtro de preço mínimo (OBJ-02/OBJ-03): valor e fronteira | Em dólar; US$ 5 na pergunta 5 (padrão da tela, não negativo) | Confirmar o valor e se a fronteira é estrita | |
| 2.3 | Conversão de preços: cotação de compra ou de venda? | Compra (`converter_precos`) | Decidir e manter a mesma em todas as telas | |
| 2.4 | Dia sem preço: carregar o último preço ou deixar lacuna? | Lacuna, sem interpolação | Manter | |
| 2.5 | "Retornos diários" (pergunta 5): entre dias observados adjacentes ou calendário diário? | Adjacentes (o que a T-16 calcula), declarado na tela | Manter e declarar | |
| 2.6 | Code Card na pergunta 5 | Incluída e marcada `code_card=True` (a spec só a exclui de P1, P3 e P4) | Confirmar | |
| 2.7 | Regra de escolha de produto/acabamento (T-15 escolhe o de menor preço) | Menor preço | Confirmar e declarar | |
| 2.8 | Tabelas limitadas a 50 linhas e ordenação por retorno decrescente | Hipótese de apresentação | Confirmar | |

## 3. Carteiras e placar

| # | Pergunta | Hipótese hoje | Recomendação da revisão | Decisão do aluno / Motivo |
|---|---|---|---|---|
| 3.1 | ADR-005 e RF-13 divergem na seleção das carteiras | Vale a seleção da T-17/T-18 | Resolver em ADR | |
| 3.2 | O contrato RF-13 (seis colunas) não tem tarefa T-19 que o defina; a interpretação veio do RF-13 | Seis colunas | Confirmar com o professor | Sem definição oficial; manter a interpretação do RF-13 usada até aqui (seis colunas). Fonte: Mentoria de 05/12/2026 (relato do aluno). |
| 3.3 | O contrato RF-13 não traz `perda_maxima` | Calculada a partir de `valor_brl` (pico-vale, ADR-011), testada contra a T-18 | Confirmar com o professor | Sem definição oficial; manter `perda_maxima` calculada de `valor_brl` (pico-vale, ADR-011). Fonte: Mentoria de 05/12/2026 (relato do aluno). |
| 3.4 | Base de R$ 1.000 versus o valor do primeiro dia (compra pela PTAX de venda e avaliação pela de compra dá cerca de R$ 902 a R$ 918 nas carteiras com posições) | Mostrar "capital inicial R$ 1.000" e o valor da T-18 separados | Confirmar | |
| 3.5 | Taxa de venda de 15% | Hipótese, validação pendente (ADR-007), só em selado, cesta e propria | Validar a origem do número | Origem aceita pelo professor. Registrar no ADR-007 o documento ou a data que a comprova; ao registrar, trocar "hipótese, validação pendente" por "origem: professor, mentoria de 05/12/2026". Fonte: Mentoria de 05/12/2026 (relato do aluno). |
| 3.6 | Placar: de onde vêm as carteiras das outras coleções? | Lidas do prefixo `gold_turma/carteira/` (chave sem o nome do bucket), formato `group_id=NNNN/carteira.parquet` | Manter | Leitura SOMENTE LEITURA das carteiras de outros alunos no bucket autorizada (mentoria de 05/12/2026, relato do aluno). Prefixo confirmado por listagem na T-42: 9 arquivos de 8 coleções; 7 válidas, 23237 como lacuna declarada (16 linhas com nome de carteira desconhecido). Nunca escrever em prefixo de outra coleção. |
| 3.7 | Placar: critério de "vencendo", período comparável, desempate e carteira que representa a coleção no terceiro indicador | Vitória estrita no último dia comum; empates listados; indicador por carteira, sem agregado | Confirmar | Período: o "período comum" a todas as coleções é vazio (os períodos diferem); o aluno decidiu calcular cada coleção no próprio período, com aviso de períodos diferentes (T-43, hipótese de apresentação, validação pendente). O texto da T-43 e deste ADR que fala em "período comum" deve ser reescrito. Fonte: decisão do aluno, 05/12/2026 16h04. |
| 3.8 | Publicar as carteiras recalculadas em `gold_turma/carteira/` e reconstruir a silver com `--destino s3` | Não feito | Só com autorização expressa do aluno na mesma mensagem (AGENTS.md) | Aluno quer publicar a carteira própria (23651) e popular silver e gold no bucket (relato de 05/12/2026, 19h55). Conferir no PDF do projeto se a publicação é exigida e o nome do arquivo; tarefa e autorização pendentes. |
| 3.9 | Ranking entre coleções com períodos diferentes | Sem ranking; ordem por group_id | Só criar com regra de comparação definida (requisito novo) | |
| 3.10 | Perda máxima e "venceu" com 1 só dia de dados (coleção 23473) | Mostrados como calculados (0,00% e 0 / 1); dias observados exibidos | Decidir se há mínimo de dias | |
| 3.11 | Coleção com carteira desconhecida (23237) | Coleção inteira fora, como lacuna declarada (validação atômica da T-42) | Manter | Aceito como lacuna declarada (aluno, 05/12/2026 15h58). |

## 4. Perguntas para o professor (mentoria de 05/12)

1. Podemos ler, só para leitura, as carteiras ou as coleções de outros alunos no bucket, para montar o placar da turma? Em qual prefixo e formato?
2. A taxa de venda de 15% tem uma origem aceita, ou continua hipótese?
3. O contrato RF-13 das carteiras (colunas e `perda_maxima`) tem uma definição oficial da turma?
4. Qual das cinco carteiras representa a coleção no indicador de "menor perda máxima"?
5. Os dias sem coleta (23, 24, 26, 27 e 30/11) podem ficar como lacuna declarada?
6. A coleta fora do horário de 18h00 a 23h30 (execuções agendadas atrasadas) deve ser atribuída ao dia anterior, como no ADR-013?

## 4.1 Respostas da mentoria (05/12/2026, relato do aluno)

As perguntas 4 e 6 acima não aparecem no relato e seguem sem resposta; a numeração abaixo é a do relato.

1. Pode ler, somente leitura, as carteiras dos outros alunos no bucket. Prefixo não informado.
2. A taxa de venda de 15% tem origem aceita.
3. O contrato RF-13 e `perda_maxima` não têm definição oficial; manter a interpretação adotada.
4. Dias sem coleta (23, 24, 26, 27 e 30/11) podem ficar como lacuna declarada, por causa da troca de bucket.
5. A entrega segue o PDF do projeto; nada mais mudou.

## 5. Pendências de acabamento (não são decisões)

- Palavra "None" exibida nas células vazias das tabelas do placar (T-41).
- Seção "Estado atual (honesto)" do `AGENTS.md` está desatualizada.
- Caixas de seleção a decidir: T-14, T-38, T-39 (depois da validação real), T-31, T-32, T-34, T-01, T-28.

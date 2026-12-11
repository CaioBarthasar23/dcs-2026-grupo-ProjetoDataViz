# Validação ATAM

Esta análise usa cenários de seis partes e riscos registrados no plano, nos requisitos e nos ADRs existentes. Os estados descrevem as provas citadas; não encerram hipóteses ou decisões pendentes do aluno. Quando não há métrica documentada, a medida é indicada como **sem medida; validação pendente**.

## Cenários de qualidade

### Cenário ATAM 1 — atraso da coleta e lacunas de preço

- **Fonte do estímulo:** GitHub Actions e as fontes diárias descritas em `specs/plan.md`.
- **Estímulo:** uma execução agendada atrasa e ocorre fora da janela que permite coletar preços daquele dia.
- **Artefato:** workflow de coleta, `src/collector.py` e declaração de lacunas no README.
- **Ambiente:** agenda e atraso registrados em `docs/adr/ADR-008-agenda-diaria-tentativas-e-tempos-limite.md`; lacunas de novembro declaradas em `docs/evidencias/T-28_readme_pipeline.txt`.
- **Resposta:** conservar a ausência como lacuna, sem inventar preço; a regra de coleta de madrugada em ADR-013 só afeta execuções futuras e não recupera datas anteriores.
- **Medida da resposta:** teste de agenda/coletor e saída documental da lacuna; os cinco dias sem preço estão listados em `README.md` e `docs/adr/ADR-013-coleta-de-madrugada.md`. Avaliação: **parcial**, pois as lacunas permanecem.
- **Verificação e estado:** `tests/test_workflow_schedule.py`, `tests/test_collector.py`, `docs/evidencias/T-39_coleta_madrugada.txt`; **parcial**.
- **ADR relacionado:** `docs/adr/ADR-008-agenda-diaria-tentativas-e-tempos-limite.md`; `docs/adr/ADR-013-coleta-de-madrugada.md`.

### Cenário ATAM 2 — variação textual da PTAX e cotação por data

- **Fonte do estímulo:** API PTAX do Banco Central.
- **Estímulo:** o boletim de fechamento usa o rótulo `Fechamento PTAX`, ou uma cotação disponível tem data posterior ao preço.
- **Artefato:** interpretação do coletor e conversão ASOF em `src/fx_asof.py`.
- **Ambiente:** texto da fonte pode variar; o teste de RF-09 usa a semana de 09/10 a 13/10/2026 conforme `specs/spec.md` e `tests/test_fx_asof.py`.
- **Resposta:** reconhecer o fechamento, usar somente a última cotação até a data do preço e preservar nulo quando não existir cotação anterior.
- **Medida da resposta:** asserções de `tests/test_collector.py` e `tests/test_fx_asof.py`; resultado documentado em `docs/evidencias/T-10_asof.txt`. Avaliação: **atendido**.
- **Verificação e estado:** `tests/test_collector.py`, `tests/test_fx_asof.py`, `docs/evidencias/T-10_asof.txt`; **atendido**.
- **ADR relacionado:** `docs/adr/ADR-001-origem-do-codigo-existente.md`; `docs/adr/ADR-004-esquema-estrela-na-gold.md`.

### Cenário ATAM 3 — carga corretiva sem alterar a fonte bruta

- **Fonte do estímulo:** perda histórica de objetos brutos e necessidade de recuperação de preços públicos.
- **Estímulo:** uma data é recarregada depois da perda do raw original.
- **Artefato:** carga retroativa, chaves raw, cadastro retroativo da silver e README.
- **Ambiente:** objetos existentes são imutáveis; a carga fica no prefixo da coleção; arquivos retroativos do TCGCSV são instantâneos públicos, não capturas próprias do dia (`README.md`; `docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md`).
- **Resposta:** recusar sobrescrita, identificar os dias retroativos e não inventar valores nem cadastro histórico.
- **Medida da resposta:** testes de carga/prefixo e listagens registradas em `docs/evidencias/T-34_recarga_retroativa.txt`; para cadastro retroativo, a marca e quarentena estão na evidência T-35. Avaliação: **parcial** quanto à fidelidade histórica do instantâneo e do cadastro posterior.
- **Verificação e estado:** `tests/test_retroactive_load.py`, `tests/test_silver_retro_catalog.py`, `docs/evidencias/T-34_recarga_retroativa.txt`, `docs/evidencias/T-35_cadastro_retroativo.txt`; **parcial**.
- **ADR relacionado:** `docs/adr/ADR-002-chave-por-colecao-fonte-e-data.md`; `docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md`; `docs/adr/ADR-010-cadastro-retroativo-na-silver.md`.

### Cenário ATAM 4 — reconstruir e substituir somente derivados próprios

- **Fonte do estímulo:** aluno solicita reconstrução com silver/gold já existentes.
- **Estímulo:** o pipeline encontra objetos derivados existentes durante a reconstrução.
- **Artefato:** `src/pipeline.py`, persistência de derivados e backup local.
- **Ambiente:** simulação por padrão; gravação exige confirmação; substituição exige flags adicionais e escopo delimitado em `docs/adr/ADR-003-camadas-derivadas-e-reconstruiveis.md`.
- **Resposta:** simular sem escrita por padrão; na substituição autorizada, salvar o objeto anterior antes de gravar, recusar escopo indevido e não apagar raw.
- **Medida da resposta:** testes com armazenamento falso e saídas documentadas em `docs/evidencias/T-44_silver_gold_bucket.txt` e `docs/evidencias/T-46_substituicao_propria.txt`. Avaliação: **atendido** pelas provas registradas.
- **Verificação e estado:** `tests/test_pipeline_s3.py`, `tests/test_substituicao_propria.py`, `docs/evidencias/T-44_silver_gold_bucket.txt`, `docs/evidencias/T-46_substituicao_propria.txt`; **atendido**.
- **ADR relacionado:** `docs/adr/ADR-003-camadas-derivadas-e-reconstruiveis.md`; `docs/adr/ADR-014-perguntas-abertas-consolidadas.md`.

### Cenário ATAM 5 — dados ausentes e interpretação de métricas

- **Fonte do estímulo:** pessoa usuária consulta painéis e carteiras com histórico incompleto ou campos ausentes.
- **Estímulo:** a fonte não tem preço/PTAX/CDI para uma data, ou uma coleção tem histórico curto.
- **Artefato:** silver, conversão cambial, cálculos de carteira e dashboard.
- **Ambiente:** nulo não é zero; o período e a cobertura devem contextualizar comparações (`AGENTS.md`; `specs/spec.md`).
- **Resposta:** preservar nulos, exibir cobertura/lacunas e declarar limitações sem preencher a série.
- **Medida da resposta:** testes de silver, ASOF e painéis; limitações registradas em `README.md`: `quantidade_carregados` igual a 0 na P3 e drawdown de um dia em 0,00%. Para uma medida agregada de qualidade: sem medida; validação pendente. Avaliação: **parcial**.
- **Verificação e estado:** `tests/test_silver.py`, `tests/test_fx_asof.py`, `tests/test_dashboard_q3.py`, `tests/test_portfolio_returns.py`; `docs/evidencias/T-08_testes_silver.txt`, `docs/evidencias/T-23_dashboard_q3.txt`, `docs/evidencias/T-18_valor_carteiras.txt`; **parcial**.
- **ADR relacionado:** `docs/adr/ADR-004-esquema-estrela-na-gold.md`; `docs/adr/ADR-011-valor-das-carteiras-ao-longo-do-tempo.md`; `docs/adr/ADR-014-perguntas-abertas-consolidadas.md`.

### Cenário ATAM 6 — limite de escrita e proteção de credenciais

- **Fonte do estímulo:** processo local de publicação ou revisão de arquivos para o Git.
- **Estímulo:** uma chave aponta para outra coleção, uma escrita encontra colisão, ou um arquivo versionável contém valor de credencial.
- **Artefato:** controles de prefixo, publicador, workflow e scanner de arquivos.
- **Ambiente:** arquivos e workflow locais; esta validação não acessa bucket nem `.env`.
- **Resposta:** recusar escrita fora do prefixo, proteger substituições com backup e reprovar credenciais detectadas em código, docs, logs ou evidências.
- **Medida da resposta:** testes de isolamento/substituição e `tests/test_secrets_not_versioned.py`; evidências T-44 a T-46 e T-05. A verificação não demonstra todo o histórico Git nem estado externo atual; avaliação: **parcial** para RNF-04.
- **Verificação e estado:** `tests/test_prefix_isolation.py`, `tests/test_substituicao_propria.py`, `tests/test_secrets_not_versioned.py`; `docs/evidencias/T-05_segredos.txt`, `docs/evidencias/T-46_substituicao_propria.txt`; **parcial**.
- **ADR relacionado:** `docs/adr/ADR-002-chave-por-colecao-fonte-e-data.md`; `docs/adr/ADR-003-camadas-derivadas-e-reconstruiveis.md`.

## Sensibilidades e compromissos observados

- **Imutabilidade do raw versus correção:** a recuperação parte de arquivos públicos e não sobrescreve raw; isso preserva a origem, mas não transforma snapshot retroativo em captura própria (ADR-002 e ADR-009).
- **Agenda versus lacunas:** execuções atrasadas podem perder a janela de preço; a coleta de madrugada ajuda execuções futuras, mas não recupera os cinco dias de novembro já perdidos (ADR-008, ADR-013 e README).
- **Reconstrução versus substituição:** as camadas derivadas são reconstruíveis; substituir exige autorização, escopo fechado e backup local (ADR-003; evidências T-44 e T-46).
- **Cadastro posterior versus histórico observado:** a silver pode usar o cadastro disponível mais antigo para associar atributos, com marca explícita; mudanças passadas do catálogo não foram verificadas produto a produto (ADR-010 e ADR-005).
- **Taxa de venda versus comparação de cenários:** a taxa é parâmetro e 15% é o valor exibido; a origem foi relatada na mentoria, mas não há documento escrito (ADR-007 e README). **sem medida; validação pendente** de sensibilidade comparativa.
- **Limitações da apresentação:** JSON de exclusões na P1, rótulo extremo de eixo e capturas manuais estão descritos no README e em ADR-012; não há medida adicional além dos testes e capturas existentes.

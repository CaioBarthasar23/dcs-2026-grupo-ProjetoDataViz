# ADR-008 — Agenda diária, tentativas de reserva e tempos limite

- **Status:** aceito como hipótese, validação pendente. Registro posterior (10/12/2026): o agendamento e os tempos limite já estavam implementados (T-32); este ADR os registra. A confirmação do aluno é o commit deste arquivo.
- **Decisor:** CaioBarthasar23.
- **Requisitos:** RF-01, RF-03.

## Contexto
A série precisa de uma coleta por dia, respeitando a fonte: o TCGCSV atualiza por volta das 17h de Brasília, então a primeira tentativa não pode coincidir com essa atualização. O agendador do GitHub Actions atrasa execuções, e o cliente S3 não pode ficar preso em tentativas longas.

## Decisão
1. **Agenda.** O workflow `.github/workflows/coleta-diaria.yml` roda às 21h30, 22h30, 23h30 e 01h30 UTC (18h30, 19h30, 20h30 e 22h30 de Brasília) e pode ser disparado à mão. A primeira tentativa é a principal; as demais são reservas. Como o coletor é idempotente, as repetições não duplicam nada. A quantidade e os horários de reserva, e `timeout-minutes=5` do workflow, são **hipótese, validação pendente**.
2. **Trava do coletor.** `TCGCSV_HORA_MIN_BRT = 18` em `src/collector.py`: entre 06h e 18h de Brasília o coletor não grava preços, porque ainda seriam os do dia anterior. A coleta de madrugada está no ADR-013.
3. **Tempos limite do cliente S3** (`src/collector.py`): `S3_CONNECT_TIMEOUT_SECONDS = 5`, `S3_READ_TIMEOUT_SECONDS = 15`, `S3_MAX_ATTEMPTS = 2` (modo `standard`). São **hipótese, validação pendente**: não foram calibrados por medição. Conferidos por `tests/test_s3_timeouts.py` (2 testes; evidência em `docs/evidencias/T-32_timeouts.txt`).
4. As chamadas HTTP às fontes externas usam `http_get` com 3 tentativas e tempo limite de 30 s; isso já existia e não foi alterado pela T-32.

## Observação dos atrasos do agendador
O GitHub atrasa execuções agendadas, em geral por 4 a 7 horas. Uma execução atrasada que cai depois da meia-noite de Brasília usa a data do dia seguinte e ignora os preços. Entre 22 e 30/11/2026 isso deixou 23, 24, 26, 27 e 30/11 sem preço (README e `docs/evidencias/T-28_lacunas_coleta.txt`). O preço de um dia passado não pode ser recuperado; a PTAX foi recuperada com `backfill-ptax`.

## Alternativas descartadas
- Execução manual: não garante a frequência diária.
- Um único horário perto das 17h: coincidiria com a atualização do TCGCSV.

## Consequências
- Idempotência: repetir a coleta é seguro.
- Os valores de tempo limite e tentativas podem mudar sem alterar o contrato dos dados.

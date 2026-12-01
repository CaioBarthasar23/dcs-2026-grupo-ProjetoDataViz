# Cartas Pokémon como Ativo de Coleção

## Coleção escolhida

**SSP: SV08: Surging Sparks** (groupId **23651**, lançamento 08/11/2024).

Categoria Pokémon no TCGplayer (categoryId 3). Escolha declarada em 31/10/2026. Projeto individual; responsável: CaioBarthasar23 (pendente de confirmação do professor).

## Estado das entregas (01/12/2026)

| Parte | Estado |
|---|---|
| Coleta diária (GitHub Actions) | funcionando, com lacunas declaradas abaixo |
| Silver (contrato da turma) | pronta; a silver local foi reconstruída em 01/12/2026 a partir do bruto e vai de 31/10 a 29/11/2026 (26 dias com preço) |
| Gold persistido e pipeline único (T-27) | **não feito**; o dashboard lê a silver local direto |
| Dashboard, pergunta 1 (T-20) | feito: ranking por variação percentual com decomposição |
| Dashboard, perguntas 2, 3, 4 e 5 (T-21 a T-24) | **não feito** |
| Painel das carteiras e placar da turma (T-25, T-26) | **não feito** |
| Valor das cinco carteiras (T-18) | calculado localmente até 21/11; **recálculo até 29/11 e publicação em `tcg/gold_turma/carteira/` pendentes** |

## Como rodar o coletor

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # preencha; o .env nunca vai para o repositório
```

| Comando | O que faz |
|---|---|
| `python -m src.collector collect` | Coleta TCGCSV (produtos e preços), PTAX e CDI e grava o bruto. Pode rodar mais de uma vez no dia: o que já existe não é regravado. |
| `python -m src.collector upload` | Sobe para o MinIO o bruto gravado em disco local, sem sobrescrever nada. |
| `python -m src.collector check` | Lista as coleções já ocupadas em `raw/tcgplayer/` no MinIO. |
| `python -m src.collector backfill-ptax --de AAAA-MM-DD --ate AAAA-MM-DD` | Coleta retroativa só da PTAX (registro público por data). Grava no bucket; só com autorização. |
| `python -m pytest` | Testes de unidade. |

`STORAGE=local` (padrão) grava em `data_local/`. `STORAGE=s3` grava direto no data lake da turma (RustFS).
O `S3_ENDPOINT` é `https://s3.afonsolelis.tech` (a API S3), não o link do console. Região `us-east-1`, endereço em estilo path, bucket `tcg`. A chave de acesso fica só no `.env` e nos secrets do GitHub, nunca no repositório.

## Regras que o coletor segue

- **Bruto imutável.** Nenhum objeto em `raw/` é sobrescrito ou apagado. O coletor confere se a chave existe antes de gravar, e o armazenamento local abre o arquivo em modo exclusivo.
- **Horário.** O TCGCSV atualiza por volta de 20h UTC (17h em Brasília). Antes das 18h de Brasília o coletor se recusa a gravar os preços, porque eles ainda seriam os do dia anterior. Agende para 18h30 de Brasília ou depois.
- **Data da coleta.** A chave `data=` é a data de Brasília no momento da execução.
- **PTAX.** Só grava se o boletim de Fechamento já saiu. Depois das 15h, uma resposta vazia é gravada como "sem boletim" (fim de semana ou feriado).
- **CDI.** Grava a janela dos últimos 10 dias, porque a taxa de um dia útil só aparece na manhã seguinte.
- **Falhas isoladas.** Se uma fonte falhar, as outras continuam. O comando termina com código 1 se alguma deu erro.
- **Identificação.** Toda requisição leva `User-Agent` próprio e há pausa de 150 ms entre chamadas (o TCGCSV pede no mínimo 100 ms).

## Agendamento (GitHub Actions)

O workflow `.github/workflows/coleta-diaria.yml` tem quatro agendamentos por dia: 18h30, 19h30, 20h30 e 22h30 de Brasília (21h30, 22h30, 23h30 e 01h30 UTC). Como o coletor é idempotente, as repetições não duplicam nada.

**Limitação observada:** o GitHub atrasa execuções agendadas, em geral por 4 a 7 horas. Uma execução atrasada que cai depois da meia-noite de Brasília usa a data do dia seguinte e ignora os preços (ainda não saíram), e o dia anterior fica sem preço. Entre 22 e 30/11 só quatro noites (22, 25, 28 e 29/11) tiveram coleta de preço, e a de 25/11 foi um disparo manual (ver Lacunas). Enquanto o agendamento não for ajustado, a coleta noturna é conferida à mão e, se faltar, disparada em Actions → coleta-diaria → Run workflow depois das 18h e antes da meia-noite.

Secrets necessários (Settings → Secrets and variables → Actions): `S3_ENDPOINT`, `S3_ACCESS_KEY` e `S3_SECRET_KEY`. Sem eles, o workflow grava só em disco e guarda o bruto como artifact por 90 dias, para nenhum dia da série se perder.

## Estrutura gravada

```
raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/products.json
raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/prices.json
raw/bcb_ptax/group_id=23651/data=AAAA-MM-DD/cotacao.json
raw/bcb_cdi/group_id=23651/data=AAAA-MM-DD/cdi.json
```

## Lacunas na série

Dia sem coleta fica como lacuna; nunca é preenchido com dado inventado (nulo não é zero). O preço de um dia passado **não pode ser recuperado**: `collect` coleta só o dia corrente. Só a PTAX tem recuperação retroativa (`backfill-ptax`), por ser um registro público por data. Provas em `docs/evidencias/T-28_lacunas_coleta.txt`.

| Data | O que faltou | Motivo |
|---|---|---|
| 31/10 a 11/11 | `products.json` (cadastro de produtos); os preços foram coletados | o cadastro não foi coletado nesses dias; 5.434 linhas de preço ficaram em quarentena até o cadastro retroativo (T-35, `docs/evidencias/T-35_cadastro_retroativo.txt`) |
| 23, 24, 26, 27 e 30/11 | preços das cartas | nenhuma execução dentro da janela de coleta (depois das 18h de Brasília e antes da meia-noite); as execuções atrasadas seguintes usaram a data do dia seguinte e ignoraram os preços. Confirmado pela silver, que tem partições de preço em 22, 25, 28 e 29/11 e não nessas datas |
| 23, 24, 26, 27 e 30/11 | PTAX no momento da coleta | pelo mesmo motivo; **recuperada em 01/12/2026** com `backfill-ptax` (cinco objetos `gravado`; 25, 28 e 29/11 já existiam) |
| 25/11 | nada: coletado | agendamentos da noite não rodaram a tempo; coleta por disparo manual às 23h21 de Brasília |
| 28 e 29/11 | nada: coletados | as partições de preço existem na silver; as execuções agendadas só chegaram perto da meia-noite |

A PTAX não existe em fins de semana e feriados (por exemplo 20/11); isso não é lacuna de coleta, e o câmbio usa a última PTAX conhecida (ASOF). Antes da recuperação, os preços de 28 e 29/11 seriam convertidos pela PTAX de 25/11; agora usam a de 27/11 (compra 5,5424). Os objetos recuperados têm `LastModified` posterior à data; vale a data da chave. Também há produtos sem raridade no cadastro (25 dos 452 produtos válidos por dia, segundo a T-35).

**Silver local:** o dashboard lê `data_local/silver`, reconstruída por `python -m src.silver rebuild --fonte s3 --destino local` (lê o bucket e grava só em `data_local/`, fora do Git). Reconstruída em 01/12/2026, vai de 31/10 a 29/11/2026; o que for coletado depois só aparece após nova reconstrução.

## Regras de dados e carteiras

- `raw/` é imutável; silver e gold são derivadas e reconstruíveis a partir do bruto.
- Câmbio: última PTAX de fechamento conhecida, nunca posterior ao dia do preço (ASOF). Compra usa PTAX de venda; liquidação usa PTAX de compra.
- Filtros de preço mínimo são em dólar (acima de US$ 1 na pergunta 1, estritamente). Code Card fica fora das perguntas 1, 3 e 4.
- A escolha das cartas das carteiras usa só dados do primeiro dia.
- Carteiras de R$ 1.000 em 31/10/2026, valores em 21/11/2026 calculados localmente por `src/valor_carteiras.py`. A taxa de venda de 15% é **hipótese, validação pendente** (ADR-007). **Os valores abaixo são um retrato de 21/11:** a PTAX de compra passou de 5,8883 (19/11) para 5,5424 (27/11), então eles mudam no recálculo até 29/11.

| Carteira | Valor em 31/10 | Valor em 21/11, sem taxa | Com taxa de 15% (31/10 → 21/11) |
|---|---:|---:|---|
| `selado` | R$ 999,93 | R$ 1.069,15 | R$ 902,46 → R$ 961,64 |
| `cesta_raras` | R$ 999,95 | R$ 1.051,72 | R$ 918,82 → R$ 963,28 |
| `propria` | R$ 999,92 | R$ 1.079,51 | R$ 891,37 → R$ 959,29 |
| `dolar` | R$ 999,89 | R$ 1.086,16 | igual (a taxa vale só nas posições de cartas) |
| `cdi` | R$ 1.000,00 | R$ 1.006,62 | igual |

As regras estão em `docs/adr/` (ADR-005, ADR-006, ADR-007, ADR-011) e todas as que não vêm da especificação são hipótese, validação pendente.

## Dashboard

Pergunta 1: as 10 maiores altas e as 10 maiores quedas por **variação percentual** entre o primeiro e o último dia, com decomposição em efeito da carta, efeito do câmbio e efeito cruzado; em US$, câmbio e cruzado "não se aplicam". Mostra `product_id`, imagem e link do TCGplayer e declara as exclusões por motivo. Decisões e limitações em `docs/adr/ADR-012-dashboard-da-pergunta-1.md`.

```
pip install -r requirements-gold.txt
python -m streamlit run dashboard/app.py
```

## Observações sobre o bruto

Se algum dia for gravado em disco local e enviado ao MinIO depois, o `LastModified` do objeto será posterior à data da coleta. A data correta é a da chave (`data=`).

## Documentação

`docs/` tem a persona, os objetivos, os ADRs, as evidências (`docs/evidencias/`, incluindo `T-28_lacunas_coleta.txt`) e o registro de prompts (`docs/prompts.md`); `specs/` tem a especificação, o plano e as tarefas.

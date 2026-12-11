# Cartas Pokémon como Ativo de Coleção

Projeto individual de engenharia de dados e visualização (SDD, Spec-Driven Development). Coleção analisada: **SSP: SV08: Surging Sparks** (`group_id` **23651**, lançamento 08/11/2024), categoria Pokémon no TCGplayer (categoryId 3), escolha declarada em 31/10/2026. Responsável: CaioBarthasar23.

O projeto coleta todo dia os preços das cartas (TCGplayer, via TCGCSV), a PTAX e o CDI (Banco Central), guarda o dado bruto no bucket da turma, deriva as camadas silver e gold, responde a cinco perguntas em um dashboard (com alternador R$/US$) e calcula o desafio das cinco carteiras de R$ 1.000.

## Estado das entregas (10/12/2026)

| Parte | Estado |
|---|---|
| Coleta diária (GitHub Actions) | funcionando, com lacunas declaradas abaixo |
| Bruto (`raw/`) | imutável, no bucket `tcg`, prefixo `group_id=23651` |
| Silver (contrato da turma) | no bucket e reconstruível a partir do bruto; publicada em 07/12/2026, com preços de 31/10 a 06/12/2026 |
| Gold (seis tabelas) e pipeline único (T-27, T-44, T-46) | no bucket; `python -m src.pipeline` reconstrói silver e gold e, com autorização, substitui só os derivados da própria coleção, com backup local |
| Dashboard: cinco perguntas, painel das carteiras e placar da turma (T-20 a T-26, T-43) | feito; entrada única com identidade visual e narrativa (T-41) |
| Carteiras (T-17, T-18, T-25, T-42, T-45) | calculadas e publicadas em `gold_turma/carteira/group_id=23651/carteira.parquet` (contrato RF-13) |
| Testes | `python -m pytest` na pasta do projeto: suíte completa passando (a saída real fica em `docs/evidencias/`) |

As tarefas e seus critérios estão em `specs/tasks.md`; cada tarefa concluída tem evidência em `docs/evidencias/`.

## Arquitetura em camadas

```
TCGCSV (preços)  BCB (PTAX)  BCB (CDI)
        \            |          /
         v           v         v
   raw/   (JSON, imutável, uma partição por dia: data=AAAA-MM-DD)
         |   python -m src.silver rebuild
         v
   silver/  (Parquet tipado e validado; registro inválido vai para quarentena)
         |   python -m src.gold build
         v
   gold/    (fatos e dimensões em Parquet)  +  gold_turma/carteira/ (resultado das carteiras)
         |
         v
   dashboard (Streamlit)
```

Chaves no bucket (o nome do bucket, `tcg`, não faz parte da chave):

```
raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/products.json
raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/prices.json
raw/bcb_ptax/group_id=23651/data=AAAA-MM-DD/cotacao.json
raw/bcb_cdi/group_id=23651/data=AAAA-MM-DD/cdi.json
silver/<tabela>/group_id=23651/...            tabelas: colecao, produto, preco_diario, cambio_diario, cdi_diario
gold/group_id=23651/<tabela>.parquet          tabelas: fato_preco_diario, dim_produto, dim_colecao, dim_data, dim_acabamento, fato_cambio_diario
gold_turma/carteira/group_id=23651/carteira.parquet
```

## Instalação e configuração

```bash
cd projeto_final
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # coletor
pip install -r requirements-gold.txt     # silver, gold, pipeline e dashboard
cp .env.example .env                     # preencha; o .env nunca vai para o repositório
```

`STORAGE=local` (padrão) grava em `data_local/`; `STORAGE=s3` grava direto no data lake da turma (RustFS). O `S3_ENDPOINT` é a API S3, não o link do console; região `us-east-1`, endereço em estilo path, bucket `tcg`. A chave de acesso fica só no `.env` e nos secrets do GitHub, nunca no repositório, em evidência, em log ou em prompt.

Comandos que usam o bucket carregam o `.env` só dentro de um subshell:

```bash
( set -a; . ./.env; set +a; python -m src.pipeline rebuild --fonte s3 --destino s3 )
```

## Comandos

### Coletor

| Comando | O que faz |
|---|---|
| `python -m src.collector collect` | Coleta TCGCSV (produtos e preços), PTAX e CDI e grava o bruto. Idempotente: o que já existe não é regravado. |
| `python -m src.collector upload` | Sobe para o bucket o bruto gravado em disco local, sem sobrescrever nada. |
| `python -m src.collector check` | Lista as coleções já ocupadas em `raw/tcgplayer/` no bucket (somente leitura). |
| `python -m src.collector backfill-ptax --de AAAA-MM-DD --ate AAAA-MM-DD` | Coleta retroativa só da PTAX. Grava no bucket; só com autorização expressa. |

Regras do coletor: o bruto é imutável (a chave é conferida antes de gravar e o disco local abre o arquivo em modo exclusivo); a chave `data=` é a data de Brasília; o TCGCSV tem trava de horário (`TCGCSV_HORA_MIN_BRT = 18` em `src/collector.py`): entre 06h e 18h de Brasília os preços não são gravados, porque ainda seriam os do dia anterior; a coleta de madrugada está descrita no ADR-013 (`--forcar` ignora a trava e **não** deve ser usado na série real); a PTAX só é gravada se o boletim de Fechamento já saiu (fim de semana e feriado ficam como "sem boletim"); o CDI grava a janela dos últimos 10 dias; se uma fonte falhar, as outras continuam e o comando termina com código 1; toda requisição leva `User-Agent` próprio e há pausa de 150 ms entre chamadas.

Agendamento: o workflow `.github/workflows/coleta-diaria.yml` roda às 18h30, 19h30, 20h30 e 22h30 de Brasília (21h30, 22h30, 23h30 e 01h30 UTC) e pode ser disparado à mão em Actions → coleta-diaria → Run workflow. O GitHub costuma atrasar execuções agendadas por horas; como o coletor é idempotente, as repetições não duplicam nada. Secrets necessários: `S3_ENDPOINT`, `S3_ACCESS_KEY` e `S3_SECRET_KEY` (sem eles o workflow grava só em disco e guarda o bruto como artifact).

### Silver, gold e pipeline

`python -m src.pipeline rebuild` reconstrói silver e gold a partir do bruto. **Por padrão apenas simula**: mostra o que criaria, substituiria ou deixaria inalterado, sem gravar.

| Comando | O que faz |
|---|---|
| `python -m src.pipeline rebuild --fonte s3 --destino local` | Simula, lendo o bruto do bucket. |
| `python -m src.pipeline rebuild --fonte s3 --destino local --gravar` | Grava silver e gold só em `data_local/` (fora do Git). É o que o dashboard lê. |
| `python -m src.pipeline rebuild --fonte s3 --destino s3` | Simula a gravação no bucket e informa criados, substituídos e inalterados por tabela. |
| `python -m src.pipeline rebuild --fonte s3 --destino s3 --gravar --confirmar-escrita-s3` | Grava no bucket **objetos novos**. Recusa qualquer chave que já exista. |
| `python -m src.pipeline rebuild --fonte s3 --destino s3 --gravar --confirmar-escrita-s3 --substituir-proprios` | Além de criar, **substitui** derivados já existentes da coleção própria (T-46). |

Guardas da substituição (`--substituir-proprios`): exige `--gravar`, `--confirmar-escrita-s3`, fonte e destino `s3`; escopo fechado (as tabelas da silver, as seis da gold e a chave exata da carteira do `group_id=23651`); qualquer chave de `raw/`, de outro `group_id` ou fora da lista é recusada antes de qualquer escrita; o conteúdo anterior de cada objeto substituído é salvo antes do primeiro `put` em `data_local/backup_bucket/<AAAAMMDD-HHMMSS>/<chave>`; **nada é apagado** no bucket e o bruto nunca é escrito. Objetos que o pipeline não produz (órfãos) ficam intocados (ADR-014).

Os comandos de cada camada também funcionam separados: `python -m src.silver rebuild --fonte ... --destino ...` e `python -m src.gold build --fonte ... --destino ...`.

### Carteiras

```bash
python -m src.publicar_carteira publicar                                   # simula (padrão)
python -m src.publicar_carteira publicar --gravar --confirmar-escrita-s3   # cria a carteira
python -m src.publicar_carteira publicar --gravar --confirmar-escrita-s3 --substituir-proprios   # substitui a própria
```

Grava somente `gold_turma/carteira/group_id=23651/carteira.parquet`, com as seis colunas do contrato RF-13 (`data`, `group_id`, `carteira`, `valor_brl`, `retorno_acumulado`, `taxa_venda`). A substituição recusa regressão: data final anterior, menos linhas que a já publicada ou qualquer data já publicada ausente na nova carteira. Antes de gravar, a simulação informa criadas, substituídas e inalteradas.

### Dashboard

```bash
python -m streamlit run dashboard/app_home.py
```

Entrada única com navegação entre sete telas: **Início**, Pergunta 1 (valorização), Pergunta 2 (selados e cartas), Pergunta 3 (comparação com a turma), Pergunta 4 (concentração), Pergunta 5 (retorno e risco), **Carteiras** e **Placar da turma**. Cada tela também roda sozinha (`dashboard/app.py`, `app_p2.py` a `app_p5.py`, `app_carteiras.py`, `app_placar.py`). O dashboard lê `data_local/` (ver "Dados do dashboard"). Cada tela segue a ordem pergunta, achado, gráfico e limite do dado; o texto do achado é gerado a partir dos números calculados, nunca digitado.

Identidade visual (hipótese de apresentação, validação pendente): paleta do Manual de Identidade Visual do Mackenzie v3 (vermelho `#EB0029`, branco, preto e cinzas derivados da tabela de tons), concentrada em `dashboard/visual.py` e espelhada em `.streamlit/config.toml`. A fonte Roboto, recomendada pelo manual para a internet, só aparece onde estiver instalada; o fallback é sans-serif.

### Testes

```bash
python -m pytest        # suíte completa, sem rede e sem bucket
```

## Dados do dashboard

O dashboard lê `data_local/`, que não vai para o Git. Para atualizá-lo com o que foi coletado depois:

```bash
( set -a; . ./.env; set +a; python -m src.pipeline rebuild --fonte s3 --destino local --gravar )
```

Esse comando lê o bucket e grava só em disco local. Nada é escrito no bucket.

## Regras de dados

- `raw/` é imutável; silver e gold são derivadas e reconstruíveis a partir do bruto.
- Nulo não é zero. Dia sem coleta é lacuna declarada, nunca preenchido, interpolado ou copiado de outro dia.
- Câmbio: última PTAX de fechamento conhecida, nunca posterior ao dia do preço (ASOF). Compra de carta usa a PTAX de venda; liquidação usa a PTAX de compra (ADR-006, ADR-007). A PTAX não existe em fim de semana e feriado; isso não é lacuna de coleta.
- Filtros de preço mínimo são em dólar (acima de US$ 1 na pergunta 1, estritamente). Code Card fica fora das perguntas 1, 3 e 4.
- A escolha das cartas das carteiras usa só dados do primeiro dia (ADR-005).
- Nunca escrever no prefixo de outra coleção e nunca apagar objeto do bucket.

## Carteiras de R$ 1.000

Capital inicial de R$ 1.000 em 31/10/2026, cinco carteiras: `selado`, `cesta_raras`, `propria`, `dolar` e `cdi`. Regras em `docs/adr/` (ADR-005, ADR-006, ADR-007 e ADR-011). Valores em 06/12/2026, **sem taxa de venda**, a partir do painel (retrato: mudam a cada nova coleta e serão atualizados na publicação final):

| Carteira | Valor em 06/12/2026, sem taxa |
|---|---:|
| `selado` | R$ 1.066,90 |
| `cesta_raras` | R$ 1.064,03 |
| `propria` | R$ 1.043,92 |
| `dolar` | R$ 1.050,10 |
| `cdi` | R$ 1.011,23 |

A variante com taxa de venda de 15%, que incide só nas posições de cartas e selados (`dolar` e `cdi` não pagam taxa), aparece no painel e no placar. A origem do número foi aceita pelo professor na mentoria de 05/12/2026 (relato do aluno; ADR-007 e ADR-014, item 3.5), e as telas exibem o rótulo "origem: professor, mentoria de 05/12/2026" (T-47). Não há documento escrito que a comprove.

## Lacunas na série

Dia sem coleta fica como lacuna. O preço de um dia passado **não pode ser recuperado**: `collect` coleta só o dia corrente. Só a PTAX tem recuperação retroativa (`backfill-ptax`), por ser registro público por data. Provas em `docs/evidencias/T-28_lacunas_coleta.txt`.

| Data | O que faltou | Motivo |
|---|---|---|
| 31/10 a 11/11 | `products.json` (cadastro de produtos); os preços foram coletados | o cadastro não foi coletado nesses dias; as linhas ficaram em quarentena até o cadastro retroativo (T-35, ADR-010, `docs/evidencias/T-35_cadastro_retroativo.txt`) |
| 23, 24, 26, 27 e 30/11 | preços das cartas | nenhuma execução dentro da janela de coleta; as execuções atrasadas usaram a data do dia seguinte e ignoraram os preços (ADR-013 trata a coleta de madrugada) |
| 23, 24, 26, 27 e 30/11 | PTAX no momento da coleta | mesma causa; **recuperada em 01/12/2026** com `backfill-ptax` |

**Dias retroativos de preços (T-34, ADR-009):** depois da perda do cluster, os preços dos primeiros dias da série foram recarregados do arquivo público diário do TCGCSV (15 dias retroativos, sem `products.json`). O preço retroativo é o instantâneo desse arquivo, não a coleta própria do dia. A lista exata, as listagens do bucket e o resultado estão em `docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md` e em `docs/evidencias/T-34_recarga_retroativa.txt`.

No período de 31/10 a 06/12/2026 são 37 dias corridos e **32 dias com preço**; os cinco sem preço são os de novembro acima. Também há produtos sem raridade no cadastro (25 dos 452 produtos válidos por dia, segundo a T-35).

## Limitações conhecidas

- **Taxa de 15%:** origem aceita pelo professor (mentoria de 05/12/2026, relato do aluno), sem documento escrito.
- **`quantidade_carregados` da pergunta 3 mostra 0 em todas as linhas:** é produzido por `calcular_comparacao_colecoes` (`src/comparacao_colecoes.py`, linhas 218 a 248), já existia antes da T-41 e não foi alterado. Pendência de cálculo.
- **Perda máxima com poucos dias:** coleção com um único dia de histórico mostra 0,00% (drawdown de um dia). Pendência de cálculo já registrada.
- **Pergunta 1:** o bloco de decomposição das exclusões aparece como JSON e mistura unidades (ADR-012).
- **Eixo dos gráficos:** o último rótulo de data pode não aparecer no extremo direito; o ponto está desenhado e nenhum dado é afetado.
- **Capturas da T-41** foram feitas à mão (janela maximizada, zoom de 67%, sem tamanho exato em pixels); a comparação visual é qualitativa.
- **Perguntas abertas consolidadas** (órfãos, publicação, critérios do placar etc.) estão no ADR-014.

## Documentação

`docs/` tem a persona, os objetivos, os ADRs (`docs/adr/`), as evidências por tarefa (`docs/evidencias/`) e o registro dos prompts usados (`docs/prompts.md`). `specs/` tem a especificação (`spec.md`), o plano (`plan.md`) e as tarefas (`tasks.md`). Regras para agentes de código em `AGENTS.md`.

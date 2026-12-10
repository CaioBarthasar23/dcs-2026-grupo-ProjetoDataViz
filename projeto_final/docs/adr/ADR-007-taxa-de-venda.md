# ADR-007 — Taxa de venda de 15% na liquidação das carteiras

- **Status:** aceito; origem do número aceita pelo professor (mentoria de 05/12/2026, relato do aluno); falta o documento escrito que a comprove.
- **Data:** 22/11/2026.
- **Responsável:** CaioBarthasar23.

## Contexto

A liquidação das carteiras (RF-13 e RF-14, tarefa T-30) aplica uma taxa de venda ao valor de mercado dos itens. O aluno decidiu em 22/11/2026 manter 15%. Relacionado: ADR-005 (seleção das carteiras).

## Decisão
A taxa de venda é o parâmetro `taxa_venda`, com valor padrão de 0,15 (15%), aplicado ao valor de mercado dos itens na liquidação: `unidades × market_price × (1 − taxa_venda) × PTAX de compra + caixa`. O valor usado vai na coluna `taxa_venda` do contrato da gold.

## Origem do número (origem: professor, mentoria de 05/12/2026)
Os 15% são uma aproximação, não uma taxa observada. Base: tabela de taxas do TCGplayer, página https://help.tcgplayer.com/hc/en-us/articles/201357836-Fees, consultada em 22/11/2026:
- Vendedor Marketplace (níveis 1–4): comissão de 10,75% do subtotal, limitada a US$ 75 por produto.
- Vendedor Pro: comissão de 9,25% mais taxa Pro de 2,5%.
- Processamento do pagamento (doméstico): 2,5% do total do pedido mais US$ 0,30 por pedido.

Taxa efetiva calculada sobre o preço dos itens (sem frete e sem imposto), para o que as carteiras compram:
- ETB de US$ 119,88: 13,5% (nível 1–4) e 14,5% (Pro).
- Cesta de 10 cartas (US$ 99,78) vendida num único pedido: 13,6% e 14,6%.
- Cada carta em pedido separado: de 15,5% a 17,1% (nível 1–4), por causa dos US$ 0,30 fixos.

Os 15% ficam no meio dessa faixa (13,5% a 18%) e servem como valor redondo conservador.

## Limites
- A leitura da página foi automática; conferir os números na página antes de citá-los como fonte.
- A página registra mudanças de taxas em junho de 2026 sem informar os valores novos.
- Não está definido se o vendedor seria nível 1–4 ou Pro.
- Frete e comissão sobre frete, imposto de renda sobre ganho de capital e custos de câmbio no Brasil não estão no modelo.
- Não está confirmado que um vendedor no Brasil teria estas taxas.

## Consequências
- A taxa é parâmetro: o resultado das carteiras muda com ela. Prevê-se rodar a análise também com 10% e 20% para mostrar a sensibilidade.

## Adendo de 24/11/2026 — taxa nas carteiras `dolar` e `cdi` e na sobra

Decisão do aluno CaioBarthasar23, na confirmação do plano da T-18 (`src/valor_carteiras.py`, evidência em `docs/evidencias/T-18_valor_carteiras.txt`). O ADR original e o RF-13 definiam a taxa para as posições, mas não para `dolar`, `cdi` e a sobra em caixa.

- A taxa de venda incide só nas posições de carta e selado. A sobra em caixa não é vendida e continua rendendo CDI sem taxa; as carteiras `dolar` e `cdi` não pagam taxa.
- Consequência: para `dolar` e `cdi`, os valores com taxa e sem taxa são iguais.
- Hipótese, validação pendente. Registro completo das regras da T-18 em ADR-011.

## Adendo — origem da taxa de venda de 15% (05/12/2026)

- **Fonte:** mentoria de 05/12/2026, relato do aluno (sem ata): o professor informou que a taxa de venda de 15% tem origem aceita.
- **Efeito:** a taxa de 15% sobre a venda de cartas e selados deixa de ser tratada como hipótese sem origem. O rótulo passa a ser "origem: professor, mentoria de 05/12/2026".
- **Limite:** não há documento ou ata que comprove; o aluno deve anexar a evidência (mensagem, ata ou registro) quando houver. Nenhum cálculo muda por este adendo.
- **Atualização (T-47, 10/12/2026):** o rótulo "hipótese, validação pendente" ligado à taxa de 15% foi trocado, nas telas Carteiras e Placar e nos testes, por "origem: professor, mentoria de 05/12/2026" (constante `ROTULO_ORIGEM_TAXA` em `dashboard/visual.py`). Evidências anteriores à T-47 mantêm o rótulo antigo, por serem registro histórico. A origem é a mentoria de 05/12/2026, por relato do aluno; não há documento escrito (ADR-014, item 3.5).

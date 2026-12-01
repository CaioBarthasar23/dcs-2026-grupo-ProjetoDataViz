# ADR-013 — Atribuição da data na coleta de madrugada

## Status

Confirmado pelo aluno (CaioBarthasar23) em 01/12/2026.

## Data

01/12/2026

## Responsável

CaioBarthasar23

## Contexto

Os runs agendados para 21:30, 22:30, 23:30 e 01:30 UTC equivalem a 18:30, 19:30, 20:30 e 22:30 em Brasília. Entre 22/11 e 01/12/2026 foram observados atrasos de 4 a 7 horas, e alguns runs passaram da meia-noite de Brasília. O coletor atual atribui `data=` à data local da execução e ignora TCGCSV antes das 18h.

Hipótese, validação pendente: o TCGCSV publica preços uma vez por dia por volta das 17h de Brasília; portanto, uma execução entre meia-noite e 05h59 ainda poderia obter o preço publicado na tarde/noite anterior. Os dados observados não provam essa cadência. O ADR-009 informa que o horário de geração dos arquivos não é divulgado e que a igualdade entre o arquivo público e a captura própria foi conferida apenas em 12/11/2026.

## Decisão proposta

Entre 00h00 e 05h59 de Brasília, `products.json`, `prices.json`, PTAX e CDI usam a data local do dia anterior como data-alvo. Os dois objetos do TCGCSV sempre usam a mesma data-alvo. Entre 06h00 e 17h59, as chamadas de TCGCSV continuam ignoradas e PTAX/CDI continuam usando a data corrente. A partir de 18h00, todas as fontes usam a data corrente.

Uma chave bruta que já existe continua resultando em `ja existia` e não é sobrescrita. Para a PTAX da data anterior, só se grava uma resposta que contenha boletim de fechamento; sem boletim, a chave permanece ausente. A consulta e a chave do CDI seguem a data-alvo. A opção `--forcar` permanece inalterada como exceção de teste e não deve ser usada na série real.

Esta decisão não recupera retrospectivamente dias sem preço. As lacunas de 23, 24, 26, 27 e 30/11/2026 permanecem declaradas; a regra só afeta execuções futuras.

## Alternativa rejeitada

Estender a janela até 16h59 e gravar preço somente após verificar a publicação mais recente seria mais conservador, mas depende de uma fonte de verificação disponível. A única GET autorizada para `https://tcgcsv.com/tcgplayer/3/23651/last-updated.txt` retornou HTTP 404. Essa alternativa é rejeitada por falta de fonte de verificação; não foi implementada nem validada por outra chamada de rede.

## Consequências

- A janela de madrugada reduz a chance de perder o dia anterior quando um run atrasado ainda ocorre antes das 06h.
- A hipótese sobre a cadência da fonte permanece pendente e não deve ser descrita como fato.
- O workflow não é alterado. O teste existente verifica os horários atualmente configurados.
- O workflow cita ADR-008 como origem de hipóteses sobre timeout e faixa adicional; não existe ADR-008 em `docs/adr/`. Esta observação não cria nem substitui esse ADR.

## Requisitos relacionados

- RF-01 e RF-02 — gravar as respostas associadas à data-alvo sem sobrescrever dados existentes.
- RF-04 — preservar e declarar dias sem coleta como lacunas.
- RNF-01 — manter dados ausentes como nulos, sem inventar valores.

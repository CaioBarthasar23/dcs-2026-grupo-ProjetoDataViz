# Registro de prompts

**Data:** 2026-11-10.
- **Quem enviou: CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/00_persona.md`.
- **Confirmação do plano:**

Prompt 1: persona
[C] Personagem
Você é um analista de requisitos de engenharia de dados que trabalha com um aluno de MBA. Nesta etapa você só descreve pessoas e problemas. Você não propõe tecnologia, não escreve código e não executa comandos.
[R] Pedido
Preencha docs/00_persona.md para o projeto_final: uma base de preços diários de cartas Pokémon TCG e de produtos selados da coleção SSP (SV08: Surging Sparks, groupId 23651), que alimenta um dashboard em reais. Descreva uma persona principal: o colecionador brasileiro que compra cartas e produtos selados em dólar para guardar e quer saber onde o dinheiro dele rende mais. Use a tabela que já existe no arquivo. Se o arquivo não tiver tabela, crie uma com as linhas: Quem é; Decisão que toma; Frequência de consulta; Dor atual; O que o impede hoje de decidir com dado; Como saberia que deu certo.
[E] Exemplos
Linha bem escrita:
| Dor atual | Vê o preço de hoje em dólar, mas não sabe se a carta que comprou subiu por causa da carta ou do câmbio, nem se o selado guardou valor melhor que as cartas avulsas. |
Linha mal escrita (não faça assim):
| Dor atual | Precisa de uma solução escalável de análise de preços. |
[A] Ajustes
Use somente as informações deste prompt, de AGENTS.md e dos fatos listados em Extras.
Não invente números (quantidade de cartas, valor investido, frequência, tempo). Onde faltar um valor, escreva "hipótese: validação pendente".
Não cite produtos ou ferramentas nas linhas de dor e de sucesso; a persona fala do problema dela.
Preencha "Fatos, lacunas e suposições" com pelo menos três linhas, cada fato com a origem.
Não crie nem altere outros arquivos.
[T] Tipo de saída
Somente docs/00_persona.md, em Markdown, com no máximo uma página. Antes de editar, mostre em tópicos o que vai escrever e espere minha confirmação.
[E] Extras
Leia antes: AGENTS.md e docs/00_persona.md.
Fatos do contexto (origem: enunciado do projeto final):
o colecionador mora no Brasil e os preços do TCGplayer chegam em dólar, uma vez por dia, sem histórico na fonte;
o valor em reais mistura o que veio da carta e o que veio do dólar;
a decisão em jogo é onde aplicar dinheiro: cartas avulsas, produto selado, dólar parado ou CDI;
a série cobre cerca de sete semanas, o que descreve o período mas não sustenta previsão nem recomendação de compra;
o preço de mercado vem de vendas recentes nos Estados Unidos e não inclui frete, taxas nem preço no Brasil;
o dashboard mostra evidência; quem decide é o colecionador.
Se faltar informação para uma linha, pergunte antes de supor. Ao terminar, liste as perguntas abertas e pare.

**Data:** 2026-11-10.
- **Quem enviou: CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/01_objetivos_negocio.md`.
- **Confirmação do plano:** Confirmado pelo aluno.

Prompt 2: objetivos de negócio
[C] Personagem
Você é um product owner técnico de uma equipe de dados. Você traduz a dor da persona em objetivos de negócio mensuráveis, drivers e restrições. Você não escreve requisitos técnicos nem código.
[R] Pedido
Preencha docs/01_objetivos_negocio.md a partir de docs/00_persona.md. Escreva exatamente estes sete objetivos, cada um com métrica de sucesso e origem:
OBJ-01 saber quais cartas da coleção mais valorizaram e mais desvalorizaram em reais desde o início da coleta, separando o efeito da carta, do câmbio e o efeito cruzado (pergunta 1);
OBJ-02 saber se o produto selado guardou valor melhor que as cartas avulsas na coleção (pergunta 2);
OBJ-03 saber se a coleção valorizou mais ou menos que as outras da turma (pergunta 3);
OBJ-04 saber onde está concentrado o valor de cada coleção (pergunta 4);
OBJ-05 saber quais cartas da turma deram mais retorno para o risco assumido (pergunta 5);
OBJ-06 saber se uma carteira de R$ 1.000 em cartas ou selados ganhou do dólar parado e do CDI (desafio da carteira);
OBJ-07 manter uma série diária contínua e verificável: bruto imutável, camadas reconstruíveis, lacunas declaradas.
Liste também os drivers de negócio, as restrições e o que fica fora do escopo.
[E] Exemplos
| OBJ-07 | A série diária de preços, de PTAX e de CDI não tem buracos escondidos e pode ser reconstruída. | Zero objetos do bruto sobrescritos; todo dia sem coleta aparece no README com data e motivo. | Persona: dor "não sei se o dado é confiável" (hipótese: validação pendente) |
| RES-02 | Escrita só no prefixo da própria coleção | técnica | Enunciado: "Cada aluno escreve somente nos prefixos da própria coleção" |
[A] Ajustes
Cada objetivo precisa de uma métrica verificável. Se o valor não estiver nos fatos abaixo, escreva "hipótese: validação pendente" e diga como medir.
Restrições têm tipo (técnica, financeira, legal, prazo) e origem.
Fora do escopo, inclua pelo menos: previsão de preço, recomendação de compra, preço praticado no Brasil (frete, impostos, spread de cartão) e dados em tempo real.
Preserve a persona; não altere docs/00_persona.md.
Não escolha tecnologia além das que estão nas restrições.
[T] Tipo de saída
Somente docs/01_objetivos_negocio.md, em Markdown, com tabelas. Mostre o plano antes de editar e espere confirmação.
[E] Extras
Leia antes: AGENTS.md, docs/00_persona.md, docs/01_objetivos_negocio.md.
Fatos e restrições (origem: enunciado do projeto final):
Fonte principal: TCGCSV, sem chave, atualizado por volta de 20h UTC; exige User-Agent próprio, pausa mínima de 100 ms entre chamadas e no máximo 10.000 requisições por dia; uma coleção usa três chamadas por dia.
PTAX e CDI do Banco Central, sem chave; a PTAX só existe em dia útil; o CDI de um dia útil só aparece na manhã seguinte.
Scraping só vale se robots.txt e termos permitirem; contornar bloqueio anti-robô está fora do escopo.
Silver no contrato comum da turma; o dashboard lê a silver dos colegas.
Mentoria em 05/12/2026; entrega até 12/12/2026, 23h59.
Taxa de venda de 15% é hipótese a declarar em ADR.
Chave do RustFS fora do Git.
Se faltar informação, pergunte. Ao terminar, liste perguntas abertas e pare.



**Data:** 2026-11-11.
- **Quem enviou: CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/spec.md`.
- **Confirmação do plano:** confirmado pelo aluno.

Prompt 3: especificação
[C] Personagem
Você é um engenheiro de requisitos de dados. Você escreve requisitos funcionais e não funcionais com critérios de aceite verificáveis. Você não escreve código e só cita tecnologia quando ela já é uma restrição em docs/01_objetivos_negocio.md.
[R] Pedido
Escreva specs/spec.md para o projeto_final, derivando os requisitos de docs/00_persona.md e docs/01_objetivos_negocio.md. Cubra no mínimo:
coleta diária de produtos, preços, PTAX e CDI no bruto, com chave por coleção e data, sem sobrescrever, e repetida no mesmo dia sem duplicar;
respeito às regras de uso do TCGCSV (User-Agent próprio, pausa mínima, limite diário);
dia sem coleta declarado como lacuna, sem preencher com dado inventado;
silver no contrato comum da turma, com validação, quarentena com motivo e contagem no log; nulo não é zero;
silver e gold reconstruíveis a partir do bruto com um único comando;
gold em esquema estrela com fato de preço diário e dimensões de produto, coleção, data e acabamento, e fato de câmbio diário;
conversão para reais pela última PTAX conhecida, sem usar cotação posterior ao dia do preço, com teste de unidade para a semana de 09/10 a 13/10;
decomposição da variação em efeito da carta, do câmbio e cruzado;
dashboard com as cinco perguntas em reais e chave para dólar, imagem e link do produto, filtros de preço mínimo em dólar e Code Card fora das perguntas 1, 3 e 4;
desafio da carteira com cinco carteiras, compra pela PTAX de venda, venda pela PTAX de compra, unidades inteiras, sobra em caixa rendendo CDI, taxa de venda como parâmetro, último preço observado marcado, CDI só em dia útil e resultado no contrato comum;
teste de que a composição da cesta de raras não muda quando dias posteriores entram na silver;
escrita somente no prefixo da própria coleção e segredos fora do Git;
README com o comando que roda o pipeline, e testes que passam.
[E] Exemplos
RF-02: bruto imutável e idempotente
O coletor grava a resposta original de cada fonte sem alterá-la e sem sobrescrever objetos existentes.
Origem: OBJ-07
Critério de aceite:
Dado um objeto raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/prices.json já existente
Quando o coletor for executado de novo no mesmo dia
Então a segunda execução termina com código 0, não regrava o objeto e o log diz "ja existia"
RNF-03: nulo não é zero
Atributo: integridade dos dados
Origem: OBJ-01
Critério de aceite:
Dado um preço de mercado ausente na fonte
Quando a silver for reconstruída
Então o campo market_price fica nulo e o produto não entra em média nem em variação
[A] Ajustes
Numere RF-01, RF-02... e RNF-01, RNF-02...; cada requisito tem origem em um OBJ, restrição ou fato do enunciado.
Todo critério de aceite usa Dado/Quando/Então e pode ser verificado por um comando ou teste.
Não invente números. Valor ausente = "hipótese: validação pendente". Hipóteses de docs/ continuam hipóteses aqui.
Inclua "Fora do escopo" coerente com docs/01_objetivos_negocio.md.
Estado atual: src/collector.py e src/silver.py já existem, escritos antes desta especificação. A spec descreve o comportamento esperado, sem declarar nada como atendido; o estado real vai para a rastreabilidade.
[T] Tipo de saída
Somente specs/spec.md, em Markdown. Mostre a lista de RF e RNF (só títulos) antes de escrever e espere confirmação.
[E] Extras
Leia antes: AGENTS.md, docs/00_persona.md, docs/01_objetivos_negocio.md, specs/spec.md.
Fato adicional (origem: execução real em 07/11/2026): a PTAX devolve o último boletim como "Fechamento PTAX", e um filtro que esperava o texto "Fechamento" ignorou cinco dias úteis. Considere um RNF de tolerância a variação no texto da fonte.
Se algum objetivo não gerar requisito, explique por quê. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-11.
- **Quem enviou: CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/plan.md`.
- **Confirmação do plano:** “pode seguir com o sugerido”; interpretação de “variáveis do GitHub” como GitHub Secrets confirmada pelo aluno.

Prompt 4: plano e arquitetura
[C] Personagem
Você é um arquiteto de software de dados. Você transforma a spec em arquitetura, justificando cada escolha por um requisito ou restrição. Você não escreve código nesta etapa.
[R] Pedido
Escreva specs/plan.md com:
C4 nível 1 (contexto) e nível 2 (contêineres), em blocos Mermaid, com o RustFS da turma e as silvers dos colegas como sistemas externos;
tabela de escolhas técnicas: escolha, alternativas consideradas, requisito ou restrição, ADR previsto;
fluxo de dados do bruto ao dashboard, com as camadas raw, silver e gold e quem as escreve;
riscos técnicos iniciais e perguntas abertas.
O plano deve conter estas decisões, já tomadas pelo aluno:
agendador no GitHub Actions, uma execução diária às 18h30 de Brasília, com tentativas de reserva (o TCGCSV atualiza por volta das 17h);
coletor e silver em Python, com requests, boto3, Pydantic e Parquet;
gold em DuckDB lendo o Parquet do RustFS;
dashboard em Streamlit;
credenciais em variáveis do GitHub e no .env local, nunca em arquivo versionado;
classificação carta/selado derivada da fonte (Code Card como carta, excluída por raridade);
coleta retroativa da PTAX permitida por ser registro público por data.
Os sistemas externos são TCGCSV, API PTAX do Banco Central, SGS do Banco Central, RustFS da turma e a silver dos colegas.
[E] Exemplos
flowchart LR
tcg["TCGCSV"] --> col["Coletor diário"]
col --> raw[("raw no RustFS")]
| Escolha | Alternativas | Requisito/restrição | ADR |
| Chave de objeto por coleção e data | chave só por data; sobrescrever o arquivo do dia | RF-02, OBJ-07 | ADR-001 |
[A] Ajustes
Os nomes usados nos diagramas são exatamente os nomes usados no texto.
Toda escolha técnica aponta para RF, RNF ou restrição; escolha sem origem fica marcada "sem requisito correspondente".
Para cada decisão relevante, liste pelo menos duas alternativas descartadas e o motivo.
Não acrescente componentes que a spec não pede (streaming, fila, banco de dados extra).
[T] Tipo de saída
Somente specs/plan.md, em Markdown com blocos ```mermaid. Mostre a lista de seções antes de escrever e espere confirmação.
[E] Extras
Leia antes: AGENTS.md, docs/00_persona.md, docs/01_objetivos_negocio.md, specs/spec.md, specs/plan.md.
Os ADRs serão escritos na etapa 7; aqui apenas indique o número previsto: ADR-001 chave por coleção e data, ADR-002 camadas derivadas e reconstruíveis, ADR-003 esquema estrela na gold; acrescente os que encontrar (classificação carta/selado, regra da carteira própria, taxa de venda).
Se uma decisão acima contradisser a spec, aponte a contradição e pergunte. Pare ao final.

**Data:** 2026-11-11.
- **Quem enviou: CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/tasks.md`.
- **Confirmação do plano:** confirmado pelo aluno.

Prompt 5: tarefas
[C] Personagem
Você é o líder técnico do aluno. Você quebra o plano em tarefas pequenas, cada uma com requisito, verificação executável e evidência esperada.
[R] Pedido
Escreva specs/tasks.md a partir de specs/spec.md e specs/plan.md. Inclua no mínimo tarefas para:
coletor diário idempotente; agendamento no GitHub Actions; silver no contrato comum com quarentena; coleta retroativa da PTAX; gold em esquema estrela; conversão para reais com ASOF JOIN e teste de 09/10 a 13/10; decomposição carta/câmbio; as cinco carteiras e as métricas; dashboard das perguntas 1, 2 e 4; dashboard das perguntas 3 e 5; painel da carteira e placar da turma; README com o comando do pipeline.
Separe as tarefas manuais do aluno (criar o .env, cadastrar os secrets no GitHub, conferir as pastas no bucket).
[E] Exemplos
| T-03 | Silver reconstruída por um único comando | RF-05, RNF-03 | python -m src.silver rebuild --fonte local --destino local, duas vezes | as duas execuções produzem os mesmos arquivos; quarentena contada no log | [ ] |
[A] Ajustes
Cada tarefa cabe num único prompt de implementação e toca poucos arquivos.
Cada RF e RNF é coberto por pelo menos uma tarefa, ou aparece em "sem tarefa" com o motivo.
Tarefas que descrevem código já existente (coletor, silver) ficam [ ] com a nota "código existente; evidência pendente".
Marque as tarefas que gravam no bucket compartilhado.
Indique a ordem de execução e as dependências. Todas começam com status [ ].
[T] Tipo de saída
Somente specs/tasks.md, em Markdown, com a tabela do modelo. Mostre a lista de tarefas antes de escrever e espere confirmação.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md, specs/plan.md, specs/tasks.md.
Os scripts leem S3_ENDPOINT, S3_ACCESS_KEY, S3_SECRET_KEY e S3_BUCKET do .env, conforme .env.example. Pare ao final.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/01_objetivos_negocio.md`.
- **Confirmação do plano:** confirmado pelo aluno.

Prompt 2b: ajuste dos objetivos com as definições do enunciado

[C] Personagem
Você é um product owner técnico. Está corrigindo docs/01_objetivos_negocio.md, que marcou como "hipótese" definições que o enunciado já traz.
[R] Pedido
Atualize os objetivos OBJ-01 a OBJ-06 com as definições abaixo (origem: enunciado do projeto final, seção das cinco perguntas e do desafio da carteira). Troque "hipótese: validação pendente" por essas definições, com origem, e mantenha a marca de hipótese só no que continuar sem origem (taxa de venda de 15%, regra da carteira propria).
Fatos:
- P1: variação percentual em reais entre o primeiro e o último dia, por carta e acabamento, só cartas acima de US$ 1 no primeiro dia; decomposição (1+r_brl) = (1+r_usd) × (1+r_cambio): efeito da carta, do câmbio e cruzado; Code Card fora.
- P2: índice base 100 no primeiro dia: média dos selados contra a soma do preço das cartas de raridade Double Rare em diante.
- P3: valor da coleção no dia em reais (soma do market_price_brl de um exemplar de cada carta), índice base 100 por coleção, com a PTAX em base 100 no mesmo gráfico; Code Card fora.
- P4: participação de cada raridade no valor total no último dia e número de cartas que somam 80% do valor; Code Card fora.
- P5: retorno no período contra volatilidade (desvio-padrão dos retornos diários), cartas acima de US$ 5.
- Dashboard: valores em reais e chave para ver em dólar; imagem das cartas e link do produto no TCGplayer; filtros de preço mínimo em dólar.
- Carteiras (cinco): selado, cesta_raras, propria, dolar, cdi. Métricas: retorno acumulado, excesso sobre o CDI, perda máxima, dias com preço carregado. Valor de liquidação = unidades × market_price × (1 − taxa de venda) × PTAX de compra + sobra em caixa rendendo CDI. O dashboard mostra o resultado com e sem a taxa; a diferença entra no ATAM como ponto de sensibilidade.
[A] Ajustes
Preserve os IDs, os drivers, as restrições e o fora do escopo. Não altere outros arquivos.
[T] Tipo de saída
Somente docs/01_objetivos_negocio.md. Mostre em tópicos o que vai mudar e espere minha confirmação antes de editar.
[E] Extras
Leia antes: AGENTS.md e docs/01_objetivos_negocio.md. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/spec.md`.
- **Confirmação do plano:** "Confirmado. Pode editar. Escreva a chave como R$/US$. Em RF-11, a P3 deve citar a PTAX em base 100 no mesmo gráfico e a P4 o número de cartas que somam 80% do valor."

Prompt 3b: ajuste da especificação com as definições do enunciado
[C] Personagem
Você é um engenheiro de requisitos de dados. Está corrigindo specs/spec.md, que tratou como hipótese definições que o enunciado já traz e leu "chave para dólar" como identificador do produto.
[R] Pedido
Ajuste specs/spec.md com os fatos abaixo (origem: enunciado do projeto final e docs/01_objetivos_negocio.md já corrigido). Preserve os IDs RF-01 a RF-15 e RNF-01 a RNF-05; novos requisitos entram no fim, como RF-16.
Mudanças:
1. RF-11: reescreva as cinco perguntas com as definições de OBJ-01 a OBJ-05 (P1 variação percentual em reais por carta e acabamento, cartas acima de US$ 1 no primeiro dia; P2 índice base 100, média dos selados contra soma das cartas Double Rare em diante; P3 valor da coleção em reais, índice base 100 por coleção, com a PTAX em base 100 no mesmo gráfico; P4 participação de cada raridade no último dia e número de cartas que somam 80% do valor; P5 retorno contra desvio-padrão dos retornos diários, cartas acima de US$ 5). Remova as hipóteses de agregação, retorno e risco.
2. RF-10: a fórmula é (1+r_brl) = (1+r_usd) × (1+r_cambio): efeito da carta, do câmbio e cruzado. Remova a hipótese da fórmula; o tratamento de preço ausente segue a regra nulo não é zero.
3. RF-12: "chave" é o alternador para ver os valores em dólar, não identificador. O dashboard tem valores em reais e a chave R$/US$; imagem da carta e link do produto no TCGplayer; product_id como identificador. Filtros de preço mínimo em dólar: P1 acima de US$ 1 no primeiro dia e P5 acima de US$ 5. Code Card fica fora das perguntas 1, 3 e 4. Reescreva o critério de aceite.
4. RF-13: as cinco carteiras são selado, cesta_raras, propria, dolar e cdi (dólar parado e CDI são duas das cinco, não referências extras). Regras: selado = unidades inteiras do booster box, ou o selado de maior preço se o box não tiver preço no primeiro dia (escolha em ADR); cesta_raras = R$ 100 em cada uma das dez cartas de maior market_price no primeiro dia, em unidades inteiras; propria = regra do aluno em ADR com commit anterior ao primeiro cálculo (hipótese: validação pendente); dolar = R$ 1.000 pela PTAX de venda do primeiro dia; cdi = R$ 1.000 corrigidos pelo CDI de cada dia útil, juros compostos. Valor de liquidação = unidades × market_price × (1 − taxa de venda) × PTAX de compra + sobra em caixa rendendo CDI. Produto sem preço no dia usa o último preço observado; o painel marca esses dias e nada inventado é gravado na silver. Métricas: retorno acumulado, excesso sobre o CDI, perda máxima, dias com preço carregado. O dashboard mostra o resultado com e sem a taxa. Resultado no contrato comum tcg/gold_turma/carteira/: data DATE, group_id INTEGER, carteira VARCHAR, valor_brl DOUBLE, retorno_acumulado DOUBLE, taxa_venda DOUBLE. A taxa de 15% continua hipótese a declarar em ADR.
5. RF-09: o ano da semana de 09/10 a 13/10 é 2026 (decisão do aluno em 11/11/2026; 12/10/2026 é segunda-feira e feriado nacional, então a semana testa fim de semana e feriado). Remova a hipótese do ano e ajuste a origem para OBJ-01 a OBJ-06 e RF-08.
6. RF-16 (novo): a silver classifica cada produto como carta ou selado a partir dos campos da fonte; produto com número de carta é carta e sem número é selado; Code Card (raridade) é carta e fica excluído das perguntas 1, 3 e 4 pela raridade. Origem: decisão do aluno no plano, comportamento do código existente em src/silver.py; o método exato será confirmado no ADR-005. Escreva Dado/Quando/Então.
[A] Ajustes
Todo critério de aceite usa Dado/Quando/Então verificável. Hipótese só onde falta origem. Não toque em docs/ nem em outros arquivos. Não declare nada como atendido.
[T] Tipo de saída
Somente specs/spec.md. Mostre em tópicos o que vai mudar e espere minha confirmação antes de editar.
[E] Extras
Leia antes: AGENTS.md, docs/01_objetivos_negocio.md e specs/spec.md. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/plan.md`.
- **Confirmação do plano:** confirmado pelo aluno.

Prompt 4b: ajuste do plano com as decisões já definidas
[C] Personagem
Você é um arquiteto de software de dados. Está corrigindo specs/plan.md depois que docs/01_objetivos_negocio.md e specs/spec.md foram ajustados com as definições do enunciado. Você não escreve código.
[R] Pedido
Ajuste specs/plan.md. Preserve as seções, os nomes dos elementos nos diagramas, os ADRs previstos (ADR-001 reservado à origem do código; ADR-002 a ADR-008) e os riscos que continuam válidos.
Mudanças:
1. C4 nível 2 e fluxo de dados: remova as relações em que o Agendador GitHub Actions dispara a silver e a gold. A decisão do aluno é o agendador disparar a coleta; silver e gold rodam pelo comando único de RF-06. Quando e onde ele roda continua pergunta aberta.
2. Tentativas de reserva: registre o estado do workflow existente: execuções às 21:30, 22:30 e 23:30 UTC (18:30, 19:30 e 20:30 de Brasília); o coletor é idempotente e recusa gravar preço do TCGCSV e fechamento da PTAX antes das 18h de Brasília; no máximo nove chamadas ao TCGCSV por dia, abaixo do limite de 10.000. Origem: workflow coleta-diaria.yml existente; ADR-008 confirma.
3. Perguntas abertas já respondidas: tire da lista o ano do teste (2026, RF-09), as cinco carteiras (selado, cesta_raras, propria, dolar, cdi, RF-13), as fórmulas e agregações dos OBJ-01 a OBJ-05 (definidas no enunciado), a quantidade de reservas (item 2) e a classificação no contrato comum (o contrato permite colunas extras; categoria_selado existe em src/silver.py). Mantenha abertas: local e ciclo de vida da gold e como o dashboard a consulta; regra da carteira propria e taxa de 15% (hipóteses); campos exatos da classificação (ADR-005).
4. Tabela de escolhas: cada decisão relevante com pelo menos duas alternativas reais descartadas e o motivo, em vez de alternativas sem substância. Para DuckDB, Streamlit, Parquet e Pydantic liste alternativas reais (por exemplo: pandas, banco relacional; Dash, Metabase; CSV, JSON; validação manual). Sem requisito que as torne obrigatórias, marque "sem requisito correspondente" e não invente justificativa. Não acrescente componentes que a spec não pede.
5. Aponte RF-16 (classificação) na escolha de ADR-005 e RF-12 (chave R$/US$) no dashboard.
6. Riscos: remova "hipóteses de agregação, risco e decomposição não validadas"; mantenha só regra da propria e taxa de venda como hipóteses.
[A] Ajustes
Use somente docs/, specs/spec.md e AGENTS.md. Não altere outros arquivos. Os nomes nos diagramas e no texto continuam idênticos.
[T] Tipo de saída
Somente specs/plan.md, em Markdown com blocos mermaid. Mostre em tópicos o que vai mudar e espere minha confirmação antes de editar.
[E] Extras
Leia antes: AGENTS.md, docs/01_objetivos_negocio.md, specs/spec.md e specs/plan.md. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/tasks.md`.
- **Confirmação do plano:** confirmado

Prompt 5b: ajuste das tarefas com as definições do enunciado
[C] Personagem
Você é o líder técnico do aluno. Está corrigindo specs/tasks.md depois que docs/01_objetivos_negocio.md, specs/spec.md e specs/plan.md foram ajustados com as definições do enunciado.
[R] Pedido
Ajuste specs/tasks.md. Preserve os IDs T-01 a T-28, as duas tabelas e a tabela de cobertura; todas as tarefas continuam [ ]. Mudanças:
1. Definições já dadas pelo enunciado: remova de T-12 a T-16 as dependências "validar antes a fórmula/critério/definição de OBJ-0x" e use as definições de OBJ-01 a OBJ-05 e RF-10/RF-11 da spec. Em T-10, tire a dependência de T-09 (o teste usa dados fixos) e fixe 09/10 a 13/10/2026 (RF-09).
2. Dashboard (T-20 a T-24): inclua a chave R$/US$ (alternador da moeda), imagem, link do produto no TCGplayer e product_id. Filtros: P1 acima de US$ 1 no primeiro dia; P5 acima de US$ 5; P2 só cartas Double Rare em diante; P3 e P4 sem filtro de preço. Code Card fora de P1, P3 e P4. P3 mostra a PTAX em base 100 no mesmo gráfico; P4 mostra a participação por raridade e o número de cartas que somam 80%.
3. Carteiras (T-17, T-18, T-25): as cinco são selado, cesta_raras, propria, dolar e cdi (dólar parado e CDI são duas das cinco). T-18 calcula valor de liquidação com e sem taxa e as métricas retorno acumulado, excesso sobre o CDI, perda máxima e dias com preço carregado, no contrato tcg/gold_turma/carteira/ (data, group_id, carteira, valor_brl, retorno_acumulado, taxa_venda). T-26 (placar): em quantas coleções o selado ganhou do CDI, em quantas a cesta_raras ganhou do dolar, e qual coleção teve a carteira com menor perda máxima.
4. Tarefas manuais novas, na tabela do aluno: T-29 escrever e commitar o ADR-006 (regra da carteira propria) antes de T-17; T-30 escrever o ADR-007 (taxa de venda, hipótese de 15%) antes de T-18; T-31 escrever o ADR-001 (origem do código de src/collector.py e src/silver.py, escritos antes da spec). Ajuste as dependências de T-17 e T-18.
5. Código existente, nota "código existente; evidência pendente": mantenha em T-06 e T-08 e acrescente em T-07 (workflow coleta-diaria.yml existente), T-09 (backfill-ptax existente) e T-10 (reconhecimento do rótulo "Fechamento PTAX" existente no coletor; o ASOF JOIN ainda não existe). Em T-02 registre que os três secrets foram criados no repositório do grupo em 11/11/2026, com evidência pendente (gh secret list).
6. Verificação das tarefas de código existente: use os testes que já existem (tests/test_collector.py para T-06, tests/test_silver.py para T-08; 41 testes passaram em 11/11/2026 numa execução real, a saída entra em docs/evidencias/). Crie arquivos de teste novos só onde falta cobertura; diga qual é qual.
7. T-08: inclua RF-16 (classificação carta/selado, Code Card como carta) e a coluna extra categoria_selado. T-07: troque "definir quantidade e horários" pelo estado do workflow existente (21:30, 22:30 e 23:30 UTC; ADR-008 confirma). T-27: registre que o comando src.pipeline precisa ser acrescentado à lista de comandos permitidos de AGENTS.md por decisão do aluno.
8. Atualize a tabela de cobertura com RF-09, RF-16 e as novas tarefas; cada RF e RNF coberto por pelo menos uma tarefa.
[A] Ajustes
Cada tarefa cabe num prompt de implementação e toca poucos arquivos. Todas começam [ ]; não declare nada como atendido. Não toque em outros arquivos. Não invente números.
[T] Tipo de saída
Somente specs/tasks.md. Mostre em tópicos o que vai mudar e espere minha confirmação antes de editar.
[E] Extras
Leia antes: AGENTS.md, docs/01_objetivos_negocio.md, specs/spec.md, specs/plan.md e specs/tasks.md. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/adr/ADR-001-origem-do-codigo-existente.md`.
- **Confirmação do plano:** confirmado pelo aluno, com ajuste na seção Decisão.

Prompt 6 (T-31): ADR-001, origem do código existente
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-31 (specs/tasks.md): escrever o ADR-001 sobre a origem do código existente. Você só escreve documentação; não altera código, testes, workflow nem outros ADRs.
[R] Pedido
Escreva docs/adr/ADR-001-origem-do-codigo-existente.md. Leia a linha da T-31 em specs/tasks.md e siga a verificação dela. Estrutura do ADR: título, status, data, responsável, contexto, decisão, alternativas consideradas e descartadas (pelo menos duas, com motivo), consequências, requisitos relacionados.
Fatos (origem: histórico real do aluno, não invente nada além deles):
- O TCGCSV não guarda histórico: cada dia sem coleta é perdido e não pode ser recuperado depois. Por isso a coleta começou antes da persona e da especificação.
- A primeira coleta está em data=2026-10-31 no bucket tcg, prefixo group_id=23651. A coleta diária roda pelo GitHub Actions desde então, primeiro no repositório individual do aluno e, a partir de 11/11/2026, neste repositório (commit 1c45944).
- src/collector.py foi escrito a partir de 31/10/2026 e ajustado em 07/11/2026 (correção do filtro da PTAX "Fechamento PTAX", comando backfill-ptax). src/silver.py foi escrito em 10/11/2026. Ambos foram escritos com ajuda do assistente Claude (Anthropic), em conversas fora do fluxo SDD deste repositório.
- Migração para projeto_final/: commits 4e203be (coletor), 6dc3e03 (silver), b91faed (README) e 1c45944 (workflow), em 11/11/2026, com a evidência pendente. Numa execução real em 11/11/2026, 41 testes passaram (10 do coletor e 31 da silver); a saída ainda precisa ser guardada em docs/evidencias/.
- A spec descreve o comportamento esperado e não declara nada como atendido; o estado real vai para a rastreabilidade (etapa ATAM).
- Risco: a disciplina pode exigir especificação antes do código. O aluno perguntou ao professor se o código anterior é aceito quando declarado em ADR; a resposta está pendente (registre como pendente, não como aceita).
- Responsável: CaioBarthasar23.
[A] Ajustes
Não reescreva a cronologia nem esconda que o código veio antes. Não afirme que o código atende a algum requisito. Sem segredos, sem valores de credenciais. Não crie outros arquivos nem altere os existentes.
[T] Tipo de saída
Somente docs/adr/ADR-001-origem-do-codigo-existente.md, em Markdown. Mostre em tópicos o que vai escrever e espere minha confirmação antes de criar o arquivo.
[E] Extras
Leia antes: AGENTS.md (seção "Estado atual"), specs/tasks.md (T-31) e specs/plan.md (nota sobre ADR-001). Se faltar informação, pergunte. Ao terminar, mostre o resultado da verificação da T-31 e pare.

**Data:** 2026-11-11.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/prefixo.py`, `src/collector.py`, `tests/test_prefix_isolation.py`, `tests/test_collector.py` e `docs/evidencias/T-04_prefixo.txt`.
- **Confirmação do plano:** confirmado pelo aluno. Depois da implementação, o aluno autorizou ajustar somente as chaves de dois testes antigos (`test_nao_sobrescreve_objeto_existente` e `test_upload_nao_sobrescreve`), que gravavam chaves sem `group_id` e passaram a ser recusadas pela nova regra.

Prompt 7 (T-04): proteger a escrita para aceitar somente o prefixo da coleção SSP
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-04 (specs/tasks.md): proteger a escrita para aceitar somente o prefixo da coleção SSP. Requisitos: RNF-03 e RF-02. Uma tarefa, um prompt: não mexa em mais nada.
[R] Pedido
Implemente a proteção e o teste, nesta ordem: primeiro o teste que falha, depois o código que o faz passar.
1. Crie src/prefixo.py, um módulo pequeno com a constante do prefixo próprio (group_id=23651, fixa no código, independente da variável de ambiente GROUP_ID) e uma função que recebe uma chave de objeto e levanta erro claro se a chave não pertencer a esse prefixo. Regra: a chave precisa conter o segmento group_id=23651 e nenhum outro segmento group_id=<outro número>. Chave sem group_id também é recusada.
2. Em src/collector.py, aplique a função em todo ponto que grava: LocalStorage.put, S3Storage.put e a rotina que sobe do disco para o bucket (subir_local). A recusa acontece antes de qualquer gravação ou chamada ao bucket. Se GROUP_ID do ambiente for diferente de 23651, o coletor recusa e termina com código diferente de zero, com mensagem clara, sem gravar nada.
3. Crie tests/test_prefix_isolation.py com, no mínimo: chave própria aceita; chave de outra coleção (por exemplo group_id=24269) recusada em LocalStorage e em S3Storage (com cliente falso, comprovando que o cliente nunca é chamado); subir_local não envia chave de outra coleção; GROUP_ID de outra coleção no ambiente faz o coletor recusar. Use cliente falso e pasta temporária; nenhum teste usa rede nem o bucket real.
4. Não altere src/silver.py (a proteção da silver entra na T-08, que reutiliza src/prefixo.py). Não altere o workflow nem outros testes.
[E] Exemplos
Linha de log ao recusar: ERRO escrita recusada: raw/tcgplayer/group_id=24269/data=2026-11-11/prices.json fora do prefixo group_id=23651
[A] Ajustes
Não leia nem imprima .env. Não rode collect, upload, backfill-ptax nem rebuild --destino s3. Comandos permitidos: python -m pytest e python -m src.collector check. Sem segredos em código, testes ou evidências. Todos os 41 testes existentes devem continuar passando. Não faça git commit nem git push: proponha a mensagem de commit no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: src/prefixo.py (novo), src/collector.py (alterado), tests/test_prefix_isolation.py (novo). Mostre o plano em tópicos e espere minha confirmação antes de editar. Depois de implementar, rode python -m pytest tests/test_prefix_isolation.py e python -m pytest, e salve a saída real em docs/evidencias/T-04_prefixo.txt, incluindo o caso que rejeita o prefixo de outra coleção. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RNF-03, RF-02), specs/tasks.md (T-04) e src/collector.py. Ao terminar, liste perguntas abertas e pare.

Resposta do aluno ao plano do Codex:
Confirmado. Pode seguir. Na mensagem de commit proposta, cite os dois requisitos: feat(T-04): restringe escrita ao prefixo SSP [RNF-03][RF-02].

Resposta do aluno à pergunta do Codex sobre os dois testes antigos que falharam:
Autorizo ajustar somente esses dois testes antigos, e só o valor das chaves: troque raw/x.json, raw/a.json e raw/b.json por chaves SSP válidas (por exemplo raw/tcgplayer/group_id=23651/data=2026-11-11/x.json). Não altere as verificações nem o comportamento testado, e não toque em nenhum outro teste. Depois refaça a execução completa e regrave docs/evidencias/T-04_prefixo.txt com a saída real (esperado: 48 passed). Na mensagem de commit proposta, mencione o ajuste: feat(T-04): restringe escrita ao prefixo SSP, ajusta chaves de 2 testes [RNF-03][RF-02].

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `tests/test_secrets_not_versioned.py` e `docs/evidencias/T-05_segredos.txt`.
- **Confirmação do plano:** confirmado pelo aluno. O teste parou duas vezes com achados que o aluno avaliou como falsos positivos e orientou o ajuste do detector: placeholder em pasta de aula fora do escopo e referência a variável de ambiente no workflow; depois, o nome do parâmetro `aws_secret_access_key` recebendo uma variável em `src/collector.py`.

Prompt 8 (T-05): impedir que credenciais ou .env sejam versionados ou impressos
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-05 (specs/tasks.md): impedir que credenciais ou .env sejam versionados ou impressos em evidências e logs. Requisitos: RNF-04 e RES-06. Uma tarefa, um prompt: não mexa em mais nada.
[R] Pedido
Crie tests/test_secrets_not_versioned.py. Escreva o teste primeiro e rode-o; se algum caso falhar por um problema real, pare e me mostre o achado: não corrija em silêncio e não altere src/ nem o workflow.
Casos mínimos:
1. O .env de projeto_final está ignorado pelo Git (git check-ignore -q projeto_final/.env, que funciona mesmo se o arquivo não existir) e não consta em git ls-files.
2. Arquivos rastreados (git ls-files, só texto; exclua o próprio arquivo de teste) não contêm credencial: atribuição não vazia a S3_ACCESS_KEY, S3_SECRET_KEY ou nomes com SECRET, PASSWORD ou TOKEN; padrão de chave AWS (AKIA seguido de 16 caracteres); linhas aws_secret_access_key. No workflow, S3_ACCESS_KEY, S3_SECRET_KEY e S3_ENDPOINT só podem aparecer como ${{ secrets.NOME }}.
3. .env.example só tem nomes: toda variável com KEY, SECRET, PASSWORD ou TOKEN no nome tem valor vazio.
4. Verificação estática em src/: nenhuma linha com log.*, logging.* ou print( referencia S3_SECRET_KEY, S3_ACCESS_KEY ou as variáveis que guardam esses valores.
5. docs/evidencias/ (arquivos rastreados e novos) passa na mesma varredura do caso 2.
Os casos de varredura devem ser testados também contra texto de exemplo com uma credencial falsa embutida no próprio teste (por exemplo SEGREDO-FALSO-123), para provar que o detector detecta; essa credencial falsa não pode ser um valor real.
[A] Ajustes
Não leia, não imprima e não abra o .env, nem para comparar valores. Rode os testes com PYTHON_DOTENV_DISABLED=true. Não rode collect, upload, backfill-ptax nem rebuild --destino s3. Comandos permitidos: python -m pytest e git status, git diff, git log, git ls-files, git check-ignore. Não faça git commit nem git push: proponha a mensagem de commit no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: tests/test_secrets_not_versioned.py (novo) e docs/evidencias/T-05_segredos.txt (saída real de python -m pytest tests/test_secrets_not_versioned.py e de python -m pytest, sem nenhum valor secreto). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md (seção Segredos), specs/spec.md (RNF-04), specs/tasks.md (T-05) e .env.example. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado. Pode seguir. Mantenha a credencial falsa claramente fictícia (por exemplo SEGREDO-FALSO-123) e evite que o próprio arquivo de teste dispare a varredura dos outros casos.
2. Respostas: (1) Não aceite placeholders. Restrinja a varredura de arquivos rastreados a projeto_final/ e ao workflow .github/workflows/coleta-diaria.yml; pastas de aula ficam fora do escopo (AGENTS.md proíbe alterá-las). Dentro de projeto_final, o .env.example continua exigindo valores vazios nas variáveis sensíveis. (2) Sim, permita referências ao nome da variável após a atribuição, como $S3_ENDPOINT no shell, mas toda atribuição de S3_ENDPOINT, S3_ACCESS_KEY e S3_SECRET_KEY no workflow deve ser exatamente ${{ secrets.NOME }}; um valor literal reprova. Ajuste só o teste, sem alterar src/ nem o workflow, rode de novo o teste dedicado e, se passar, rode a suíte completa e grave docs/evidencias/T-05_segredos.txt. Mantenha a prova de detecção com credencial falsa: ela deve mostrar que um valor literal no workflow reprova. Mensagem de commit: feat(T-05): teste impede segredos versionados ou impressos [RNF-04].
3. O achado em src/collector.py:97 (aws_secret_access_key=secret_key) é falso positivo: o argumento

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `tests/test_tcgcsv_limits.py`, `docs/evidencias/T-06_testes.txt` e `docs/evidencias/T-06_coleta_duas_execucoes.txt`.
- **Confirmação do plano:** confirmado pelo aluno, incluindo as duas execuções reais de `collect` no prefixo `group_id=23651`, sem `--forcar`, conforme a autorização expressa do próprio prompt. A primeira tentativa de execução falhou por DNS antes de a rede ser liberada e não escreveu nada; foi refeita com rede.

Prompt 9 (T-06): evidência do coletor diário existente
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-06 (specs/tasks.md): dar evidência ao coletor diário existente (código existente; evidência pendente): idempotência, bruto preservado e regras de uso do TCGCSV. Requisitos: RF-01, RF-02, RF-03 e RNF-03. Uma tarefa, um prompt.
[R] Pedido
Não altere src/. Se algo reprovar por problema real do coletor, pare e me mostre o achado.
1. Rode PYTHON_DOTENV_DISABLED=true python -m pytest tests/test_collector.py e mapeie, na evidência, qual teste existente cobre qual critério de aceite de RF-01 e RF-02, apontando lacunas.
2. Crie tests/test_tcgcsv_limits.py (RF-03): toda chamada leva User-Agent próprio (diferente do padrão da biblioteca requests); a pausa mínima entre chamadas é de pelo menos 100 ms; uma execução de coletar faz no máximo 3 chamadas ao TCGCSV (registre a contagem real, que deve ser 2: products e prices); o pior caso diário com as três tentativas do workflow fica abaixo de 10.000. Use cliente falso e relógio simulado; sem rede.
3. AUTORIZAÇÃO EXPRESSA: autorizo executar python -m src.collector collect duas vezes seguidas, gravando no bucket compartilhado SOMENTE no prefixo group_id=23651, sem --forcar. Não rode upload, backfill-ptax nem rebuild. Para estas duas execuções NÃO use PYTHON_DOTENV_DISABLED (o coletor lê o .env sozinho); você não deve ler, abrir nem imprimir o .env. Confirme: código de saída zero nas duas, nenhuma chave de outra coleção, e na segunda execução todos os objetos com o log "ja existia".
[A] Ajustes
Sem segredos em testes ou evidências; não imprima endpoints nem credenciais, e se um log os contiver, remova-os da evidência e me avise. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: tests/test_tcgcsv_limits.py (novo), docs/evidencias/T-06_testes.txt (saída real dos testes e o mapa de cobertura) e docs/evidencias/T-06_coleta_duas_execucoes.txt (logs reais das duas execuções e os códigos de saída). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-01, RF-02, RF-03, RNF-03), specs/tasks.md (T-06) e src/collector.py. Ao terminar, liste perguntas abertas e pare.

Resposta do aluno ao plano do Codex:
Confirmado. Pode seguir, incluindo as duas execuções reais de collect, conforme a autorização expressa do prompt (somente prefixo group_id=23651, sem --forcar). Se algum log contiver endpoint ou credencial, remova da evidência e me avise.

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `specs/tasks.md` e `specs/plan.md`.
- **Confirmação do plano:** "Confirmado. Pode editar. Mantenha todas as tarefas como [ ] e os valores dos tempos limite como hipótese: validação pendente."

Prompt 10: registrar o achado do tempo limite do cliente S3 como T-32 e risco
[C] Personagem
Você é o líder técnico do aluno. Está registrando nos documentos um achado de operação observado em 11/11/2026, antes de qualquer código. Você só edita documentação.
[R] Pedido
Ajuste specs/tasks.md e specs/plan.md, nada mais.
Fato (origem: execução real #4 do workflow coleta-diaria, 11/11/2026): o passo Coletar ficou 10 minutos sem nenhum log do coletor e foi cancelado pelo timeout-minutes do workflow. As execuções normais levam entre 17 e 25 segundos. Causa provável, a confirmar: o cliente S3 do coletor (boto3) sem tempos limite explícitos aguardou o RustFS. Não houve perda de dado, porque a coleta do dia já estava completa.
1. specs/tasks.md: acrescente a tarefa T-32, com ID, tarefa, requisitos, dependências, verificação executável, evidência esperada e status [ ]. Conteúdo: definir tempos limite curtos e número limitado de tentativas no cliente S3 do coletor. Requisito: RF-01 (coleta diária confiável). Dependência: T-06. Verificação: python -m pytest tests/test_s3_timeouts.py, que confere a configuração do cliente S3 (tempo de conexão, tempo de leitura e tentativas). Os valores exatos são hipótese: validação pendente, a decidir pelo aluno no ADR-008. Evidência: saída real do teste em docs/evidencias/. Nota: código existente; mudança pequena em src/collector.py.
2. specs/tasks.md: em T-07, acrescente que revisa também o timeout-minutes do workflow (valor hipótese: validação pendente) e registre o fato de que as execuções agendadas tiveram atrasos de 36 a 56 minutos em 11/11/2026, a considerar na decisão sobre as tentativas de reserva. Inclua T-32 como dependência de T-07 quando fizer sentido. Atualize a tabela de cobertura (RF-01 passa a incluir T-32).
3. specs/plan.md: acrescente em Riscos técnicos a linha "Cliente S3 sem tempo limite pode travar a coleta", com o fato acima como origem, requisito RF-01 e mitigação T-32/T-07. Em ADR-008, acrescente a observação dos atrasos do agendador.
[A] Ajustes
Todas as tarefas continuam [ ]; não declare nada como atendido. Não invente números além dos fatos acima. Não toque em outros arquivos.
[T] Tipo de saída
Somente specs/tasks.md e specs/plan.md. Mostre em tópicos o que vai mudar e espere minha confirmação antes de editar.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-01), specs/tasks.md e specs/plan.md. Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/collector.py`, `tests/test_s3_timeouts.py` e `docs/evidencias/T-32_timeouts.txt`.
- **Confirmação do plano:** "Confirmado. Pode seguir. Mantenha os valores (5 s, 15 s e 2 tentativas) como hipótese: validação pendente nas constantes, com um comentário curto que aponte para o ADR-008."

Prompt 11 (T-32): tempos limite e tentativas do cliente S3
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-32 (specs/tasks.md): definir tempos limite curtos e número limitado de tentativas no cliente S3 do coletor. Requisito: RF-01 (coleta diária confiável). Origem: execução #4 do workflow em 11/11/2026, cancelada após 10 minutos sem log. Uma tarefa, um prompt.
[R] Pedido
Implemente o teste e o ajuste, nesta ordem: primeiro o teste que falha, depois o código.
1. Crie tests/test_s3_timeouts.py: construa o S3Storage do coletor com endpoint e credenciais falsos (sem rede; o cliente boto3 não conecta ao ser criado) e confira na configuração do cliente: tempo de conexão 5 s, tempo de leitura 15 s e 2 tentativas máximas no modo standard. Acrescente um teste de que um erro de tempo limite do cliente (por exemplo, ReadTimeoutError simulado) em exists() não é tratado como "objeto não existe": o erro sobe, e o coletor existente já o registra como falha da fonte sem gravar nada.
2. Em src/collector.py, ajuste somente a criação do cliente em S3Storage, mantendo as opções atuais (signature_version s3v4, addressing_style path): acrescente connect_timeout=5, read_timeout=15 e retries com max_attempts=2 e mode standard. Não altere mais nada no coletor.
3. Os valores são hipótese: validação pendente, a confirmar no ADR-008. Deixe-os em constantes nomeadas no topo de src/collector.py, para o ADR poder citá-las.
[A] Ajustes
Não altere o workflow, src/silver.py, src/prefixo.py nem outros testes. Todos os 59 testes existentes devem continuar passando. Não leia nem imprima o .env. Rode os testes com PYTHON_DOTENV_DISABLED=true. Não rode collect, upload, backfill-ptax nem rebuild. Comandos permitidos: python -m pytest e git status, git diff, git log. Não faça git commit nem git push: proponha a mensagem de commit no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: tests/test_s3_timeouts.py (novo), src/collector.py (alterado) e docs/evidencias/T-32_timeouts.txt (saída real de python -m pytest tests/test_s3_timeouts.py e de python -m pytest). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-01), specs/tasks.md (T-32) e src/collector.py. Ao terminar, liste perguntas abertas e pare.

Resposta do aluno ao plano do Codex:
Confirmado. Pode seguir. Mantenha os valores (5 s, 15 s e 2 tentativas) como hipótese: validação pendente nas constantes, com um comentário curto que aponte para o ADR-008.

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `.github/workflows/coleta-diaria.yml`, `tests/test_workflow_schedule.py`, `tests/test_s3_timeouts.py` (correção de regressão autorizada pelo aluno) e `docs/evidencias/T-07_agenda.txt`.
- **Confirmação do plano:** confirmado pelo aluno, com a edição autorizada do workflow. Valores `timeout-minutes` 5 e a faixa 01:30 UTC como hipótese: validação pendente. Na suíte completa, o teste de segredos reprovou `tests/test_s3_timeouts.py` (valores fictícios atribuídos a `access_key` e `secret_key`); o aluno autorizou corrigir só esse teste passando os valores de forma posicional a partir de variáveis neutras, sem afrouxar o detector.

Prompt 12 (T-07): agenda do workflow com faixa de reserva e timeout de 5 minutos
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-07 (specs/tasks.md): registrar e verificar o agendamento diário do workflow coleta-diaria.yml (código existente; evidência pendente), com tentativas de reserva, e revisar o timeout-minutes. Requisitos: RF-01 e RF-03. Uma tarefa, um prompt.
[R] Pedido
Escreva o teste primeiro e rode-o para falhar; depois ajuste o workflow.
1. Crie tests/test_workflow_schedule.py, que lê .github/workflows/coleta-diaria.yml (na raiz do repositório) como TEXTO, sem biblioteca nova de YAML, e verifica: as faixas de cron são exatamente "30 21 * * *", "30 22 * * *", "30 23 * * *" e "30 1 * * *" (21:30, 22:30, 23:30 e 01:30 UTC, ou seja 18:30, 19:30, 20:30 e 22:30 de Brasília, todas no mesmo dia de Brasília, depois das 18h); workflow_dispatch presente; concurrency com cancel-in-progress falso; timeout-minutes igual a 5; S3_ENDPOINT, S3_ACCESS_KEY e S3_SECRET_KEY atribuídos somente via ${{ secrets.NOME }}; o pior caso diário de chamadas ao TCGCSV (4 execuções × 2 chamadas = 8) fica abaixo de 10.000.
2. AUTORIZAÇÃO DE ESCOPO: você pode editar .github/workflows/coleta-diaria.yml, e somente ele fora de projeto_final/. Acrescente a faixa "30 1 * * *", ajuste timeout-minutes de 10 para 5 e atualize os comentários: a faixa das 18h30 é a principal; as outras três são reservas; o GitHub atrasou execuções agendadas de 36 a 56 minutos em 11/11/2026; os valores timeout-minutes 5 e a quarta faixa são hipótese: validação pendente, a confirmar no ADR-008. Não altere mais nada no workflow.
[A] Ajustes
Não altere src/, outros testes nem outros arquivos. Todos os 61 testes existentes devem continuar passando. Não leia nem imprima o .env. Rode os testes com PYTHON_DOTENV_DISABLED=true. Não rode collect, upload, backfill-ptax nem rebuild. Comandos permitidos: python -m pytest e git status, git diff, git log. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: tests/test_workflow_schedule.py (novo), .github/workflows/coleta-diaria.yml (alterado) e docs/evidencias/T-07_agenda.txt (saída real de python -m pytest tests/test_workflow_schedule.py e de python -m pytest). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-01, RF-03), specs/tasks.md (T-07) e o workflow atual. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado. Pode seguir, com a edição autorizada do workflow coleta-diaria.yml. Mantenha os valores timeout-minutes 5 e a faixa 01:30 UTC como hipótese: validação pendente nos comentários.
2. Autorizo alterar somente tests/test_s3_timeouts.py para corrigir a regressão: os valores fictícios devem ser passados com nomes neutros (por exemplo, valor_falso_a e valor_falso_b), sem atribuição a nomes com SECRET, KEY ou TOKEN e sem formato de credencial real. Mantenha as verificações do teste exatamente como estão. Não afrouxe o detector em tests/test_secrets_not_versioned.py. Depois: (1) rode a suíte completa e confirme que fica toda verde (esperado: 64 passed); (2) regrave docs/evidencias/T-07_agenda.txt com a saída COMPLETA, sem resumir nem omitir linhas; (3) proponha duas mensagens de commit separadas: uma para a correção do teste (fix(T-32): ...) e outra para a T-07.
Observação: access_key e secret_key são nomes da assinatura do S3Storage, então passe os valores fictícios de forma posicional, a partir de variáveis neutras, e não como argumentos nomeados.

**Data:** 2026-11-12.
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/evidencias/T-08_silver_dados_reais.txt`.
- **Confirmação do plano:** confirmado pelo aluno, com a autorização expressa de `rebuild --fonte s3 --destino local` (lê o bucket, não escreve nele). O Codex parou ao encontrar `data_local/` já existente; o aluno orientou usar destinos novos por execução via `LOCAL_ROOT`. A primeira resposta do aluno foi recusada pelo agente por um filtro de segurança indevido e foi reenviada em versão curta. Uma tentativa terminou por erro de DNS e deixou saída parcial em `data_local/silver_t08_a`; o aluno autorizou os destinos `silver_t08_a_retry` e `silver_t08_b_retry`.

Prompt 13 (T-08, parte 1): evidência da silver existente sobre dados reais
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano. Hoje é a T-08, parte 1 (specs/tasks.md): dar evidência à silver existente (código existente; evidência pendente) no contrato comum, com quarentena, motivo e contagem. Requisitos: RF-05, RF-06, RF-16, RNF-01 e RNF-05. Uma tarefa, um prompt.
[R] Pedido
Não altere src/. Se algo reprovar por problema real da silver, pare e me mostre o achado, sem corrigir.
1. Rode PYTHON_DOTENV_DISABLED=true python -m pytest tests/test_silver.py e mapeie, na evidência, qual teste existente cobre qual critério de aceite de RF-05, RF-16 (carta, selado, Code Card como carta, coluna extra categoria_selado) e RNF-01 (nulo não é zero), apontando as lacunas.
2. AUTORIZAÇÃO EXPRESSA: autorizo executar python -m src.silver rebuild --fonte s3 --destino local duas vezes. Isso LÊ o bucket compartilhado (raw, prefixo group_id=23651) e grava somente em disco local (data_local/, ignorada pelo Git). NÃO grave no bucket: não use --destino s3 e não rode collect, upload nem backfill-ptax. Para estas execuções NÃO use PYTHON_DOTENV_DISABLED (a leitura do bucket precisa das credenciais); você não deve ler, abrir nem imprimir o .env.
3. Registre, para cada execução: código de saída, contagem por tabela (colecao, produto, preco_diario, cambio_diario, cdi_diario), contagem em quarentena com os motivos, e a soma de verificação (sha256) de cada arquivo gerado. Compare as duas execuções: os mesmos arquivos e o mesmo conteúdo derivado. Se os bytes dos Parquets diferirem só por metadados, compare o conteúdo das tabelas (por exemplo, com pyarrow) e explique.
4. Confira com dados reais: cambio_diario só tem dia útil com PTAX de fechamento; cdi_diario sem duplicata por data; preços nulos continuam nulos (nenhum zero inventado); Code Card classificado como carta. Se PTAX ou CDI forem para a quarentena por nome de campo diferente do esperado, esse é um achado: pare e mostre o motivo.
[A] Ajustes
Sem segredos em evidências: não imprima endpoints nem credenciais, e se um log os contiver, remova da evidência e me avise. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivo: docs/evidencias/T-08_silver_dados_reais.txt (saídas reais dos testes, do mapa de cobertura e das duas reconstruções, com contagens, quarentena, somas de verificação e a comparação). Mostre o plano em tópicos e espere minha confirmação antes de executar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-05, RF-06, RF-16, RNF-01, RNF-05), specs/tasks.md (T-08) e src/silver.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado. Pode executar, incluindo as duas reconstruções autorizadas (--fonte s3 --destino local, sem escrever no bucket). Acréscimo: confirme que a pasta local de destino não existia antes da primeira execução (registre isso) e remova SOMENTE essa pasta local de destino entre as duas execuções, para provar que a silver se reconstrói do bruto sem depender de camada anterior. Não apague nada fora dela.
2. Não apague nada. Use um destino novo e vazio por execução, via variável LOCAL_ROOT: primeira reconstrução com LOCAL_ROOT=data_local/silver_t08_a e segunda com LOCAL_ROOT=data_local/silver_t08_b (ambas dentro de data_local/, que o Git ignora). Antes de cada execução, confirme e registre que a pasta ainda não existe. Não toque em nada que já esteja em data_local/. Mantenha o restante da autorização: python -m src.silver rebuild --fonte s3 --destino local, duas vezes, sem escrever no bucket, sem PYTHON_DOTENV_DISABLED nas reconstruções. Compare os resultados das pastas a e b (arquivos, somas de verificação e, se os bytes diferirem, o conteúdo das tabelas). Ajuste o texto da evidência: a pré-condição agora é "a pasta de destino de cada execução não existia".
3. Use silver_t08_a_retry e silver_t08_b_retry.

**Data:** 2026-11-13, 18h11 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `docs/evidencias/T-06_coleta_duas_execucoes.txt` (nota ao final) e `docs/evidencias/T-06_coleta_bucket_real.txt` (novo, atualizado depois com a repetição).
- **Confirmação do plano:** confirmado pelo aluno, com a autorização expressa de duas execuções de `collect` com `STORAGE=s3`, só no prefixo `group_id=23651`, sem `--forcar`.
- **Resultado:** as duas primeiras coletas e o `check` falharam por `NameResolutionError` dentro do sandbox do Codex, que estava sem rede. Repetidas fora do sandbox, com a permissão de rede aprovada pelo aluno, a primeira gravou as quatro chaves (`gravado`), a segunda mostrou `ja existia` nas quatro e o `check` terminou com código 0. Idempotência no bucket comprovada.

Prompt 14 (T-06): corrigir a evidência da coleta, repetindo no bucket real com STORAGE=s3

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: corrigir a evidência da T-06 (specs/tasks.md). Requisitos: RF-02 e RNF-03.
[R] Pedido
Não altere src/. Fato: as duas execuções de collect da T-06 foram feitas com STORAGE=local (valor do .env do Codespace) e gravaram em data_local/, não no bucket. Prova: a execução agendada de 12/11 às 22:15 UTC registrou "gravado" para as mesmas quatro chaves, que não existiam no bucket.
1. Acrescente ao FINAL de docs/evidencias/T-06_coleta_duas_execucoes.txt, sem apagar nem reescrever o que já está lá, uma nota de correção datada: as duas execuções acima foram em armazenamento local (STORAGE=local); não comprovam a idempotência no bucket; a evidência no bucket está em docs/evidencias/T-06_coleta_bucket_real.txt.
2. AUTORIZAÇÃO EXPRESSA: autorizo executar duas vezes seguidas STORAGE=s3 python -m src.collector collect (a variável na linha de comando prevalece sobre o .env), gravando no bucket compartilhado SOMENTE no prefixo group_id=23651, sem --forcar. Não rode upload, backfill-ptax nem rebuild. Não use PYTHON_DOTENV_DISABLED nessas execuções (precisam das credenciais). Você não deve ler, abrir nem imprimir o .env.
3. Grave em docs/evidencias/T-06_coleta_bucket_real.txt: o comando de cada execução (com STORAGE=s3), o código de saída, os logs com o status por chave, a confirmação de que todas as chaves estão em group_id=23651 e, depois, a saída de python -m src.collector check (somente leitura).
[A] Ajustes
Sem segredos em evidências: não imprima endpoints nem credenciais; se um log os contiver, remova da evidência e me avise. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy].
[T] Tipo de saída
Arquivos: docs/evidencias/T-06_coleta_duas_execucoes.txt (nota ao final) e docs/evidencias/T-06_coleta_bucket_real.txt (novo). Mostre o plano em tópicos e espere minha confirmação antes de executar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-02, RNF-03), specs/tasks.md (T-06) e docs/evidencias/T-06_coleta_duas_execucoes.txt. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado. Execute o plano.
2. (Sem mensagem nova. O aluno aprovou, na tela do Codex, o pedido de permissão de acesso à rede para executar fora do sandbox, e a repetição das duas coletas ficou dentro da autorização do Prompt 14.)

**Data:** 2026-11-14, <<hora do envio>> (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/silver.py`, `tests/test_silver_prefix.py` e `docs/evidencias/T-08_prefixo_silver.txt`.
- **Confirmação do plano:** confirmado pelo aluno, com acréscimos (testes escritos e executados antes da proteção, suíte completa depois, commits separados). Sem autorização de escrita no bucket nesta tarefa. A mensagem seguinte do aluno foi recusada pelo agente por um filtro de segurança indevido e foi reenviada em versão curta.
- **Resultado:** proteção aplicada nos gravadores local e S3 e na gravação de cada tabela; o `main` recusa `GROUP_ID` diferente de 23651 antes de criar os lagos; testes novos falharam antes (6 de 8) e passaram depois; suíte completa com 72 passed. Análise do rebuild parcial entregue sem alteração de código, decisão pendente em ADR.

Prompt 15 (T-08, parte 2): proteger a escrita da silver por prefixo

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-08, parte 2 (specs/tasks.md): aplicar a proteção de prefixo à escrita da silver. Requisito: RNF-03 (nunca escrever no prefixo de outra coleção).
[R] Pedido
Hoje a proteção existe em src/prefixo.py (validar_chave) e já é aplicada no coletor, mas os gravadores da silver (src/silver.py, camadas local e S3) ainda não a usam.
1. Em src/silver.py, aplique validar_chave a toda chave gravada, tanto no destino local quanto no S3, antes de qualquer escrita (inclusive tabelas, quarentena e arquivos auxiliares). Reaproveite src/prefixo.py; não duplique a regra.
2. Verifique se o main de src/silver.py recusa GROUP_ID diferente de 23651, como o main do coletor faz. Se não recusa, aplique a mesma recusa.
3. Escreva testes em tests/ (arquivo novo, por exemplo tests/test_silver_prefix.py) com armazenamento local temporário (tmp_path) e doubles em memória para o S3, sem rede: grava em group_id=23651 passa; grava em outro group_id é recusado; chave sem group_id é recusada; a recusa acontece antes de qualquer escrita; GROUP_ID diferente de 23651 faz o main recusar. Cada teste deve falhar sem a proteção e passar com ela.
4. ANÁLISE, SEM IMPLEMENTAR: hoje a silver grava a tabela colecao antes de ler o bruto. Descreva, com base no código, o que sobra no destino se um rebuild falhar no meio (por exemplo, falha de rede com --destino s3) e proponha, em até três alternativas com custo e risco de cada uma, como evitar uma silver parcial. Não altere o código por causa desse item: a escolha é minha e vai em ADR.
[A] Ajustes
Não rode collect, upload, backfill-ptax nem rebuild --destino s3: não autorizo nenhuma gravação no bucket nesta tarefa. Não altere o coletor, exceto se o item 2 exigir algo mínimo em src/prefixo.py, e então me avise antes. Não leia nem imprima .env. Sem segredos em evidências. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com o código e a evidência em commits separados.
[T] Tipo de saída
Arquivos: src/silver.py (alterado), tests/test_silver_prefix.py (novo) e docs/evidencias/T-08_prefixo_silver.txt (saída real de python -m pytest tests/test_silver_prefix.py e de python -m pytest). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RNF-03, RF-05, RF-06), specs/tasks.md (T-08), src/prefixo.py, src/silver.py e tests/test_prefix_isolation.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado. Pode editar. Acréscimos:Ordem: escreva primeiro tests/test_silver_prefix.py e rode-o ANTES de alterar src/silver.py; os testes de recusa devem falhar nessa execução. Só depois aplique a proteção e rode de novo. Registre as duas saídas em docs/evidencias/T-08_prefixo_silver.txt (antes: falhando; depois: passando). Depois, rode python -m pytest completo e mostre a contagem; os 64 testes existentes devem continuar passando.Proponha commits separados: código e testes juntos, evidência à parte.
2. Continue de onde parou. Grave docs/evidencias/T-08_prefixo_silver.txt com as três saídas reais: testes novos antes da alteração, depois da alteração, e a suíte completa. Depois entregue o relatório do item 4. Não altere mais nada.

**Data:** 2026-11-14, 00h20 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `tests/test_ptax_backfill.py` e `docs/evidencias/T-09_backfill_ptax.txt`.
- **Confirmação do plano:** confirmado pelo aluno, com a autorização expressa de `backfill-ptax --de 2026-10-24 --ate 2026-10-30`, executado duas vezes, gravando só no prefixo `raw/bcb_ptax/group_id=23651/`. O intervalo foi escolhido pelo aluno depois de uma listagem somente leitura que mostrou o primeiro dia de preço em 2026-10-31 e nenhuma PTAX anterior no bucket.
- **Resultado:** 7 testes novos e 79 na suíte completa. O backfill gravou 7 chaves (duas com "sem boletim no dia", cinco com fechamento); a segunda execução retornou "ja existia" nas sete. Os 14 objetos preexistentes não foram alterados, o que foi confirmado pela data de modificação. A revisão encontrou um ETag transcrito errado na evidência (data=2026-11-05), corrigido por nota datada. A especificação não cobre intervalo, feriados nem lacunas do backfill; lacuna aberta, decisão do aluno.

Prompt 16 (T-09): teste e evidência do backfill de PTAX histórica

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-09 (specs/tasks.md), backfill de PTAX histórica sem alterar objetos brutos existentes. Requisitos: RF-01, RF-02, RF-08 e RNF-03.
[R] Pedido
O comando python -m src.collector backfill-ptax já existe. Falta teste e evidência.
1. Escreva tests/test_ptax_backfill.py, sem rede (armazenamento local em tmp_path e resposta do BCB simulada): grava a cotação de uma data que ainda não existe; não sobrescreve nem altera objeto bruto existente (compare bytes antes e depois); data sem boletim de fechamento NÃO gera objeto e fica registrada como lacuna, sem valor inventado; toda chave gravada está em group_id=23651; GROUP_ID alheio é recusado.
2. Rode python -m pytest tests/test_ptax_backfill.py e depois python -m pytest.
3. NÃO execute backfill-ptax real nesta etapa. No plano, mostre: o comportamento do código (de onde vem o intervalo de datas, o que ele faz com feriado e fim de semana), o intervalo exato que seria consultado, quantas chaves seriam criadas e quantas já existem, e o comando SOMENTE LEITURA que você usará para listar, antes e depois, as chaves de raw/bcb_ptax/group_id=23651/ com tamanho e ETag. Diga também se a especificação (RF-01, RF-02, RF-08) cobre o backfill e, se não cobrir, aponte a lacuna sem preenchê-la.
[A] Ajustes
Nenhuma gravação no bucket até eu autorizar de forma expressa na minha confirmação do plano. Não rode collect, upload nem rebuild. Não leia nem imprima .env. Sem segredos nas evidências. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e evidência em commits separados.
[T] Tipo de saída
Arquivos: tests/test_ptax_backfill.py (novo) e docs/evidencias/T-09_backfill_ptax.txt (saída do teste, listagem antes e depois, log do backfill, confirmação de prefixo e de imutabilidade). Mostre o plano em tópicos e espere minha confirmação antes de editar ou executar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-01, RF-02, RF-08, RNF-03), specs/tasks.md (T-09), src/collector.py e tests/test_collector.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
Confirmado. Ajustes ao plano:
1. O teste de dia sem boletim deve descrever o comportamento real: resposta vazia em data histórica grava objeto com a marca "sem boletim no dia" e nenhum valor; resposta não vazia sem fechamento é ignorada. Acrescente um teste de que a silver ignora esse objeto, sem criar linha de câmbio nem valor zero; se falhar, reporte, não altere src/.
2. Registre na evidência que a especificação (RF-01, RF-02, RF-08) não cobre intervalo, feriados nem lacunas do backfill; não preencha a lacuna.
3. Somente leitura, sem rede: liste as datas de cambio_diario na silver local em data_local/silver_t08_b_retry e diga se a data de cotação 2026-10-30 já aparece. Somente leitura no bucket: leia o objeto raw/bcb_ptax/group_id=23651/data=2026-10-31/cotacao.json e informe qual data de cotação ele contém, sem imprimir endpoint nem credenciais. Registre as duas respostas na evidência.
4. AUTORIZAÇÃO EXPRESSA: autorizo executar python -m src.collector backfill-ptax --de 2026-10-24 --ate 2026-10-30, uma vez, gravando no bucket compartilhado SOMENTE no prefixo raw/bcb_ptax/group_id=23651/. Depois autorizo repetir o mesmo comando uma segunda vez para provar "ja existia". Antes e depois de cada execução, rode o comando somente leitura de listagem (chave, tamanho e ETag) e prove que nenhum objeto existente mudou. Se o comando precisar de permissão de rede fora do sandbox, solicite-a. Não rode collect, upload nem rebuild. Não leia nem imprima .env. Sem segredos, sem host de endpoint na evidência.

**Data:** 2026-11-14, 00h40 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/fx_asof.py`, `tests/test_fx_asof.py`, `requirements.txt` e `docs/evidencias/T-10_asof.txt`.
- **Confirmação do plano:** o Codex parou e perguntou duas coisas: se podia adicionar `duckdb` ao `requirements.txt` e qual cotação (compra ou venda) converte `market_price`, porque o RF-08 não define. O aluno autorizou o `duckdb` com versão fixa e escolheu `cotacao_compra` como padrão, com a cotação como parâmetro, como hipótese com validação pendente e ADR pendente. Duas mensagens do aluno foram recusadas pelo agente por um filtro de segurança indevido e reenviadas em versão curta.
- **Resultado:** testes escritos e executados antes da implementação (5 falhas por módulo inexistente), depois 15 passed no par de arquivos e 84 passed na suíte. O aviso `fetch_arrow_table()` foi corrigido para `to_arrow_table()`, e as duas execuções finais ficaram sem avisos.

Prompt 17 (T-10): conversão para reais por ASOF JOIN e teste da semana de 09 a 13/10/2026

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-10 (specs/tasks.md), conversão para reais por ASOF JOIN, com teste da semana de 09/10 a 13/10/2026. Requisitos: RF-08, RF-09, RNF-01 e RNF-02.
[R] Pedido
O coletor já reconhece o rótulo "Fechamento PTAX" (coberto por tests/test_collector.py). O ASOF JOIN ainda não existe.
1. Implemente em src/ (módulo novo, por exemplo src/fx_asof.py) uma função que associa a cada preço em dólar a última PTAX de fechamento conhecida até a data do preço, inclusive, nunca posterior, usando o ASOF JOIN do DuckDB, e calcula o preço em reais. Entrada: a tabela de preços e a de câmbio no contrato da silver; leia src/silver.py e specs/spec.md para os nomes das colunas.
2. Regras: nulo não é zero. Se não houver PTAX até a data do preço, o preço em reais fica nulo, nunca zero e nunca a PTAX do dia seguinte. Registre a data da PTAX usada em cada linha (coluna extra), para auditoria.
3. Escreva tests/test_fx_asof.py com dados fixos, sem rede e sem bucket, cobrindo a semana de 09/10 a 13/10/2026 (09/10 sexta, 10/10 sábado, 11/10 domingo, 12/10 segunda-feira feriado nacional sem PTAX, 13/10 terça). Inclua: a PTAX de 09/10 é a usada nos preços de 10, 11 e 12/10; a de 13/10 só vale para 13/10; uma linha de câmbio com data posterior ao preço e taxa muito diferente (armadilha) nunca é usada; preço anterior à primeira PTAX fica nulo; preço na mesma data da PTAX usa essa PTAX. Cada teste deve falhar se o ASOF usasse data posterior.
4. Se RF-08 não definir qual cotação (compra ou venda) converte o preço de mercado, aponte como lacuna e pergunte; não escolha. Se duckdb não estiver em requirements.txt, pare e pergunte antes de adicionar qualquer dependência.
[A] Ajustes
Não rode collect, upload, backfill-ptax nem rebuild; não toque no bucket. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py nem src/silver.py. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/fx_asof.py (novo), tests/test_fx_asof.py (novo) e docs/evidencias/T-10_asof.txt (saída real de python -m pytest tests/test_fx_asof.py tests/test_collector.py e da suíte completa; os testes novos escritos e executados antes da implementação, falhando, e depois passando). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-08, RF-09, RNF-01, RNF-02), specs/tasks.md (T-10), specs/plan.md (onde o ASOF entra), src/silver.py (contrato de preco_diario e cambio_diario), requirements.txt e tests/test_collector.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Respostas: (1) Autorizo adicionar duckdb ao requirements.txt, com a versão exata instalada (o ambiente é Python 3.14). Rode pip install -r requirements.txt e a suíte completa para provar que nada quebrou. (2) Use cotacao_compra para converter market_price. Faça a cotação ser um parâmetro da função (valores "venda" e "compra"), com "compra" como padrão, e cubra as duas nos testes. Registre na evidência e no docstring do módulo que a escolha é decisão do aluno em 2026-11-14, hipótese com validação pendente e ADR pendente, e que o RF-08 e as demais seções da especificação não a definem. Siga o plano: testes primeiro, executados e falhando, depois a implementação.
2. Continue de onde parou. Grave docs/evidencias/T-10_asof.txt com as saídas reais: os testes novos antes da implementação (falhando), depois da implementação (passando) e a suíte completa. Mostre também o texto dos 6 avisos do pytest. Se a execução antes da implementação não foi feita, diga; não simule.
3. Corrija o aviso: troque fetch_arrow_table() por to_arrow_table() em src/fx_asof.py e rode python -m pytest tests/test_fx_asof.py tests/test_collector.py e depois a suíte completa. Os 6 avisos devem desaparecer. Acrescente ao FINAL de docs/evidencias/T-10_asof.txt uma seção datada com essas duas execuções, sem reescrever o que já está lá. Não altere mais nada.

**Data:** 2026-11-14, 01h02 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/gold.py`, `tests/test_gold_schema.py` e `docs/evidencias/T-11_gold.txt`.
- **Confirmação do plano:** o Codex informou que a especificação e o plano não definem nomes de tabelas, colunas nem chaves da gold e propôs um esquema (fato de preço e de câmbio; dimensões de produto, coleção, data e acabamento), que o aluno confirmou. Depois o aluno listou, em modo somente leitura, o padrão de chaves dos outros grupos no bucket (`gold/group_id=<id>/<tabela>.parquet`) e pediu a correção do layout das chaves, sem gravar no bucket. Uma terceira mensagem pediu a limpeza do código e o texto da consulta na evidência.
- **Resultado:** testes escritos e executados antes da implementação (8 falhas por módulo inexistente); depois 8 passed na gold e 92 passed na suíte. Gold construída apenas em pasta local temporária, com 0 chaves órfãs nas cinco relações; nenhuma leitura ou gravação no bucket. Decisão do aluno: gold em Parquet no bucket (`gold/group_id=23651/`), reconstruída a cada execução regravando as mesmas chaves, sem apagar; a emenda correspondente ao AGENTS.md e as ADRs seguem pendentes. O padrão de chaves veio da observação dos outros grupos, não de contrato escrito; pergunta ao professor pendente.

Prompt 18 (T-11): gold em esquema estrela

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-11 (specs/tasks.md), gold em esquema estrela. Requisitos: RF-06, RF-07 e RNF-01.
[R] Pedido
Decisão do aluno: a gold fica como Parquets no bucket, no prefixo group_id=23651, reconstruída a cada execução (regrava as mesmas chaves; nunca apaga objeto) e lendo a silver da mesma camada de armazenamento (--fonte local|s3, --destino local|s3), como src/silver.py. Esta tarefa NÃO grava no bucket.
1. Crie src/gold.py: lê as tabelas da silver (colecao, produto, preco_diario, cambio_diario) e grava em Parquet: fato de preço, dimensões de produto, coleção, data e acabamento, e fato de câmbio diário (o que a especificação e o plano definirem). Reaproveite a camada de armazenamento e a validação de prefixo (validar_chave) de src/silver.py e src/prefixo.py; chaves no padrão gold/<tabela>/group_id=23651/<tabela>.parquet. Reaproveite src/fx_asof.py para o preço em reais; não duplique a lógica do ASOF.
2. Preserve a regra: nulo não é zero (preço em reais nulo quando não houver PTAX anterior). Code Card permanece nas tabelas (as exclusões valem nas perguntas, não no esquema). Se a especificação ou o plano não definirem nomes de tabela ou coluna, proponha e pergunte; não invente.
3. Crie o comando python -m src.gold build --fonte local|s3 --destino local|s3, com a mesma recusa de GROUP_ID diferente de 23651 antes de criar qualquer camada.
4. Escreva tests/test_gold_schema.py, sem rede e sem bucket (armazenamento local em tmp_path): as tabelas e colunas esperadas; relações entre fato e dimensões sem chave órfã; reconstruir duas vezes dá resultado idêntico; toda chave gravada está em group_id=23651; chave de outro group_id é recusada antes de qualquer escrita; o preço em reais usa a última PTAX até a data do preço.
[A] Ajustes
NÃO execute python -m src.gold build --destino s3, nem rebuild, collect, upload ou backfill-ptax; nenhuma gravação no bucket. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py nem src/fx_asof.py; se achar que precisa, pergunte. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/gold.py (novo), tests/test_gold_schema.py (novo) e docs/evidencias/T-11_gold.txt (saída real dos testes e uma consulta DuckDB sobre uma gold construída em pasta local temporária, mostrando fatos, dimensões e relações). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-06, RF-07, RNF-01), specs/tasks.md (T-11), specs/plan.md (modelo da gold), src/silver.py, src/prefixo.py, src/fx_asof.py e docs/adr/. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmado.
2. Ajuste na T-11, antes de qualquer commit:
(1) O padrão de caminho da gold usado pelos outros grupos do bucket é gold/group_id=<id>/<tabela>.parquet (por exemplo gold/group_id=23651/dim_produto.parquet), e não gold/<tabela>/group_id=<id>/<tabela>.parquet. Troque o formato das chaves em src/gold.py e nos testes para gold/group_id=23651/<tabela>.parquet, concentrando a montagem da chave em uma única função. validar_chave deve continuar valendo.
(2) Explique, mostrando o diff, o que você mudou no "teste de inspeção de caminhos" depois da implementação e por quê. Não afrouxe nenhuma verificação para fazer o teste passar.
(3) Rode os testes e a suíte completa de novo e acrescente ao FINAL de docs/evidencias/T-11_gold.txt uma seção datada (com tee -a), sem reescrever o que já está lá.
Não altere src/collector.py, src/silver.py nem src/fx_asof.py. Não grave no bucket.
3. Ajustes finais na T-11, sem mudar comportamento:
(1) Em src/gold.py, remova a variável base e o del base em _ler_silver (e o comentário que os acompanha), e remova o "for _ in [0]" da compreensão de dim_colecao. Remova imports não usados em src/gold.py e tests/test_gold_schema.py, se houver.
(2) Rode python -m pytest tests/test_gold_schema.py e a suíte completa; os resultados devem continuar 8 passed e 92 passed.
(3) Acrescente ao FINAL de docs/evidencias/T-11_gold.txt (com tee -a, sem reescrever) uma seção datada com o texto exato da consulta DuckDB e do comando que produziu as linhas por tabela, as cinco contagens de chaves órfãs e o resultado do ASOF, e a saída real de rodá-los de novo sobre uma gold construída em pasta local temporária.
Não altere src/collector.py, src/silver.py nem src/fx_asof.py. Não grave no bucket.

**Data:** 2026-11-14, 11h21 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/decomposicao.py`, `tests/test_decomposition.py` e `docs/evidencias/T-12_decomposicao.txt`.
- **Confirmação do plano:** o Codex perguntou se podia obter a taxa pela razão `market_price_brl / market_price` e se a contagem de exclusões deveria incluir os casos de preço em reais nulo e de linha ausente. O aluno confirmou a taxa implícita e mandou separar as exclusões por cinco motivos (decisão do aluno, porque o RF-10 não a define; ADR pendente).
- **Resultado:** testes escritos antes da implementação (erro de coleta por módulo inexistente); depois 8 passed e 1 failed, e o teste com expectativa errada (limite igual ao preço, quando a regra é estritamente maior) foi corrigido; 9 passed e 101 passed na suíte. Exemplo numérico: efeito da carta 20%, do câmbio 20%, cruzado 4%, variação em reais 44%.

Prompt 19 (T-12): decomposição da variação em reais

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-12 (specs/tasks.md), decomposição da variação em reais em efeito da carta, efeito do câmbio e efeito cruzado. Requisitos: RF-10 e RNF-01; objetivo OBJ-01.
[R] Pedido
1. Crie em src/ um módulo novo (por exemplo src/decomposicao.py) com uma função que, para cada carta e acabamento, calcula a variação percentual em reais entre duas datas e a decompõe conforme o OBJ-01: (1 + r_brl) = (1 + r_usd) × (1 + r_cambio), ou seja, efeito da carta = r_usd, efeito do câmbio = r_cambio e efeito cruzado = r_usd × r_cambio, de modo que r_brl = r_usd + r_cambio + r_usd × r_cambio. A entrada são as linhas de fato_preco_diario e dim_produto da gold (src/gold.py); o r_cambio vem da PTAX efetivamente usada em cada ponta (data_ptax_usada, já resolvida pelo ASOF de src/fx_asof.py). Não duplique a lógica do ASOF.
2. Regras do enunciado: só entram cartas (não selados) com market_price acima de US$ 1 no primeiro dia do período; Code Card fica fora (veja em src/silver.py como ele é identificado); preço nulo em qualquer ponta exclui a carta do resultado, que registra quantas foram excluídas por esse motivo, nunca vira zero. O limiar de US$ 1 é parâmetro, com 1,00 como padrão.
3. O período (primeiro e último dia, ou duas datas escolhidas) e o tratamento de qualquer caso que a especificação ou o OBJ-01 não definam: leia specs/spec.md (RF-10) e docs/01_objetivos_negocio.md (OBJ-01) e, se houver lacuna, pergunte; não escolha.
4. Escreva tests/test_decomposition.py com dados fixos, sem rede e sem bucket: a identidade (1 + r_brl) = (1 + r_usd)(1 + r_cambio) vale com tolerância de 1e-12 para cada carta; os três efeitos somam r_brl; carta com market_price igual ou abaixo de US$ 1 no primeiro dia fica fora; Code Card fica fora; selado fica fora; preço nulo em uma ponta exclui a carta e entra na contagem de excluídas; câmbio estável gera efeito do câmbio zero e cruzado zero; carta estável com câmbio em alta gera só efeito do câmbio.
[A] Ajustes
Não rode collect, upload, backfill-ptax, rebuild nem gold build; não toque no bucket. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py, src/fx_asof.py nem src/gold.py; se achar que precisa, pergunte. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/decomposicao.py (novo), tests/test_decomposition.py (novo) e docs/evidencias/T-12_decomposicao.txt (saída real dos testes e da suíte completa; um exemplo numérico com os três efeitos de uma carta de dados fixos). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-10, RNF-01), docs/01_objetivos_negocio.md (OBJ-01), specs/tasks.md (T-12), specs/plan.md, src/gold.py, src/fx_asof.py e src/silver.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Respostas:
(1) Sim: use a taxa implícita market_price_brl / market_price em cada ponta, identificando a PTAX pela data_ptax_usada. Se market_price for exatamente 0 em qualquer ponta, exclua a carta e conte num motivo próprio; não divida por zero.
(2) Sim, mas separe a contagem por motivo, sem somar num número só: (a) abaixo do limiar no primeiro dia; (b) sem linha de fato ou preço nulo no primeiro dia; (c) sem linha de fato ou preço nulo no último dia; (d) market_price presente e market_price_brl nulo por falta de PTAX; (e) market_price igual a zero. Combinação sem linha de fato numa das datas entra no motivo (b) ou (c) da data correspondente. Selados e Code Card ficam fora por definição de escopo e não entram nessa contagem. Registre na evidência que a separação por motivo é decisão do aluno em 2026-11-14, porque o RF-10 não a define, com ADR pendente.
O período padrão é o primeiro e o último dia presentes no fato, como o OBJ-01 define, com datas explícitas como parâmetros. Siga o plano: testes primeiro, executados e falhando, depois a implementação.

**Data:** 2026-11-14, 11h36 (Brasília).
- **Quem enviou:** CaioBarthasar23.
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/selado_vs_cartas.py`, `tests/test_sealed_vs_singles_metrics.py` e `docs/evidencias/T-13_selado_vs_cartas.txt`.
- **Confirmação do plano:** o Codex quantificou, na silver local, 79 pares (produto, acabamento) entre as cartas das cinco raridades e 0 produtos com mais de um acabamento, e perguntou quatro regras. O aluno respondeu: filtro mínimo em dólar estritamente maior que o limite, aplicado às duas cestas; série só com as datas presentes no fato; linha duplicada levanta erro. As decisões de raridades (sem ACE SPEC Rare) e de cesta fixa com preço carregado foram tomadas pelo aluno antes, como hipóteses com validação pendente e ADR pendente.
- **Resultado:** testes escritos antes da implementação (erro de coleta por módulo inexistente); depois 8 passed e 1 failed (nome de campo divergente entre teste e módulo, padronizado); dois testes acrescentados depois da implementação, um deles com falha de fixture corrigida; 11 testes novos e 112 na suíte, sem avisos. Exemplo numérico: média dos selados 20 para 30 (índice 150) e soma das cartas 30 para 40 (índice 133,33).

Prompt 20 (T-13): selados contra cartas Double Rare em diante, índice base 100

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-13 (specs/tasks.md), comparação em índice base 100 entre a média dos produtos selados e a soma dos preços das cartas de raridade Double Rare em diante. Requisitos: RF-11 (pergunta 2) e RNF-01; objetivo OBJ-02.
[R] Pedido
Decisões do aluno em 2026-11-14 (hipóteses com validação pendente, ADR pendente): (A) as raridades que contam como "Double Rare em diante" são Double Rare, Illustration Rare, Ultra Rare, Special Illustration Rare e Hyper Rare, sem ACE SPEC Rare, e essa lista é parâmetro; (1) a cesta é fixa e formada pelos itens com preço no primeiro dia; nos dias em que um item da cesta não tem preço, usa-se o último preço observado, marcando esse dia como carregado, sem gravar nada na silver.
1. Crie em src/ um módulo novo (por exemplo src/selado_vs_cartas.py) com uma função que recebe as linhas de fato_preco_diario e dim_produto da gold (src/gold.py) e devolve a série diária: data, média dos preços dos selados, soma dos preços das cartas elegíveis, índice base 100 de cada uma (100 × valor do dia ÷ valor do primeiro dia), quantidade de itens de cada cesta e quantidade de itens com preço carregado em cada dia.
2. Regras: selado é tipo_produto "selado" e carta é tipo_produto "carta"; só entram cartas com as raridades da lista; Code Card fica fora por não estar na lista. O item da cesta é o par (product_id, acabamento). A moeda é parâmetro: "brl" (padrão, usa market_price_brl) ou "usd" (usa market_price). Um filtro de preço mínimo em dólar é parâmetro opcional (padrão desligado), aplicado no primeiro dia. Preço nulo na moeda escolhida não vale como preço (nulo não é zero); item sem preço no primeiro dia não entra na cesta e item novo depois do primeiro dia nunca entra. Se a cesta de selados ou a de cartas ficar vazia, ou se o valor do primeiro dia for zero, levante ValueError com mensagem clara.
3. O período padrão é o primeiro e o último dia presentes no fato, com datas explícitas como parâmetros. Se a especificação não definir algum caso, pergunte; não escolha.
4. Quantificação, somente leitura e sem rede: na silver local data_local/silver_t08_b_retry, informe quantos pares (product_id, acabamento) existem para as cartas das raridades da lista e quantos produtos têm mais de um acabamento. Não altere nada por causa disso: a decisão é minha.
5. Escreva tests/test_sealed_vs_singles_metrics.py com dados fixos, sem rede e sem bucket: os dois índices valem 100 no primeiro dia; média simples dos selados e soma das cartas conferidas à mão; só as raridades da lista entram (ACE SPEC Rare fica fora por padrão e entra se a lista for alterada); Code Card e raridades abaixo de Double Rare ficam fora; item novo depois do primeiro dia não entra; dia sem preço usa o último preço observado e é contado como carregado; preço nulo na moeda escolhida não vira zero; moeda "usd" e "brl" dão índices diferentes quando o câmbio muda; filtro de preço mínimo em dólar aplicado só no primeiro dia; cesta vazia levanta ValueError.
[A] Ajustes
Não rode collect, upload, backfill-ptax, rebuild nem gold build; não toque no bucket. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py, src/fx_asof.py, src/gold.py nem src/decomposicao.py; se achar que precisa, pergunte. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Se um teste falhar depois da implementação, explique na evidência por que e o que mudou, sem afrouxar a verificação. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/selado_vs_cartas.py (novo), tests/test_sealed_vs_singles_metrics.py (novo) e docs/evidencias/T-13_selado_vs_cartas.txt (saída real dos testes e da suíte completa; um exemplo numérico com a média dos selados, a soma das cartas e os dois índices de dados fixos; a resposta do item 4; as duas decisões do aluno registradas como hipótese com validação pendente). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-11, RNF-01), docs/01_objetivos_negocio.md (OBJ-02), specs/tasks.md (T-13), specs/plan.md, src/gold.py e src/decomposicao.py (como padrão de estilo). Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Respostas:
1. O filtro mínimo em dólar exige preço estritamente acima do limite (>), como a T-12 e o enunciado ("acima de US$ 1").
2. O filtro vale para as duas cestas, selados e cartas, no primeiro dia; padrão desligado.
3. A série contém apenas as datas presentes no fato. Não crie datas ausentes nem carregue preços para uma data inteira que não existe. O preço carregado vale só para um item sem preço numa data que existe no fato.
4. Mais de uma linha para o mesmo par (product_id, acabamento) e data: levante ValueError.
Registre na evidência que as respostas 1 e 2 são decisão do aluno em 2026-11-14 (o enunciado não as define; ADR pendente) e que a resposta 3 vem da regra do AGENTS.md ("dia sem coleta é lacuna declarada, nunca preenchida"). Registre também o resultado da quantificação (79 pares, 0 produtos com mais de um acabamento). Siga o plano: testes primeiro, executados e falhando, depois a implementação.

**Data:** 2026-11-14, 11h56 (Brasília).
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/comparacao_colecoes.py`, `tests/test_collection_comparison.py` e `docs/evidencias/T-14_comparacao_colecoes.txt`.
- **Confirmação do plano:** o Codex apresentou o plano sem perguntas e o aluno confirmou. Em duas tentativas na sessão antiga o Codex recusou a tarefa dizendo ser assistente de pesquisa sobre sistemas eleitorais e de votação, sem ler arquivos nem acessar o bucket; o prompt só foi aceito numa sessão nova.
- **Resultado:** testes escritos antes da implementação (erro de coleta por módulo inexistente); depois 9 passed e 121 na suíte. A leitura autorizada do item 3 (outros grupos) falhou com InvalidAccessKeyId no endpoint antigo e ficou pendente. A revisão do aluno encontrou lacunas de regra e de teste, corrigidas no Prompt 22.

Prompt 21 (T-14): comparação do valor das coleções em reais e índices base 100

Contexto: projeto acadêmico de engenharia de dados sobre preços de cartas Pokémon colecionáveis (TCGplayer, PTAX, CDI). Não envolve eleições, votação nem dados pessoais.
[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-14 (specs/tasks.md), valor diário da coleção em reais e índices base 100 por coleção e da PTAX, comparando as coleções da turma. Requisitos: RF-11 (pergunta 3) e RNF-01; objetivo OBJ-03.
[R] Pedido
Decisões do aluno em 2026-11-14 (hipóteses com validação pendente, ADR pendente): (1) o exemplar de cada carta é o acabamento de menor market_price_brl no primeiro dia do período comum, entre os acabamentos com preço nesse dia (empate: ordem alfabética do acabamento), e esse acabamento fica fixo no resto do período; (2) o período comum é formado pelas datas presentes em todas as coleções disponíveis, e a cobertura de cada coleção fica registrada; (3) a conversão para reais de todas as coleções usa a PTAX do projeto e a cotação padrão compra, reaproveitando src/fx_asof.py.
1. Crie em src/ um módulo novo (por exemplo src/comparacao_colecoes.py) com uma função que recebe, para cada coleção (group_id), as linhas de preco_diario e de produto no contrato da silver, mais as linhas de cambio_diario, e devolve: o período comum; as coleções disponíveis e as excluídas, cada uma com o motivo; a cobertura de cada coleção; a série diária do valor da coleção em reais (soma dos preços do exemplar escolhido de cada carta); o índice base 100 de cada coleção no primeiro dia do período comum; e o índice base 100 da PTAX no mesmo período, derivado da mesma PTAX usada na conversão. Não duplique a lógica do ASOF.
2. Regras do enunciado: só entram cartas (tipo_produto "carta"); Code Card fica fora, pela raridade "Code Card"; selados ficam fora. Preço nulo não vale como preço (nulo não é zero). Item sem preço num dia presente no período comum usa o último preço observado, contado como carregado, como na T-13 (src/selado_vs_cartas.py é o padrão de estilo); a carta que não tem preço em reais no primeiro dia do período comum não entra na coleção. Coleção sem nenhuma carta elegível no primeiro dia sai da comparação, registrada com o motivo. A moeda é parâmetro ("brl" padrão, "usd"), e o filtro de preço mínimo em dólar é parâmetro opcional (padrão desligado), estritamente maior que o limite, aplicado no primeiro dia.
3. Leitura somente leitura dos outros grupos. AUTORIZAÇÃO EXPRESSA, SOMENTE LEITURA: leia no bucket compartilhado os objetos silver/colecao, silver/produto, silver/cambio_diario e silver/preco_diario dos outros group_id que existirem, apenas para (a) listar as coleções e o período de datas de cada uma, (b) comparar os nomes e tipos das colunas com o nosso contrato da silver, (c) listar, em contagens agregadas por grupo, os valores distintos de tipo_produto e de raridade (o filtro da carta e do Code Card depende desses textos). Não imprima linhas individuais de preço, nome de aluno nem credenciais, e não escreva nada em nenhum prefixo. Solicite a permissão de rede fora do sandbox se precisar. Registre o resultado na evidência e sinalize qualquer divergência de contrato ou de valor; não altere nada por causa dela, a decisão é minha.
4. Escreva tests/test_collection_comparison.py com dados fixos de pelo menos três coleções, sem rede e sem bucket: o período comum é a interseção das datas das coleções disponíveis; os índices valem 100 no primeiro dia comum, inclusive o da PTAX; o valor diário é a soma do exemplar de cada carta; o acabamento de menor preço no primeiro dia é escolhido e permanece fixo mesmo que outro fique mais barato depois; empate de preço desempata pela ordem do acabamento; Code Card e selado ficam fora; preço carregado é contado; coleção sem carta elegível no primeiro dia é excluída com motivo; a cobertura é calculada; o resultado não depende da ordem em que as coleções são fornecidas; moeda "usd" e "brl" dão índices diferentes quando o câmbio muda; filtro de preço mínimo em dólar estrito aplicado só no primeiro dia; linha duplicada para (coleção, produto, acabamento, data) levanta ValueError.
[A] Ajustes
A única leitura no bucket autorizada é a do item 3. Não rode collect, upload, backfill-ptax, rebuild nem gold build e não grave nada no bucket. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py, src/fx_asof.py, src/gold.py, src/decomposicao.py nem src/selado_vs_cartas.py; se achar que precisa, pergunte. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Se um teste falhar depois da implementação, ou se acrescentar teste depois, explique na evidência, sem afrouxar a verificação. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/comparacao_colecoes.py (novo), tests/test_collection_comparison.py (novo) e docs/evidencias/T-14_comparacao_colecoes.txt (saída real dos testes e da suíte completa; um exemplo numérico com três coleções de dados fixos; o resultado da leitura do item 3; as três decisões do aluno registradas como hipótese com validação pendente). Mostre o plano em tópicos e espere minha confirmação antes de editar ou ler o bucket. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-11, RNF-01), docs/01_objetivos_negocio.md (OBJ-03), specs/tasks.md (T-14), specs/plan.md, src/fx_asof.py, src/selado_vs_cartas.py, src/silver.py e src/gold.py. Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmação do plano (sessão nova do Codex): "Confirmado. Execute o plano da T-14 como descrito, incluindo a leitura somente leitura autorizada no item 3. Não grave nada no bucket."

**Data:** 2026-11-14, 16h21 (Brasília).
- **Agente e modelo:** Codex, GPT-6.
- **Arquivos alterados:** `src/comparacao_colecoes.py`, `tests/test_collection_comparison.py` e `docs/evidencias/T-14_comparacao_colecoes.txt`.
- **Confirmação do plano:** o Codex apresentou o plano em quatro itens, sem perguntas, e o aluno confirmou.
- **Resultado:** quatro testes de regressão escritos antes da correção; dois falharam (preço nulo contado como dia com preço e coleção excluída restringindo o período) e dois já passavam (acabamento fixo e carta que cai abaixo do limite em dólar). Depois da correção, 13 passed no arquivo e 125 na suíte. Ao aplicar a correção o Codex sobrescreveu o arquivo de evidência inteiro, e não só o exemplo numérico; o aluno recompôs a Parte 1 a partir da saída da primeira revisão e registrou isso no próprio arquivo.

Prompt 22 (T-14): correção do período comum e testes de regressão

[C] Personagem
Você é o engenheiro que corrige a T-14 (specs/tasks.md) após revisão. Requisitos: RF-11 e RNF-01.
[R] Pedido
Corrija src/comparacao_colecoes.py e tests/test_collection_comparison.py:
1. (a) Linha com market_price nulo não conta como data com preço, nem na cobertura (dias_com_preco) nem no período comum. (b) Coleção sem nenhuma data com preço não nulo é excluída com motivo. (c) Coleção sem carta elegível no primeiro dia sai e deixa de restringir o período; recalcule o período com as que sobram e repita até estabilizar; cada exclusão registra o motivo. Decisão do aluno em 2026-11-14 (hipótese, validação pendente, ADR pendente).
2. Testes novos, escritos e executados antes da correção, mostrando a falha: (a) o acabamento escolhido no primeiro dia permanece mesmo quando outro fica mais barato num dia que pertence ao período comum; (b) uma carta escolhida cai abaixo do limite em dólar depois do primeiro dia e continua na série; (c) linha com preço nulo não conta como dia com preço na cobertura; (d) coleção excluída não encolhe o período das demais.
3. Na evidência, substitua o exemplo numérico por saída real: chame calcular_comparacao_colecoes com as fixtures do teste, grave a saída com tee, sem reformatar. Acrescente nota: o exemplo anterior tinha formato diferente da função. Detalhe na nota qual fixture foi ajustada.
[A] Ajustes
Não toque em nenhum outro módulo. Não leia o bucket. Sem commit nem push. Nenhum teste existente é afrouxado; explique na evidência qualquer teste alterado.
[T] Tipo de saída
Arquivos alterados e saída real dos testes (novos e suíte). Mostre o plano e espere confirmação antes de editar.
[E] Extras
Pare ao terminar e liste perguntas abertas.

Respostas do aluno ao Codex:
1. Confirmação do plano: "Confirmado. Execute o plano de correção da T-14 como descrito. Não acesse o bucket e não faça commit nem push."

**Data:** 2026-11-19, entre 13h13 e 13h25 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/carga_retroativa.py`, `tests/test_retroactive_load.py`, `requirements-retro.txt` e `docs/evidencias/T-33_carga_retroativa.txt`.
- **Confirmação do plano:** Confirmado
- **Resultado:** testes escritos antes da implementação (erro de importação por módulo inexistente); 7 passed e 132 na suíte; validação do arquivo público de 12/11/2026 contra a captura própria (452 linhas, mesmo tamanho em bytes e conteúdo idêntico, conferido de novo pelo aluno na revisão); ensaio local de 31/10 a 11/11 e 13/11 com 13 dias gravados; nenhuma operação no bucket. Observações da revisão: a tradução do erro 404 e o ramo do caminho interno ausente não têm teste.
- **Mensagens preliminares:** antes do prompt, em 19/11/2026 (13h09 e 13h13, Brasília), o aluno enviou duas perguntas sobre o AGENTS.md para testar se o Copilot lia as regras do projeto; estão em "Respostas do aluno ao Copilot".

Prompt 23 (T-33): carga retroativa dos preços do arquivo diário do TCGCSV

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-33 (specs/tasks.md), implementar a carga retroativa dos preços do TCGplayer a partir do arquivo diário público do TCGCSV para o grupo 23651. Requisitos: RNF-06 e RNF-03. Decisão registrada em docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md.
[R] Pedido
Contexto (fatos): o raw de 31/10 a 13/11/2026 foi perdido na queda do cluster. A PTAX de 30/10 a 13/11 e a captura local do dia 12/11 já foram recarregadas pelo aluno (T-34, parcial). Faltam os preços do TCGplayer dos dias 31/10 a 11/11 e 13/11/2026. O TCGCSV publica um arquivo diário de preços em https://tcgcsv.com/archive/tcgplayer/prices-AAAA-MM-DD.ppmd.7z (7z; segundo o FAQ, a estrutura interna é AAAA-MM-DD/categoria/grupo/prices, e o grupo 23651 está na categoria 3, Pokémon). Decisões do aluno em 2026-11-14 (hipóteses com validação pendente, ADR-009): sem products.json nos dias retroativos; os dias retroativos são declarados no README e no ADR, sem marca dentro do raw; o preço do arquivo público equivale ao que o coletor teria gravado depois das 18h BRT (o horário de geração do arquivo não é informado pela fonte).
1. Antes de implementar, verifique o formato real, somente leitura: baixe o arquivo de 2026-11-12, liste o conteúdo do 7z sem extrair tudo e confirme se existe o caminho 2026-11-12/3/23651/prices. Se o caminho for diferente, pare e pergunte; não adivinhe.
2. Crie em src/ um módulo novo (por exemplo src/carga_retroativa.py) que, para cada dia de um intervalo --de/--ate (formato AAAA-MM-DD), baixa o arquivo do dia, extrai somente o arquivo prices da categoria 3 e do grupo 23651, e grava o conteúdo, byte a byte e sem reserializar, em raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/prices.json. Não grave products.json. Reaproveite as abstrações de gravação, de existência de chave e de validação de resposta de src/collector.py e a validação de prefixo de src/prefixo.py, sem alterar o collector.
3. Regras: antes de baixar, confira se a chave já existe; se existir, registre "ja existia" e não baixe nem sobrescreva (raw é imutável). Toda chave passa por validar_chave. Resposta sem resultados é "ignorado: resposta sem resultados" e não grava nada. Arquivo do dia ausente (404) ou inválido registra o erro daquele dia e continua com os outros. --ate deve ser anterior a hoje, e --de não pode ser posterior a --ate. O destino é parâmetro (--destino local|s3), com padrão local. Nada de preço inventado: dia sem arquivo fica como lacuna.
4. Validação contra a captura própria, somente leitura: compare o arquivo público de 2026-11-12 (grupo 23651) com data_local/raw/tcgplayer/group_id=23651/data=2026-11-12/prices.json. Informe apenas contagens agregadas: número de linhas em cada um, produtos que só existem em um dos lados, quantidade de linhas com marketPrice diferente e a maior diferença. Não imprima preços linha a linha. Registre o resultado na evidência e sinalize qualquer divergência; não altere nada por causa dela, a decisão é minha.
5. Escreva tests/test_retroactive_load.py sem rede e sem bucket (o download fica atrás de uma função que o teste substitui por um arquivo 7z pequeno gerado no próprio teste): o caminho interno do arquivo é AAAA-MM-DD/3/23651/prices; só o grupo 23651 e a categoria 3 são extraídos, e outros grupos e categorias do arquivo são ignorados; o conteúdo é gravado byte a byte em raw/tcgplayer/group_id=23651/data=AAAA-MM-DD/prices.json e products.json não é gravado; chave existente não é sobrescrita e o download nem é chamado; escrita fora do prefixo próprio é recusada; resposta sem resultados não grava; arquivo ausente de um dia não interrompe os outros; intervalo inválido levanta erro; --ate igual ou posterior a hoje é recusado.
[A] Ajustes
Não grave nada no bucket: sem collect, upload, backfill-ptax, rebuild nem gold build, e o único destino permitido nesta tarefa é local (data_local ou diretório temporário de teste). A execução real no bucket é a T-34 e exige minha autorização expressa em outra mensagem. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py, src/fx_asof.py, src/gold.py, src/decomposicao.py, src/selado_vs_cartas.py nem src/comparacao_colecoes.py. Não rode pip install: se precisar de um pacote para ler 7z (por exemplo py7zr), diga o nome e a versão que recomenda e eu instalo; a dependência fica fora do requirements.txt, para não pesar a coleta diária. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Se um teste falhar depois da implementação, ou se acrescentar teste depois, explique na evidência, sem afrouxar a verificação. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RNF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/carga_retroativa.py (novo), tests/test_retroactive_load.py (novo) e docs/evidencias/T-33_carga_retroativa.txt (saída real dos testes e da suíte completa; o resultado do item 1; o resultado da validação do item 4; um ensaio com --destino local para 2026-10-31 a 2026-11-11 e 2026-11-13 mostrando, por dia, gravado, ja existia ou erro; as decisões do aluno registradas como hipótese com validação pendente). Mostre o plano em tópicos e espere minha confirmação antes de editar ou baixar qualquer arquivo. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RNF-06, RNF-03), docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md, specs/tasks.md (T-33 e T-34), src/collector.py, src/prefixo.py e tests/test_collector.py (como padrão de estilo). Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Mensagem preliminar (19/11/2026, 13h09): "Leia AGENTS.md e resuma em cinco linhas o que ele diz sobre bucket, credenciais, commits e como tratar nulos."
2. Mensagem preliminar (19/11/2026, 13h13): "Pelo AGENTS.md: (1) em qual prefixo do bucket você pode gravar; (2) quais comandos exigem autorização expressa do aluno na mesma mensagem; (3) o que você pode fazer com o arquivo .env."
3. Confirmação do plano: "Confirmado"

**Data:** 2026-11-21, término às 21h38 (Brasília); início não anotado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/concentracao_valor.py`, `tests/test_value_concentration.py` e `docs/evidencias/T-15_concentracao_valor.txt`.
- **Confirmação do plano:** Plano aprovado
- **Resultado:** testes escritos antes da implementação (erro de importação por módulo inexistente); quatro expectativas da fixture corrigidas durante a execução (8 cartas, 2 excluídas, total 1980 e última raridade Ultra Rare), todas por erro de expectativa e não de código; 18 passed no arquivo e 150 na suíte; nenhuma operação no bucket. A revisão do aluno encontrou o teste do desempate de acabamento sem como falhar, conferências fracas na fixture principal e uma função não pedida (calcular_concentracao); a correção foi feita no Prompt 25.

Prompt 24 (T-15): concentração de valor por raridade e cartas nos 80%

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-15 (specs/tasks.md), calcular, no último dia, a participação de cada raridade no valor total da coleção e a quantidade de cartas que somam 80% do valor, excluindo Code Card. Requisitos: RF-11 (pergunta 4) e RNF-01; objetivo OBJ-04.
[R] Pedido
Decisões do aluno em 2026-11-21 (hipóteses com validação pendente, ADR pendente): (D1) o valor total é a soma dos preços de um exemplar por carta (somente tipo_produto "carta", sem Code Card e sem selados), e o exemplar é o acabamento de menor preço, na moeda escolhida, no último dia, entre os acabamentos com preço nesse dia (empate: ordem alfabética do acabamento); (D2) carta sem preço no último dia fica fora do total e é contada à parte; não se carrega preço de dia anterior; (D3) a regra dos 80%: cartas em ordem decrescente de valor (empate: product_id crescente) e conta-se o menor número de cartas cuja soma acumulada é maior ou igual a 80% do total, com limite inclusivo e o percentual como parâmetro; (D4) a participação por raridade vem em ordem decrescente de participação (empate: nome da raridade), e carta com raridade nula entra no grupo visível "sem raridade"; (D5) o último dia é a última data presente no fato da coleção, e a função recebe as linhas de uma única coleção.
1. Crie em src/ um módulo novo (por exemplo src/concentracao_valor.py) com uma função que recebe as linhas de fato_preco_diario e dim_produto da gold (src/gold.py), como em src/selado_vs_cartas.py, e devolve: a data de referência (último dia); a moeda; o valor total; a quantidade de cartas no total; a quantidade de cartas excluídas por falta de preço no último dia; a participação por raridade (raridade, valor, participação do total, quantidade de cartas), em ordem decrescente de participação; o limite usado (padrão 0,8) e o número de cartas que o atingem; e a cobertura (primeira data do fato, última data e quantidade de datas distintas), para que período e quantidade de observações fiquem visíveis.
2. Regras: Code Card fica fora pela raridade "Code Card"; selados e qualquer tipo_produto diferente de "carta" ficam fora. A moeda é parâmetro: "brl" (padrão, usa market_price_brl) ou "usd" (usa market_price). Preço nulo na moeda escolhida não vale como preço (nulo não é zero). Não há filtro de preço mínimo em dólar nesta pergunta. O percentual é parâmetro entre 0 (exclusivo) e 1 (inclusivo), e fora disso levante ValueError. Levante ValueError também quando: as linhas misturarem mais de um group_id; houver linha duplicada para (produto, acabamento, data); o último dia não tiver nenhuma carta elegível com preço; ou o valor total for zero. A comparação com o limite não pode errar por arredondamento de ponto flutuante: use Decimal ou uma tolerância documentada.
3. Se a especificação não definir algum caso, pergunte; não escolha.
4. Escreva tests/test_collection_comparison.py... NÃO: escreva tests/test_value_concentration.py com dados fixos, sem rede e sem bucket: Code Card e selado ficam fora; o último dia é a data máxima do fato, mesmo que alguma carta só tenha preço em dias anteriores; o exemplar é o acabamento de menor preço no último dia, com desempate alfabético; carta sem preço no último dia sai do total e é contada em quantidade de excluídas; as participações somam 1 e vêm em ordem decrescente, com desempate pelo nome da raridade; carta com raridade nula aparece como "sem raridade"; o número de cartas dos 80% confere com uma conta feita à mão, inclusive o caso de fronteira em que a soma acumulada é exatamente 80% (limite inclusivo) e o desempate por product_id; moeda "usd" e "brl" dão valores diferentes quando o câmbio muda; limite fora de (0, 1] levanta ValueError; mais de um group_id, linha duplicada, nenhuma carta elegível e valor total zero levantam ValueError; o resultado não depende da ordem das linhas de entrada.
[A] Ajustes
Não use rede nem bucket: sem collect, upload, backfill-ptax, rebuild nem gold build. Não leia nem imprima .env. Sem segredos em evidências. Não altere src/collector.py, src/silver.py, src/fx_asof.py, src/gold.py, src/decomposicao.py, src/selado_vs_cartas.py, src/comparacao_colecoes.py nem src/carga_retroativa.py; se achar que precisa, pergunte. Escreva e execute os testes novos antes de implementar, mostrando a falha. Grave as saídas com redirecionamento (comando 2>&1 | tee -a arquivo), sem retranscrever. Se um teste falhar depois da implementação, ou se acrescentar teste depois, explique na evidência, sem afrouxar a verificação. Não faça git commit nem git push: proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], com código e testes juntos e a evidência em outro commit.
[T] Tipo de saída
Arquivos: src/concentracao_valor.py (novo), tests/test_value_concentration.py (novo) e docs/evidencias/T-15_concentracao_valor.txt (saída real dos testes e da suíte completa; um exemplo numérico com dados fixos, chamando a função diretamente e gravando a saída com tee, sem reformatar; as cinco decisões do aluno registradas como hipótese com validação pendente). Mostre o plano em tópicos e espere minha confirmação antes de editar. Não declare sucesso sem mostrar a saída.
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RF-11, RNF-01), docs/01_objetivos_negocio.md (OBJ-04), specs/tasks.md (T-15), specs/plan.md, src/gold.py, src/selado_vs_cartas.py e src/comparacao_colecoes.py (como padrão de estilo). Ao terminar, liste perguntas abertas e pare.

**Data:** 2026-11-21, término às 22h08 (Brasília); início não anotado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/concentracao_valor.py`, `tests/test_value_concentration.py` e `docs/evidencias/T-15_concentracao_valor.txt`.
- **Confirmação do plano:** Confirmado. A confirmação foi enviada antes de o plano ser revisado; a instrução de só acrescentar na evidência, dada depois na revisão, não chegou ao agente.
- **Resultado:** o teste do desempate de acabamento foi escrito antes da correção e falhou com KeyError: 'acabamentos_escolhidos' (1 failed, 1 passed nos 2 testes selecionados); depois da correção, 18 passed no arquivo e 150 na suíte; calcular_concentracao foi removida; as conferências exatas da fixture principal já passavam antes, porque o cálculo estava correto. O agente substituiu o bloco do exemplo antigo da evidência por uma frase de remissão; o texto original não é recuperável, e isso está declarado na nota e na correção da nota no próprio arquivo de evidência.

Prompt 25 (T-15): correção do desempate de acabamento e dos testes da concentração de valor

[C] Personagem
Você é o engenheiro que corrige a T-15 (specs/tasks.md) após revisão. Requisitos: RF-11 (pergunta 4) e RNF-01; objetivo OBJ-04.
[R] Pedido
Corrija src/concentracao_valor.py e tests/test_value_concentration.py:
1. O resultado passa a incluir "acabamentos_escolhidos": um mapa product_id para o acabamento do exemplar escolhido de cada carta que entrou no valor total.
2. Testes novos ou ajustados, escritos e executados antes da correção, mostrando a falha: (a) o desempate de acabamento por ordem alfabética é verificado pelo acabamento escolhido em acabamentos_escolhidos (dois acabamentos com o mesmo preço, esperado o primeiro em ordem alfabética); (b) no teste da fixture principal, confira as participações exatas por raridade e a ordem completa (Rare 1840, sem raridade 80, Ultra Rare 60, sobre o total 1980).
3. Remova a função calcular_concentracao, que repete a principal e não foi pedida (ou, se achar que precisa dela, explique antes de manter).
4. Na evidência, acrescente uma seção "Correção após revisão" com a saída real da falha antes da correção e dos testes depois, sem apagar nada do que já está no arquivo (use tee -a). Substitua o exemplo numérico por uma chamada direta da função que inclua acabamentos_escolhidos, gravada com tee. Registre também uma nota: o desempate de product_id entre cartas de valor igual não altera a quantidade de cartas dos 80%.
[A] Ajustes
Não use rede nem bucket. Não altere nenhum outro módulo. Sem commit nem push. Nenhum teste existente é afrouxado; explique na evidência qualquer teste alterado. Mostre o plano e espere minha confirmação antes de editar.
[E] Extras
Pare ao terminar e liste perguntas abertas.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado"

**Data:** 2026-11-22, entre 04h24 e 04h34 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `docs/evidencias/T-34_recarga_retroativa.txt` (pelo agente). Gravações no bucket, só no prefixo `group_id=23651`: preços do TCGplayer de 15 dias (31/10 a 11/11, 13/11, 17/11 e 20/11) e a marca de PTAX "sem boletim no dia" de 20/11. O aluno acrescentou o bloco 5 da evidência (check final com código de saída) e o item da carga retroativa no `AGENTS.md`, antes do prompt.
- **Confirmação do plano:** a confirmação com autorização expressa, em quatro comandos nomeados, está em "Respostas do aluno ao Copilot", abaixo.
- **Resultado:** o plano mostrou check com código 0, listagem somente leitura, carga `--de 2026-10-31 --ate 2026-11-21 --destino s3`, backfill de PTAX de 18/11 a 21/11 e as lacunas de CDI; depois da confirmação, a listagem anterior mostrou preços existentes em 12/11, 14/11 a 16/11, 18/11, 19/11 e 21/11; a carga gravou 15 dias e 7 já existiam, sem ERRO nem 404; o backfill de PTAX gravou 20/11 (sem boletim no dia) e os outros 3 dias já existiam; a listagem posterior mostra preços em todos os dias de 31/10 a 21/11 e `products.json` ausente nos 15 dias retroativos, como decidido no ADR-009; o check final saiu com código 0. O agente descreveu a lacuna de CDI como 30/10 a 11/11; a verificação do aluno no cdi.json de 12/11 mostrou janela de 03/11 a 11/11, o que reduz a lacuna efetiva a 30/10 (hipótese, confirmação na silver pendente). A equivalência entre arquivo público e captura própria continua validada só para 12/11 (hipótese, validação pendente nos demais dias).

Prompt 26 (T-34): retomada da recarga retroativa no bucket, plano

[C] Personagem
Você é o engenheiro que retoma a T-34 (specs/tasks.md): recarga retroativa real no bucket após a volta do RustFS. Requisitos: RNF-06, RNF-03 e RNF-01. Decisão: docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md.
[R] Pedido
Contexto (fatos): o RustFS da turma voltou e o professor confirmou; a coleta diária já voltou a funcionar no GitHub. Ficaram lacunas de preços do TCGplayer em 31/10 a 11/11, 13/11, 17/11 e provavelmente 20/11 e 21/11. A PTAX de 30/10 a 17/11 já foi carregada e a captura de 12/11 foi enviada. O arquivo público do TCGCSV de 12/11 foi idêntico à captura própria (hipótese para os demais dias, validação pendente).
Mostre um plano em tópicos, sem executar nada além de python -m src.collector check, com:
1. O resultado de python -m src.collector check (com o código de saída). Se não for 0, pare.
2. A listagem somente leitura do prefixo group_id=23651, por data e por fonte (tcgplayer products.json e prices.json, bcb_ptax cotacao.json, bcb_cdi cdi.json), de 2026-10-30 até 2026-11-21, usando as abstrações de armazenamento do src/collector.py, sem imprimir credenciais. Diga o comando exato que pretende rodar.
3. Quais datas de preços faltam, e o comando exato de python -m src.carga_retroativa --de ... --ate ... --destino s3 que você rodaria (--ate deve ser 2026-11-21 ou anterior; dias com preço já existente são ignorados pelo próprio comando).
4. Quais datas de PTAX faltam depois de 17/11 e, se houver, o comando exato de python -m src.collector backfill-ptax que você rodaria (dia sem boletim é declarado, não inventado).
5. Quais datas de CDI faltam. Não há comando de recarga de CDI; apenas informe as lacunas.
6. Como a evidência será gravada (acrescentar em docs/evidencias/T-34_recarga_retroativa.txt com tee -a, sem apagar o que existe e sem segredos).
[A] Ajustes
Esta mensagem não autoriza nenhuma gravação no bucket: a autorização expressa virá na minha mensagem de confirmação, com os comandos exatos. Não leia nem imprima .env. Não apague nem sobrescreva objeto do bucket. Nunca desative a validação de certificado TLS. Não escreva fora do prefixo group_id=23651. Não altere nenhum arquivo em src/. Sem git commit nem git push. Pare e me avise se qualquer comando falhar. Não declare sucesso sem mostrar a saída.
[T] Tipo de saída
Plano em tópicos; ao executar, apenas o arquivo docs/evidencias/T-34_recarga_retroativa.txt (acrescentado).
[E] Extras
Leia antes: AGENTS.md, specs/spec.md (RNF-06), docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md e o final de docs/evidencias/T-34_recarga_retroativa.txt. Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano:
"Confirmado, com autorização expressa para gravar no bucket, apenas no prefixo group_id=23651, estes comandos e nenhum outro, nesta ordem:
1. A listagem somente leitura do item 2, antes de gravar.
2. python -m src.carga_retroativa --de 2026-10-31 --ate 2026-11-21 --destino s3
3. python -m src.collector backfill-ptax --de 2026-11-18 --ate 2026-11-21. Antes de rodar, diga pela leitura do código, sem abrir o .env, para onde o backfill grava; se não for o bucket, pare e pergunte.
4. A mesma listagem de novo, depois da gravação, e python -m src.collector check.
Se a carga de preços terminar com ERRO apenas por arquivo ausente (404), siga para o passo 3 e relate; qualquer outro erro, inclusive TLS, pare e mostre a saída. Grave cada saída em docs/evidencias/T-34_recarga_retroativa.txt com tee -a, com um cabeçalho de data e hora, sem apagar nada. Leia a constante CDI_JANELA_DIAS no src/collector.py e diga, sem alterar nada, se a janela do CDI de 14/11 cobre as datas de 30/10 a 11/11. Não use --forcar, não rode collect nem upload, não apague nem sobrescreva objeto, não tente recarregar CDI. Não faça git commit nem git push. Ao terminar, liste os dias gravados, os que já existiam e as lacunas restantes por fonte, e pare."

**Data:** 2026-11-22, entre 04h44 e 04h52 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/retorno_risco.py`, `tests/test_return_risk_metrics.py` e `docs/evidencias/T-16_retorno_risco.txt`.
- **Confirmação do plano:** o Copilot perguntou como tratar Code Card na pergunta 5; o aluno respondeu com a hipótese D7 e depois confirmou o plano com ajustes (ambas as respostas estão em "Respostas do aluno ao Copilot").
- **Resultado:** testes escritos antes da implementação (erro de importação por módulo inexistente, 0 itens coletados); na primeira execução depois da implementação 1 dos 19 testes falhou (o teste do desvio constante usava 10→12→12, cujos retornos são 0,20 e 0,00; fixture corrigida para 10→12→14,4); 19 passed e 169 na suíte; nenhuma operação no bucket. Hipóteses D1 a D7 registradas na evidência (hipótese, validação pendente). A revisão do aluno encontrou: teste do mínimo de observações que passava com ou sem a regra, code_card testado só como True, precedência dos motivos sem teste, chave com acento e parâmetro preco_minimo sem moeda, linha D3 truncada na evidência e ausência da chamada direta da função nos exemplos manuais; correção no Prompt 28.

Prompt 27 (T-16): retorno no período e desvio-padrão dos retornos diários

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-16 (specs/tasks.md), calcular o retorno no período e o desvio-padrão dos retornos diários das cartas com preço acima de US$ 5. Requisitos: RF-11 (pergunta 5) e RNF-01; objetivo OBJ-05.
[R] Pedido
Contexto: a pergunta 5 do RF-11 pede retorno no período contra desvio-padrão dos retornos diários para cartas acima de US$ 5, com período, cobertura e quantidade de observações visíveis. O OBJ-05 pede filtro de preço mínimo em dólar. As regras abaixo não estão definidas na spec e são decisões do aluno, hipóteses com validação pendente e ADR pendente:
D1: a série é por (product_id, acabamento); só entram cartas, sem selados.
D2: elegível é a série com preço em dólar estritamente maior que o preço mínimo (padrão 5) no primeiro dia do período; série sem preço no primeiro ou no último dia fica fora e é contada.
D3: período é da primeira à última data presente no fato; retorno no período é preço do último dia dividido pelo preço do primeiro dia, menos 1, na moeda escolhida.
D4: retorno diário só entre duas datas consecutivas presentes no fato com preço não nulo nos dois lados; par com preço nulo não gera retorno e nada é preenchido; a quantidade de retornos de cada série é informada.
D5: desvio-padrão amostral (n-1) dos retornos diários; com menos retornos que o mínimo de observações (padrão 2) o desvio é nulo, nunca zero.
D6: moeda "brl" ou "usd" por parâmetro; o filtro de elegibilidade é sempre em dólar.
Tratamento do Code Card: o AGENTS.md só o exclui das perguntas 1, 3 e 4. Leia a RF-12; se ela não definir o tratamento na pergunta 5, não decida, pergunte.
1. Leia antes, sem alterar: AGENTS.md, specs/spec.md (RF-11, RF-12), docs/01_objetivos_negocio.md (OBJ-05), specs/tasks.md (T-16), src/concentracao_valor.py (padrão de entrada, validações e estilo), src/gold.py, src/fx_asof.py e tests/test_value_concentration.py.
2. Crie src/retorno_risco.py com uma função pura que receba as linhas do fato de preço diário e da dimensão de produto, no mesmo formato usado em src/concentracao_valor.py, e devolva: data_inicial, data_final, moeda, preço mínimo usado, quantidade de séries elegíveis e excluídas (com o motivo), e, por série, product_id, acabamento, raridade, preço inicial e final, retorno no período, desvio-padrão dos retornos diários e quantidade de retornos; mais a cobertura (primeira data, última data, quantidade de datas). Ordem determinística por product_id e acabamento. Não calcule razão retorno/desvio nem crie função ou apelido que eu não pedi. ValueError para moeda inválida, grupo misto, linha duplicada (product_id, acabamento, data), ausência de datas, nenhuma série elegível.
3. Escreva tests/test_return_risk_metrics.py antes do código e mostre a falha. Cada regra precisa de um teste que falharia se a regra fosse removida: fronteira exata de US$ 5 (preço igual a 5 fica fora); série sem preço no primeiro ou no último dia excluída e contada; preço nulo no meio gera menos retornos e não vira zero; menos retornos que o mínimo dá desvio nulo; série de retorno constante dá desvio zero legítimo; BRL e USD diferentes quando o câmbio muda; selado fora; cobertura e contagens corretas; resultado independente da ordem das linhas; valores esperados conferíveis à mão, com a conta na evidência.
[A] Ajustes
Sem rede e sem bucket. Não altere nenhum módulo existente nem teste existente. Não rode pip install. Sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Se um teste falhar depois da implementação, explique na evidência sem afrouxá-lo. Grave as saídas com 2>&1 | tee -a, sem retranscrever. Não declare sucesso sem mostrar a saída. Mostre o plano em tópicos e espere minha confirmação antes de editar qualquer arquivo.
[T] Tipo de saída
Arquivos: src/retorno_risco.py (novo), tests/test_return_risk_metrics.py (novo) e docs/evidencias/T-16_retorno_risco.txt (falha antes, testes depois, suíte completa, exemplo numérico com a conta à mão, e D1 a D6 registradas como hipótese com validação pendente).
[E] Extras
Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Pergunta do Copilot sobre o tratamento de Code Card na pergunta 5 (opções: incluir se passar no filtro; excluir; usar como elegível por enquanto e decidir em ADR). Resposta (campo "Other"): "Usar Code Card como elegível por enquanto, como hipótese D7 com validação pendente e ADR pendente. Inclua em cada série do resultado o campo que identifica Code Card, para o dashboard poder filtrar depois, e um teste que mostre a Code Card incluída quando passa o filtro de preço e que seja fácil de inverter se o ADR decidir excluir. Registre D7 na evidência."
2. Confirmação do plano: "Confirmado, com estes ajustes e respostas:
1. D7 como hipótese temporária: Code Card incluída na pergunta 5. O campo code_card (booleano) está aprovado. Use o mesmo critério de identificação de Code Card que src/concentracao_valor.py já usa, copiando a regra, sem alterar aquele módulo.
2. O resultado deve trazer o preço mínimo usado e a contagem de séries excluídas por motivo, cada série em um único motivo, nesta ordem de precedência: sem preço no primeiro dia; sem preço no último dia; preço inicial não maior que o mínimo. Um teste para cada motivo.
3. Além da ordenação da saída por product_id e acabamento, escreva um teste de que o resultado não depende da ordem das linhas de entrada.
4. Cada teste de regra deve falhar se a regra for removida. Inclua na evidência três exemplos manuais com a conta à mão: 10→12→12; 10→12→9 (retornos 0,2 e -0,25); e uma série com preço nulo no meio.
5. Rode a suíte completa de projeto_final e mostre a contagem total.
Não altere nenhum módulo ou teste existente, não use rede nem bucket, não instale pacotes, sem commit nem push. Ao terminar, liste perguntas abertas e pare."

**Data:** 2026-11-22, entre 04h53 e 04h56 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/retorno_risco.py`, `tests/test_return_risk_metrics.py` e `docs/evidencias/T-16_retorno_risco.txt`.
- **Confirmação do plano:** o aluno confirmou o plano com acréscimos (texto em "Respostas do aluno ao Copilot").
- **Resultado:** 8 falhas e 16 passes antes da correção (chave e parâmetro ainda não renomeados e um teste de preço zero); o número de testes passou de 19 para 24; 24 passed e 174 na suíte; evidência acrescentada com a chamada real dos três exemplos manuais, a correção da linha D3 e a observação de que produto ausente da dimensão é ignorado sem contagem. Na revisão, o aluno encontrou que o agente alterou o código para pular também preço atual zero (condição não pedida) e atribuiu isso, na evidência, a fixtures inválidas; correção no Prompt 29.

Prompt 28 (T-16): correção do mínimo de observações, da precedência dos motivos e dos nomes

[C] Personagem
Você é o engenheiro que corrige a T-16 (specs/tasks.md) após revisão. Requisitos: RF-11 (pergunta 5) e RNF-01; objetivo OBJ-05.
[R] Pedido
Corrija src/retorno_risco.py e tests/test_return_risk_metrics.py:
1. Renomeie a chave do resultado "quantidade_series_elegíveis" para "quantidade_series_elegiveis" (sem acento) e o parâmetro "preco_minimo" para "preco_minimo_usd". Ajuste os testes primeiro e mostre a falha.
2. Testes novos, escritos e executados antes da correção, mostrando a falha quando houver (se algum já passar hoje porque o código estava certo, diga isso na evidência): (a) mínimo de observações: série com 2 retornos tem desvio com minimo_observacoes=2 e desvio nulo com minimo_observacoes=3; (b) code_card: carta de raridade comum tem code_card False e a Code Card tem True na mesma chamada; (c) precedência dos motivos: série com preço inicial menor que o mínimo e sem preço no último dia conta só em sem_preco_no_ultimo_dia; série sem preço no primeiro e no último dia conta só em sem_preco_no_primeiro_dia; a soma das contagens por motivo é igual a quantidade_series_excluidas; (d) série sem linha alguma no primeiro dia (não apenas preço nulo) é excluída como sem_preco_no_primeiro_dia; (e) preço anterior igual a zero não gera retorno e não divide por zero.
3. Confirme, mostrando a linha de src/concentracao_valor.py, que o critério usado para code_card é o mesmo que aquele módulo usa para identificar Code Card. Se for diferente, pare e pergunte.
4. Na evidência docs/evidencias/T-16_retorno_risco.txt, SOMENTE ACRESCENTE com tee -a, sem editar, substituir nem apagar nada do que já está no arquivo: uma seção "Correção após revisão" com a falha antes, os testes depois e a suíte completa; uma chamada direta de calcular_retorno_risco com a saída real para os três exemplos manuais (10→12→12; 10→12→9; 10→nulo→12), gravada com tee; uma nota corrigindo a linha D3 ("retorno no período = último preço dividido pelo primeiro preço, menos 1"); e uma observação: produto ausente da dimensão é ignorado sem contagem, comportamento atual, sem alteração.
[A] Ajustes
Não use rede nem bucket. Não altere nenhum outro módulo nem teste existente. Sem git commit nem git push. Nenhum teste existente é afrouxado; explique na evidência qualquer teste alterado. Mostre o plano e espere minha confirmação antes de editar.
[E] Extras
Pare ao terminar e liste perguntas abertas.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes acréscimos: na evidência, diga quais testes existentes foram alterados e confirme que nenhum foi afrouxado, e diga quais dos testes novos já passavam antes da correção por o código estar certo. Na evidência, só acrescente com tee -a, sem editar, substituir nem apagar texto existente (incluindo a linha D3 truncada, que continua no arquivo, e a nota nova a corrige). O teste de code_card deve conferir False e True na mesma chamada, e o de precedência deve conferir que a soma das contagens por motivo é igual a quantidade_series_excluidas. Sem rede, sem bucket, sem commit nem push. Ao terminar, pare e liste perguntas abertas."

**Data:** 2026-11-22, entre 04h57 e 05h01 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/retorno_risco.py`, `tests/test_return_risk_metrics.py` e `docs/evidencias/T-16_retorno_risco.txt`.
- **Confirmação do plano:** o aluno confirmou o plano com um acréscimo (texto em "Respostas do aluno ao Copilot"). O texto enviado tem um trecho truncado de autoria do revisor ("6/7... ou seja 7/6-1"), registrado como foi enviado.
- **Resultado:** falha antes da correção (assert 0 == 1 no teste do preço que cai a zero); depois da correção, 24 passed e 174 na suíte; a condição "or atual_decimal == 0" foi removida; o caso 6→7→0 (2 retornos, desvio 0,8250, retorno no período -1,0) foi incluído no mesmo teste; a evidência foi acrescentada com a nota que corrige a atribuição anterior e a D8 (preço zero tratado como valor, hipótese com validação pendente, ADR pendente). Observação: produto ausente da dimensão continua ignorado sem contagem.

Prompt 29 (T-16): correção do tratamento de preço zero

[C] Personagem
Você é o engenheiro que corrige a T-16 (specs/tasks.md) pela segunda vez após revisão. Requisitos: RF-11 (pergunta 5) e RNF-01; objetivo OBJ-05.
[R] Pedido
Na correção anterior, src/retorno_risco.py passou a pular também o par cujo preço atual é zero (condição "or atual_decimal == 0"), mudança de comportamento não pedida, que deixou o retorno diário e o retorno no período com tratamentos diferentes de preço zero. O prompt pedia apenas que preço anterior igual a zero não gerasse retorno nem divisão por zero.
1. Escreva primeiro o teste corrigido e mostre a falha: para a série 6→0→7, o par 6→0 gera um retorno de -1,0 e o par 0→7 é pulado, logo quantidade_retornos == 1, desvio nulo (1 retorno é menos que o mínimo de 2) e retorno no período igual a 7/6 menos 1. Acrescente um segundo caso com preço final zero, em que o retorno no período é -1,0 e o par que chega a zero gera retorno -1,0.
2. Em src/retorno_risco.py, remova a condição "or atual_decimal == 0" e mantenha só a proteção de preço anterior igual a zero. Nenhuma outra mudança.
3. Na evidência docs/evidencias/T-16_retorno_risco.txt, SOMENTE ACRESCENTE com tee -a, sem editar, substituir nem apagar nada: uma seção "Correção 2 após revisão" com a falha antes, os testes depois, a suíte completa; uma nota dizendo que a versão anterior tratava também preço atual zero como ausente, que isso não foi pedido nem declarado na evidência anterior, e que a nota anterior atribuía o ajuste a "fixtures inválidas" quando houve mudança de código; e o registro de D8: preço zero é tratado como valor (retorno de -100% quando o preço cai a zero), só se evita a divisão por zero, hipótese com validação pendente, ADR pendente.
[A] Ajustes
Não use rede nem bucket. Não altere nenhum outro módulo nem teste. Sem git commit nem git push. Nenhum teste é afrouxado. Mostre o plano e espere minha confirmação antes de editar.
[E] Extras
Pare ao terminar e liste perguntas abertas.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com um acréscimo: no caso 6→7→0, exija também quantidade_retornos == 2 (retornos 6/7... ou seja 7/6-1 e 0/7-1 = -1,0) além do retorno diário -1,0 no par final e do retorno no período -1,0, mostrando a conta na evidência. Na evidência, só acrescente com tee -a, sem editar, substituir nem apagar texto existente. Sem rede, sem bucket, sem commit nem push. Ao terminar, pare e liste perguntas abertas."

**Data:** 2026-11-22, entre 20h56 e 20h59 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** nenhum (prompt somente de plano).
- **Confirmação do plano:** não houve; o prompt pedia só plano, e o aluno seguiu com o Prompt 31.
- **Resultado:** o plano, por leitura do código, mostrou que o rebuild aceita --fonte local|s3 e --destino local|s3, que a silver processa os dias em ordem sem olhar à frente e que preço sem produto conhecido vai para a quarentena; previsão: 31/10 a 11/11 com 0 linhas válidas; opções A a D apresentadas sem escolha. O aluno decidiu pelo cadastro retroativo (ADR-010).

Prompt 30 (T-35): plano do ensaio da silver com os dias retroativos

[C] Personagem
Você é o engenheiro que prepara o ensaio da silver com os dias retroativos, para fechar a T-34 e preparar a T-17 (specs/tasks.md). Requisitos: RNF-06, RNF-01 e RNF-03. Decisão: docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md.
[R] Pedido
Contexto: 15 dias (31/10 a 11/11, 13/11, 17/11 e 20/11/2026) foram carregados no bucket só com prices.json, sem products.json, por decisão do aluno no ADR-009. A T-17 precisa de nome, tipo (carta ou selado) e raridade no primeiro dia da janela (31/10).
Mostre um plano em tópicos, sem executar nada além de ler código e testes:
1. Leia, sem alterar, src/silver.py, tests/test_silver.py, tests/test_silver_prefix.py, o contrato comum da silver na spec e o final de docs/evidencias/T-34_recarga_retroativa.txt. Responda: (a) quais são os comandos e opções do rebuild (fonte e destino) e se existe como ler o bucket e gravar só em diretório local; (b) o que a silver faz com uma data que tem prices.json e não tem products.json (erro, quarentena, colunas nulas ou outra coisa); (c) de onde vêm nome, tipo_produto e raridade.
2. Proponha o comando exato do ensaio que reconstrói a silver a partir do bucket com destino local, sem gravar nada no bucket, e diga o que será conferido por data: quantidade de linhas, quantas com nome, tipo_produto ou raridade nulos, quarentena e as contagens do log, com atenção especial a 31/10.
3. Se o ensaio puder deixar o primeiro dia sem nome, tipo ou raridade, descreva as opções para preenchê-los a partir do cadastro mais antigo disponível (12/11), com riscos para o contrato comum e para o RNF-01. Não implemente nem escolha: a decisão é do aluno e vai em ADR.
[A] Ajustes
Esta mensagem não autoriza leitura nem gravação no bucket; a autorização expressa, se houver, virá na minha confirmação, com o comando exato. Não leia nem imprima .env. Não altere nenhum arquivo. Sem git commit nem git push. Não declare nada sem mostrar o trecho de código que o sustenta.
[T] Tipo de saída
Plano e respostas em tópicos, citando arquivo e função.
[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

**Data:** 2026-11-22, entre 21h03 e 21h10 (Brasília).
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/silver.py`, `tests/test_silver_retro_catalog.py` e `docs/evidencias/T-35_cadastro_retroativo.txt`. Leitura do bucket (duas execuções de `rebuild --fonte s3 --destino local`, sem gravação no bucket). O agente apagou `data_local/silver/` e `data_local/quarentena/` (derivados) entre as duas execuções, sem estar na autorização; `data_local/raw` não foi tocado.
- **Confirmação do plano:** o aluno confirmou o plano com autorização expressa de leitura do bucket (texto em "Respostas do aluno ao Copilot").
- **Resultado:** estado antes (código anterior): preco_diario lidos=9955, validos=4521, quarentena=5434, com 31/10 a 11/11 em quarentena; teste novo falhou antes (4 failed, 3 passed) e passou depois (7 passed); 46 testes na silver e 181 na suíte; estado depois: validos=9955, quarentena=0, 5434 linhas com cadastro_retroativo verdadeiro; nulos de raridade mantidos como nulo. A revisão do aluno apontou que a evidência não tinha anotações em texto nem a hipótese do ADR-010 e que a limpeza local não estava autorizada; nota acrescentada na evidência. Duas regras sem teste (primeiro catálogo válido e catálogo fixo) levaram ao Prompt 32.

Prompt 31 (T-35): cadastro retroativo na silver

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-35 (specs/tasks.md), fazer a silver associar nome, tipo e raridade nos dias anteriores ao primeiro products.json disponível. Requisitos: RNF-06 e RNF-01. Decisão: docs/adr/ADR-010-cadastro-retroativo-na-silver.md (hipótese, validação pendente). Código existente: src/silver.py (ADR-001), mudança pequena.
[R] Pedido
Contexto: os preços de 31/10 a 11/11/2026 estão no bucket sem products.json e, pela sua análise de src/silver.py, vão todos para a quarentena porque o cadastro é montado dia a dia sem olhar à frente. Decisão do aluno (ADR-010): para datas anteriores ao primeiro products.json disponível (hoje 12/11), a silver usa o cadastro mais antigo disponível apenas para associar nome, tipo e raridade ao product_id; nenhum preço ou câmbio é criado; as linhas associadas assim levam a coluna extra booleana cadastro_retroativo verdadeira e as demais falsa; o log informa a contagem; preço com product_id fora desse cadastro continua em quarentena com o motivo atual; o raw não é alterado.
1. Leia antes, sem alterar: AGENTS.md, docs/adr/ADR-010-cadastro-retroativo-na-silver.md, docs/adr/ADR-009-perda-do-cluster-e-carga-retroativa.md, specs/tasks.md (T-35), a regra de nulo e o contrato da silver em specs/spec.md, src/silver.py inteiro, tests/test_silver.py e tests/test_silver_prefix.py.
2. Escreva primeiro tests/test_silver_retro_catalog.py, sem rede e sem bucket, e mostre a falha. Cada regra precisa de um teste que falharia se ela fosse removida: (a) datas anteriores ao primeiro products.json usam o cadastro mais antigo, com linhas válidas e cadastro_retroativo verdadeiro; (b) o dia do primeiro products.json e os seguintes têm cadastro_retroativo falso; (c) product_id ausente do cadastro mais antigo vai para a quarentena com o mesmo motivo de hoje; (d) nenhum preço é criado ou alterado: valores idênticos aos do raw e linhas lidas iguais a válidas mais quarentena; (e) dia sem products.json depois de um dia com produtos continua como hoje; (f) reconstruir duas vezes dá o mesmo resultado; (g) sem nenhum products.json em nenhum dia, tudo continua em quarentena como hoje; (h) a coluna extra não quebra o contrato comum: nomes e tipos exatos das colunas do contrato preservados.
3. Faça a menor mudança possível em src/silver.py para isso, sem refatorar nada além do necessário, e documente na docstring que o cadastro mais antigo é a única informação lida de dias posteriores. Não altere src/collector.py, src/gold.py, src/fx_asof.py nem os demais módulos. Se o gold ou algum teste existente depender do esquema da silver e quebrar, pare e me avise, sem alterar.
4. Plano do ensaio com o bucket: proponha o comando exato python -m src.silver rebuild --fonte s3 --destino local (leitura do bucket, gravação só em diretório local) e a conferência por data de 31/10 a 21/11: linhas válidas, linhas em quarentena, linhas com cadastro_retroativo verdadeiro e nulos em nome, tipo e raridade, sem apresentar nulo como zero. Diga onde o resultado local será gravado e que esse diretório não será commitado.
[A] Ajustes
Esta mensagem não autoriza leitura nem gravação no bucket; a autorização expressa do ensaio virá na minha confirmação, com o comando exato. Nunca grave no bucket nesta tarefa. Não leia nem imprima .env. Sem rede além do bucket autorizado depois. Não rode pip install. Não altere testes existentes; se algum precisar mudar, explique e pergunte. Sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RNF-yy], código e testes em um commit e a evidência em outro. Grave as saídas com 2>&1 | tee -a, sem retranscrever, em um arquivo novo, e não sobrescreva nenhuma evidência existente. Não declare sucesso sem mostrar a saída. Mostre o plano em tópicos e espere minha confirmação antes de editar qualquer arquivo.
[T] Tipo de saída
Arquivos: src/silver.py (alterado), tests/test_silver_retro_catalog.py (novo) e docs/evidencias/T-35_cadastro_retroativo.txt (novo: falha antes, testes depois, suítes da silver e completa, e o resultado do ensaio por data). Registre a hipótese do ADR-010 como hipótese, validação pendente.
[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com autorização expressa para ler o bucket, apenas no prefixo group_id=23651, e gravar apenas em data_local/, o comando python -m src.silver rebuild --fonte s3 --destino local, duas vezes: (1) antes de editar qualquer arquivo, com o código atual, registrando na evidência, por data de 31/10 a 21/11, as linhas válidas, as em quarentena e os nulos, como estado "antes"; (2) depois da implementação e dos testes verdes, com a mesma conferência, como estado "depois". Grave a conferência do "antes" na evidência antes da segunda execução, porque a segunda sobrescreve a silver local. Antes da primeira execução, confirme pelo código que o rebuild local não escreve em data_local/raw e que não chama S3Lake.put. Respostas às suas perguntas: (a) o catálogo mais antigo é o primeiro dia em que exista pelo menos um produto válido; (b) o catálogo retroativo fica fixo nesse dia e não é atualizado por dias posteriores; produto que aparece só depois fica em quarentena nas datas anteriores. Não grave nada no bucket, não use rede além da leitura do bucket, não leia nem imprima .env, sem commit nem push. Se qualquer comando falhar, inclusive TLS, pare e mostre a saída. Ao terminar, pare e liste perguntas abertas."

**Data:** 2026-11-22, entre 21h20 e 21h31 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `tests/test_silver_retro_catalog.py` e `docs/evidencias/T-35_cadastro_retroativo.txt`.
- **Confirmação do plano:** o aluno confirmou o plano com acréscimos (texto em "Respostas do aluno ao Copilot").
- **Resultado:** dois testes novos (primeiro catálogo válido e catálogo fixo com produto só no catálogo posterior) e a checagem do tipo booleano da coluna no esquema do Parquet; todos já passavam porque o código estava certo (9 passed no arquivo e 183 na suíte); a evidência foi acrescentada com a explicação de que alteração do código faria cada teste novo falhar; src/silver.py não foi alterado nesta correção.

Prompt 32 (T-35): testes do primeiro catálogo válido e do catálogo fixo

[C] Personagem
Você é o engenheiro que corrige a T-35 (specs/tasks.md) após revisão. Requisitos: RNF-06 e RNF-01; decisão: docs/adr/ADR-010-cadastro-retroativo-na-silver.md.
[R] Pedido
O código de src/silver.py está aprovado. Faltam testes para duas regras decididas pelo aluno. Acrescente a tests/test_silver_retro_catalog.py, sem alterar nenhum teste existente nem src/:
1. Primeiro catálogo válido: um dia anterior ao primeiro catálogo válido tem products.json inválido ou sem produtos válidos; o primeiro dia com produto válido vem depois. Esperado: os preços do dia com catálogo inválido e dos dias anteriores são válidos com cadastro_retroativo verdadeiro, e o dia do primeiro catálogo válido tem a marca falsa.
2. Catálogo fixo: um product_id que só existe no products.json de um dia posterior ao primeiro catálogo (não existe no primeiro) tem seus preços das datas anteriores ao primeiro catálogo em quarentena com o motivo "product_id sem produto correspondente", e seus preços do dia posterior válidos com a marca falsa; um produto que existe no primeiro catálogo continua válido nas datas anteriores.
3. No teste do contrato, confira também que a coluna cadastro_retroativo tem tipo booleano no esquema do Parquet.
Escreva e execute antes de qualquer outra coisa. Se algum já passar porque o código está certo, diga na evidência, e explique, para cada teste novo, que alteração do código o faria falhar.
[A] Ajustes
Não use rede nem bucket. Não altere src/ nem nenhum teste existente. Sem git commit nem git push. Na evidência docs/evidencias/T-35_cadastro_retroativo.txt, SOMENTE ACRESCENTE com tee -a, sem editar nem apagar nada: uma seção "Correção após revisão" com a saída dos testes novos e da suíte completa de projeto_final. Mostre o plano e espere minha confirmação antes de editar.
[E] Extras
Pare ao terminar e liste perguntas abertas.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes acréscimos: no teste do catálogo fixo, confira também que os preços do produto que só existe no catálogo posterior ficam válidos, com cadastro_retroativo falso, no dia posterior. Na evidência, explique para cada teste novo que alteração do código o faria falhar. Se algum teste novo falhar, pare e mostre a saída, sem alterar src/ nem testes existentes. Na evidência, só acrescente com tee -a, sem editar nem apagar texto existente. Sem rede, sem bucket, sem commit nem push. Ao terminar, pare e liste perguntas abertas."

**Data:** 2026-11-23, entre 01h58 e 02h04 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `specs/spec.md` e `specs/tasks.md` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com quatro ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano propôs alterar RF-13, RF-14 e RF-16 (linha 191) na spec e criar a T-36 na tasks.md, com ajustes nas T-17, T-18 e T-19. Após a confirmação, o diff trouxe: RF-13 com as regras do ADR-005, origens de RF-13 e RF-14 atualizadas, método confirmado no RF-16, T-36 criada (origem no estilo da T-30), T-36 nas dependências da T-17 com testes sintéticos e conferência da evidência, e coberturas atualizadas. A revisão apontou duas omissões do Copilot: o "Então" do RF-13 perdeu a cláusula "preços carregados são identificados no painel sem gravar valores inventados na silver", e a T-19 não recebeu o acréscimo previsto no plano. As duas foram corrigidas pelo aluno com um script do agente revisor, não com novo prompt. O OBJ-06 previsto no plano para as T-17 e T-18 não foi aplicado (não era exigido). Commits: 3fbe09c (spec) e 568c6ac (tasks).

Prompt 33 (T-36): ajustar a spec e a tasks.md à decisão do ADR-005

[C] Personagem
Você é o engenheiro de especificação que ajusta specs/spec.md e specs/tasks.md à decisão do aluno registrada em docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md (commits 96e3708 e bbca40e). Requisitos: RF-13, RF-14; objetivo OBJ-06. Relacionados: docs/adr/ADR-007-taxa-de-venda.md.

[R] Pedido
Contexto: o ADR-005 registra que a regra literal da spec para as carteiras selado (booster box) e cesta_raras (R$ 100 em cada uma das 10 cartas de maior preço) resulta, com os preços de 31/10/2026, em duas carteiras 100% em caixa, iguais à carteira cdi. O aluno decidiu, no ADR-005, as regras abaixo, que divergem do texto atual de RF-13:
- selado: entre os produtos com tipo_produto = selado e market_price > 0 no primeiro dia, o de maior market_price em US$ tal que market_price × PTAX de venda ≤ R$ 1.000; desempate pelo menor product_id; máximo de unidades inteiras; a sobra rende CDI.
- cesta_raras: entre as cartas (tipo_produto = carta, inclui Code Card) com preço no primeiro dia e market_price × PTAX de venda ≤ R$ 100, as 10 de maior market_price; desempate pelo menor product_id; uma unidade de cada; a sobra rende CDI.
- A seleção usa só preços e câmbio do primeiro dia.
- O método de classificação carta/selado foi confirmado no ADR-005 (função classificar de src/silver.py).

Mostre um plano em tópicos, sem editar nada, com:
1. Leia, sem alterar: AGENTS.md, specs/spec.md, specs/tasks.md e os ADR-005 e ADR-007. Liste todos os trechos de spec.md e tasks.md que citam booster box, "R$ 100", "10 cartas de maior preço", selado ou cesta_raras, e o trecho da linha 191 de spec.md que diz que o método de classificação "será confirmado no ADR-005". Para cada trecho, cite arquivo e linha.
2. Para cada trecho que precise mudar, mostre o texto atual e o texto proposto, só o necessário: RF-13 (e RF-14 se repetir a regra) mantendo Dado/Quando/Então, a ligação ao objetivo e a Origem ("decisão do aluno, ADR-005"); a linha 191 passa a dizer que o método foi confirmado no ADR-005. Hipóteses mantêm a marca "hipótese, validação pendente".
3. Proponha uma nova tarefa em specs/tasks.md para o ADR-005 (a tasks.md hoje só tem tarefa para os ADR-006 e ADR-007, não para o 005), com número seguinte ao último existente, requisito, origem e verificação executável (conferir no histórico os commits do ADR-005 e a presença das regras e do método no arquivo). Deixe a caixa de seleção desmarcada.
4. Proponha, para as tarefas de implementação das carteiras selado e cesta_raras e do teste de seleção só com dados do primeiro dia, o ajuste mínimo dos campos de requisito e verificação para a regra do ADR-005, e inclua na verificação a conferência com docs/evidencias/ADR-005_selecao_primeiro_dia.txt (selado: product_id 565630, 1 unidade; cesta_raras: os 10 product_id da tabela do ADR-005). Preserve as dependências já escritas (ADR-007 antes da execução da T-18; ADR da carteira propria antes do primeiro cálculo).
5. Se alguma mudança tocar mais que o necessário, ou se encontrar conflito entre o ADR-005 e o texto da spec além do descrito, pare e liste como pergunta aberta, sem resolver.

[A] Ajustes
Altere somente specs/spec.md e specs/tasks.md, e só depois da minha confirmação do plano. Não altere src/, tests/, docs/adr/ nem docs/evidencias/. Não crie requisito novo além do que o ADR-005 decide; não invente números: os valores vêm do ADR-005 e da evidência. Não leia nem imprima .env. Sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], uma para a spec e outra para a tasks.md. Não declare sucesso sem mostrar a saída real de git --no-pager diff dos dois arquivos.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha, com texto atual e texto proposto lado a lado. Depois da confirmação: os arquivos editados e o diff completo.

[E] Extras
Ao terminar o plano, liste as perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) escreva o "Então" do RF-13 seguindo exatamente a regra do ADR-005, sem acrescentar regra nova; o texto vai aparecer no diff. (2) Na T-36, use a mesma coluna e o mesmo estilo da T-30 para a origem ("Decisão do aluno no ADR-005, 22/11/2026"), sem "Dependências: Nenhuma"; mostre o cabeçalho da tabela da tasks.md para confirmar os nomes das colunas. (3) Acrescente a T-36 às dependências da T-17. (4) Na verificação da T-17, inclua testes com dados sintéticos para cada regra do ADR-005: fronteira de R$ 1.000 e de R$ 100 (igual ao limite conta como cabe), desempate pelo menor product_id, produto sem preço ignorado, Code Card incluída na cesta_raras e unidades inteiras com sobra em CDI, além da conferência com a evidência. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Altere só specs/spec.md e specs/tasks.md. Sem git commit nem git push. Ao final, mostre o git --no-pager diff dos dois arquivos, liste as perguntas abertas e pare."

**Data:** 2026-11-23, entre 02h00 e 03h00 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/selecao_carteiras.py`, `tests/test_portfolio_selection.py` e `docs/evidencias/T-17_selecao_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com seis ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o Copilot escreveu os testes antes do código e entregou o módulo com a suíte passando (198 testes, segundo o relatório dele); a revisão achou uma redução por produto antes do limite, validações não pedidas e testes que não protegiam a regra, corrigidos nos Prompts 35 e 36.

Prompt 34 (T-17): seleção das cinco carteiras com dados do primeiro dia

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-17 (specs/tasks.md), a seleção das cinco carteiras usando somente dados do primeiro dia da janela. Requisitos: RF-13 e RF-14. Decisões do aluno: docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md, docs/adr/ADR-006-regra-da-carteira-propria.md e docs/adr/ADR-007-taxa-de-venda.md (todos commitados antes desta tarefa, como T-29 e T-30 exigem). Código novo: não existe módulo anterior para esta tarefa.

[R] Pedido
Regras (fonte: os ADRs; leia-os e não reinterprete):
- Primeiro dia = menor data com preço; capital de R$ 1.000; preços e PTAX de venda por ASOF (a última de fechamento conhecida, nunca posterior ao dia do preço).
- selado (ADR-005): entre produtos com tipo_produto = selado e market_price > 0, o de maior market_price em US$ tal que market_price × PTAX de venda ≤ R$ 1.000; desempate pelo menor product_id; máximo de unidades inteiras; a sobra rende CDI.
- cesta_raras (ADR-005): entre cartas (tipo_produto = carta, inclui Code Card) com market_price > 0 e market_price × PTAX de venda ≤ R$ 100, as 10 de maior market_price; desempate pelo menor product_id; uma unidade de cada; a sobra rende CDI.
- propria (ADR-006): R$ 500 em selado (mesma regra do selado, com teto de R$ 500, máximo de unidades inteiras) e R$ 500 em carta (a de maior market_price com market_price × PTAX de venda ≤ R$ 500, Code Card EXCLUÍDA, 1 unidade); cada sobra rende CDI; se nenhuma opção couber em uma metade, ela fica em caixa. A divisão 50/50 e a metade sem candidato são hipóteses, validação pendente.
- dolar (RF-13): converte R$ 1.000 pela PTAX de venda do primeiro dia e fica em dólar parado.
- cdi (RF-13): R$ 1.000 em caixa rendendo CDI (a evolução do valor é da T-18, não desta tarefa).
- Esta tarefa só seleciona composições. Não calcule retorno, valor de liquidação, taxa de venda nem carteira ao longo do tempo (isso é T-18).

Mostre um plano em tópicos, sem editar nada além de ler código e testes:
1. Leia antes, sem alterar: AGENTS.md, os ADR-005, ADR-006 e ADR-007, RF-13 e RF-14 em specs/spec.md, as tarefas T-17, T-18 e T-19 em specs/tasks.md, src/gold.py, src/fx_asof.py, src/retorno_risco.py e tests/test_return_risk_metrics.py (padrão do projeto: função pura que recebe os dados) e src/concentracao_valor.py (critério de Code Card). Responda no plano: (a) de onde vêm o primeiro dia, o preço em US$, tipo_produto, raridade e a PTAX de venda por ASOF para a seleção, e se o fato do gold usa cotação de compra ou de venda em market_price_brl; (b) como obter esses dados da silver local, sem rede e sem bucket, para a conferência com dados reais.
2. Proponha o nome do módulo (padrão dos existentes, por exemplo src/selecao_carteiras.py), a assinatura e a estrutura de saída: função pura, sem rede, com os valores das regras como parâmetros com padrão igual ao dos ADRs; por carteira, as posições (product_id, acabamento, unidades, preço em US$, PTAX de venda usada, custo em R$), o caixa em R$, o dólar parado em US$ (só dolar) e os metadados (data inicial, PTAX de venda e sua data).
3. Escreva primeiro tests/test_portfolio_selection.py, sem rede e sem bucket, e mostre a falha antes do código. Para cada regra, um teste que falharia se a regra fosse removida: (a) fronteira de R$ 1.000 e de R$ 100 e de R$ 500, com igualdade ao limite elegível; (b) desempate pelo menor product_id; (c) produto com market_price nulo ou zero é ignorado (nulo não é zero); (d) selado só considera tipo_produto selado e a cesta e a metade carta só consideram carta; (e) Code Card entra na cesta_raras e fica fora da metade carta da propria; (f) unidades inteiras e sobra em caixa; (g) selado com máximo de unidades quando o preço é baixo; (h) propria com 1 unidade de carta e metade sem candidato em caixa; (i) dolar converte R$ 1.000 pela PTAX de venda e cdi tem R$ 1.000 em caixa; (j) preços de dias posteriores nunca alteram a seleção (inclua dias posteriores que mudariam a escolha se fossem usados); (k) PTAX por ASOF: usa a última de fechamento até o dia do preço, nunca posterior; (l) a função não altera os dados de entrada e dá o mesmo resultado duas vezes.
4. Faça a implementação mínima para os testes passarem, sem valores fixos de produto no código (os product_id das evidências só aparecem na conferência real), sem apelidos nem funções públicas além das pedidas.
5. Conferência com dados reais, somente leitura da silver local: selado = product_id 565630, 1 unidade, R$ 649,89, sobra R$ 350,11; cesta_raras = os product_id 590003, 589869, 593855, 593857, 590057, 590063, 593859, 590024, 589984 e 589865, custo R$ 540,92, sobra R$ 459,08; PTAX de venda 5,4212 (fechamento de 30/10/2026). Mostre, pela primeira vez, a composição da propria. Se algum valor divergir do ADR-005, pare e mostre, sem ajustar.
6. Rode a suíte completa de projeto_final.

[A] Ajustes
Altere somente os três arquivos novos abaixo; não altere src/gold.py, src/silver.py, src/fx_asof.py, src/collector.py nem testes existentes, e não edite specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local e nenhum comando que grave no bucket. Não leia nem imprima .env. Não rode pip install. Sem git commit nem git push; proponha a mensagem no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver nos ADRs é pergunta aberta, não decisão sua. Se algum teste novo já passar antes do código, diga por quê. Grave as saídas com 2>&1 | tee -a, sem retranscrever, em um arquivo novo, e não sobrescreva nenhuma evidência existente; se algo precisar de correção depois, só acrescente. Não declare sucesso sem mostrar a saída real. Mostre o plano em tópicos e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Arquivos: src/selecao_carteiras.py (ou o nome que o plano justificar), tests/test_portfolio_selection.py e docs/evidencias/T-17_selecao_carteiras.txt (falha antes, testes depois, conferência com dados reais e suíte completa). Registre as hipóteses dos ADRs como hipótese, validação pendente.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) Política de arredondamento: a elegibilidade e o máximo de unidades usam o valor exato em Decimal, sem arredondar (market_price × PTAX de venda comparado direto com o limite); o custo_brl de cada posição é round(unidades × market_price_usd × ptax_venda, 2) com ROUND_HALF_UP; o caixa_brl é o capital menos a soma dos custo_brl arredondados, o que reproduz a evidência do ADR-005 (cesta: custo 540,92 e sobra 459,08; selado: custo 649,89 e sobra 350,11). Converta os float da silver para Decimal por str(), nunca por Decimal(float). Acrescente um teste de arredondamento e um teste de fronteira com igualdade exata (por exemplo, preço 10 × PTAX 10 = 100). (2) cdi.caixa_brl e dolar_parado_usd devem usar capital_brl, sem valor fixo de 1000 no código. (3) Primeiro dia = menor data com pelo menos um market_price não nulo. (4) Se houver menos de 10 cartas elegíveis para a cesta_raras, compre as que houver e deixe o resto em caixa (hipótese, validação pendente); cubra com teste e liste como pergunta aberta para o ADR, sem alterá-lo. (5) Escreva todos os testes antes do código, rode e mostre a falha antes de implementar, e inclua o teste da propria com 1 unidade de carta e o da metade selado da propria comprando várias unidades. Na evidência, explique para cada teste que alteração do código o faria falhar. (6) Nomeie os parâmetros de entrada pelo conteúdo real (preco_diario, produto, cambio_diario, como na silver) e documente na docstring as colunas exigidas; não use o gold, porque o fato usa cotação de compra. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Esta mensagem não autoriza leitura nem gravação no bucket. Altere só os três arquivos novos. Sem git commit nem git push. Ao terminar, mostre a saída real da conferência com dados reais e da suíte completa, liste as perguntas abertas e pare."

**Data:** 2026-11-23, entre 11h00 e 12h00 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/selecao_carteiras.py`, `tests/test_portfolio_selection.py` e `docs/evidencias/T-17_selecao_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com quatro ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** regra do acabamento (opção c) aplicada, testes reforçados e nota de correção acrescentada à evidência (28 testes da T-17 e 211 na suíte, segundo o relatório do Copilot); a revisão achou um fallback não pedido para o primeiro dia e fixtures ainda fracos, tratados no Prompt 36.

Prompt 35 (T-17): correção após revisão (acabamento, arredondamento e testes)

[C] Personagem
Você é o engenheiro que corrige a T-17 (specs/tasks.md) após revisão. Requisitos: RF-13 e RF-14. Decisões do aluno: docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md, ADR-006-regra-da-carteira-propria.md, ADR-007-taxa-de-venda.md e a decisão (c) abaixo, que o aluno registrará em adendo ao ADR-005.

[R] Pedido
Contexto: a conferência com dados reais está correta e não deve mudar (selado 565630 × 1, R$ 649,89, caixa R$ 350,11; cesta custo R$ 540,92, caixa R$ 459,08; propria 565629 e 593169, caixa R$ 276,22; PTAX 5,4212). A revisão achou uma regra implícita no código sobre o acabamento e vários testes que não protegem a regra que dizem proteger. Mostre um plano em tópicos, sem editar nada, com:
1. Regra do acabamento, decisão do aluno (opção c): para cada carteira, considere as linhas (product_id, acabamento) do primeiro dia com market_price > 0, tipo_produto correto e market_price × PTAX de venda ≤ limite; por product_id, mantenha só a linha de maior market_price entre as elegíveis (desempate: menor nome do acabamento, hipótese, validação pendente); depois ordene por market_price decrescente e product_id crescente. Um product_id aparece no máximo uma vez em cada carteira. Hoje o código reduz por produto ANTES de aplicar o limite (linhas 196 a 216); mostre no plano o que muda.
2. Mantenha as duas validações (group_id misturado e product_id duplicado em produto) e acrescente um teste para cada uma.
3. Ajustes pequenos: remova a atribuição morta de selado_caixa na linha 259; na docstring, registre que a propria usa 2 × metade_propria_brl como base (não deriva de capital_brl), a regra do acabamento e as hipóteses (divisão 50/50, menos de 10 cartas elegíveis, desempate por acabamento), todas "hipótese, validação pendente".
4. Testes: escreva ou ajuste primeiro, rode contra o código ATUAL e mostre as falhas antes de alterar o código. Cada teste abaixo precisa falhar se a regra que protege for removida:
 (a) ROUND_HALF_UP real: carta com preço 10.005 e PTAX 1 dá custo_brl 10.01 (ROUND_HALF_EVEN ou ROUND_DOWN dariam 10.00); renomeie o teste atual para refletir o que ele de fato verifica.
 (b) Soma dos arredondados: duas cartas com custo exato 10.004 cada dão custo_brl 10.00 cada e caixa da cesta 1000 − 20.00 (e não 1000 − 20.008 arredondado).
 (c) Conversão por str(): preço 1.1, PTAX 100 e limite_cesta_carta_brl = Decimal("110") é elegível (falharia com float ou Decimal(float)).
 (d) Acima do limite é excluído: 100.01 na cesta, 500.01 na metade carta e na metade selado da propria, 1000.01 no selado; e carta exatamente em R$ 500 é elegível na metade carta.
 (e) Corte em 10: com 12 cartas elegíveis entram só as 10 de maior preço, em ordem decrescente; com 11 cartas e a 10ª e a 11ª de mesmo preço, entra o menor product_id.
 (f) Piso: selado com quociente de fração maior que 0,5 (por exemplo preço 11.5, PTAX 10, limite 1000) compra 8 unidades, não 9.
 (g) Filtros de tipo: um selado mais barato que o teto da cesta não entra na cesta nem na metade carta; uma carta mais cara que o selado não vira o selado escolhido.
 (h) Code Card: na propria, uma Code Card com preço MAIOR que a carta normal, ambas dentro de R$ 500, não é escolhida; na cesta, essa Code Card entra.
 (i) Nulo e zero: produto único com market_price nulo, e outro sozinho com zero, não geram posição e deixam o caixa integral; na cesta, uma carta com preço zero e uma nula não aparecem entre as posições.
 (j) ASOF: três cotações (28/10 venda 7, 29/10 venda 8, 01/11 venda 12) e preço em 31/10 usam a de 29/10.
 (k) Acabamento: (k1) produto com acabamento caro acima do limite e outro mais barato dentro do limite é elegível pelo mais barato; (k2) produto com dois acabamentos dentro do limite gera uma única posição, a de maior preço; (k3) o mesmo product_id nunca aparece duas vezes na cesta; (k4) desempate pelo menor nome de acabamento quando os preços são iguais.
 (l) Validações: group_id misturado e product_id duplicado levantam ValueError.
5. Implemente a mudança mínima no código para os testes passarem.
6. Rode de novo a conferência com dados reais (mesmos valores acima) e a suíte completa.

[A] Ajustes
Altere somente src/selecao_carteiras.py e tests/test_portfolio_selection.py. Em docs/evidencias/T-17_selecao_carteiras.txt SOMENTE ACRESCENTE com tee -a, sem editar nem apagar nada: uma seção "Correção após revisão (23/11/2026)" com a nota, as falhas dos testes novos contra o código atual, os testes depois, a conferência real e a suíte completa. Na nota: (i) explique o que causou as 3 falhas da segunda execução da evidência (F......F...F...) e o que foi alterado nos testes depois; (ii) para cada teste novo ou alterado, diga que alteração do código o faria falhar; (iii) diga quais testes já passavam antes da correção e por quê. Sem rede nem bucket, sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RF-yy]. Se algum teste novo falhar por motivo diferente do esperado, ou algum valor real divergir da conferência, pare e mostre, sem ajustar. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos alterados e a evidência acrescentada.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Regra do acabamento: "c"
2. Confirmação do plano: "Confirmado, com estes ajustes: (1) Os números de linha do meu prompt (196 a 216, 259 e outros) estavam deslocados, porque vinham de uma listagem que incluía linhas de comando; localize os trechos pelo conteúdo, não pelo número. (2) Não mantenha os testes existentes de tipo/Code Card e de nulo/zero como estão: substitua ou reforce conforme (g), (h) e (i) do prompt, com fixtures que discriminem: uma Code Card com preço MAIOR que a carta normal na propria; um selado mais barato que o teto da cesta; uma carta mais cara que o selado; um produto sozinho com preço nulo e outro com zero. (3) Na nota da evidência, aponte quais afirmações das linhas 105 a 119 não eram verdadeiras com os fixtures atuais (por exemplo, a de test_tipo_produto_e_code_card sobre a Code Card na propria e a de test_nulo_e_zero_sao_ignorados) e corrija-as apenas por acréscimo, sem editar o texto anterior. (4) Mostre, antes de alterar o código, a falha de cada teste novo ou reforçado contra o código atual, e diga quais passaram e por quê. Se algum teste falhar por motivo diferente do esperado, ou algum valor real divergir da conferência, pare e mostre. Altere somente src/selecao_carteiras.py e tests/test_portfolio_selection.py; na evidência, só acrescente com tee -a. Sem rede, sem bucket, sem commit nem push. Ao terminar, mostre a saída real e a suíte completa, liste as perguntas abertas e pare."

**Data:** 2026-11-23, entre 17h00 e 18h00 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/selecao_carteiras.py`, `tests/test_portfolio_selection.py` e `docs/evidencias/T-17_selecao_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com quatro ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** fallback removido (a função levanta ValueError sem market_price não nulo), fixtures corrigidos e mutações (i) a (v) acrescentadas à evidência (29 testes da T-17 e 212 na suíte, segundo o relatório do Copilot). A revisão achou uma atribuição falsa na nota da evidência (a falha de test_acabamento_caro_acima_limite_nao_impede_mais_barato foi atribuída à mutação pelo menor nome, mas vem de reduzir por produto antes do limite); a lista de mutações do prompt não incluía essa mutação. O aluno corrigiu por acréscimo à evidência com um script do agente revisor (mutação (vi), baseline 1 passed e cópia mutada com 1 failed, 28 passed), não com novo prompt.

Prompt 36 (T-17): segunda correção após revisão (fallback e testes que não discriminam)

[C] Personagem
Você é o engenheiro que corrige a T-17 (specs/tasks.md) pela segunda vez após revisão. Requisitos: RF-13 e RF-14. Decisões do aluno: docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md, ADR-006-regra-da-carteira-propria.md e ADR-007-taxa-de-venda.md.

[R] Pedido
Contexto: a conferência com dados reais e os 28 testes estão corretos e os valores de produção não devem mudar. A revisão achou um comportamento não pedido e testes que não discriminam. Mostre um plano em tópicos, sem editar nada, com:
1. Comportamento não pedido (decisão do aluno, opção A): quando não existe nenhum market_price não nulo, o código atual usa a primeira data com qualquer linha e devolve composições vazias (bloco que define data_inicial, logo depois de datas_com_preco). Remova esse fallback: a função deve levantar ValueError("não há primeiro dia com market_price não nulo") quando não houver nenhum market_price não nulo. Troque a mensagem "não há datas no fato_preco_diario" por uma que cite preco_diario. Registre o comportamento na docstring. Adapte test_nulo_e_zero_sao_ignorados: o caso do selado com preço nulo deve incluir outro produto com preço válido (por exemplo uma carta de 10.0) para o primeiro dia existir. Acrescente um teste que exige ValueError quando todos os preços são nulos.
2. Testes que não discriminam (localize pelo nome do teste, não pelo número de linha):
 (a) test_mesmo_product_id_nunca_aparece_duas_vezes_na_cesta: com PTAX 10 e preços 12, 15 e 11 nada cabe em R$ 100 e a cesta fica vazia. Use PTAX 1 (ou preços menores) para os três serem elegíveis; afirme que o product_id 1 aparece exatamente uma vez, com o acabamento de maior preço, e que o produto 2 também entra.
 (b) test_acabamentos_de_um_produto_reduzem_a_uma_posicao_maior_preco: o acabamento de maior preço ("Alpha", 15) também é o de menor nome. Inverta: o de maior preço deve ter o nome maior (Zeta, 15) e o de menor preço o menor nome (Alpha, 12); esperado Zeta.
 (c) test_tipo_produto_e_code_card_discriminantes: a carta de 120.0 custa R$ 1.200, acima do limite de R$ 1.000 do selado. Use 60.0 (R$ 600: acima dos tetos da cesta e da metade carta, abaixo do limite do selado), de modo que a carta vencesse o selado de 8.0 se o filtro de tipo fosse removido.
 (d) test_acima_do_limite_excluido_e_500_na_carta_propria_elegivel: o preço 100.01 é em US$ (R$ 1.000,10), não testa a fronteira de R$ 100. Acrescente à cesta uma carta de preço 10.001 com PTAX 10 (R$ 100,01), que deve ser excluída, e uma de 10.0 (R$ 100,00), que deve ser elegível.
3. Mutação: para o teste do ValueError e para (a) a (d), rode o teste contra uma cópia modificada do módulo, em um diretório temporário FORA do repositório (copie o necessário; não altere src/ do repositório para isso), e mostre a falha: (i) remover o filtro de tipo_produto do selado principal faz (c) falhar; (ii) não reduzir por product_id faz (a) falhar; (iii) escolher o acabamento pelo menor nome em vez do maior preço faz (b) falhar; (iv) aceitar até R$ 100,02 no teto da cesta (por exemplo trocando "> limite" por "> limite + Decimal('0.02')") faz (d) falhar; (v) reintroduzir o fallback faz o teste do ValueError falhar. Se alguma mutação não fizer o teste falhar, pare e mostre.
4. Aplique a correção mínima no código (item 1) e nos testes (itens 1 e 2), rode os testes da T-17, a conferência com dados reais (mesmos valores de antes) e a suíte completa.

[A] Ajustes
Altere somente src/selecao_carteiras.py e tests/test_portfolio_selection.py. Em docs/evidencias/T-17_selecao_carteiras.txt SOMENTE ACRESCENTE com tee -a, sem editar nem apagar nada: uma seção "Correção 2 após revisão (23/11/2026)" com uma nota que corrija, por acréscimo, as imprecisões da seção anterior: (i) a falha de test_acima_do_limite... no "antes" foi uma expectativa errada do teste sobre o selado principal (o produto 4, a R$ 500,01, cabe no limite de R$ 1.000), não um defeito do código; (ii) a primeira falha de test_acabamento_caro... veio de um fixture errado (preço 40.0 = R$ 400, acima do limite de R$ 100), por isso falhou mesmo depois da correção do código, e a versão final (9.0) só é mostrada falhando agora, pela mutação; (iii) a afirmação de que "uma carta normal cara não vira selado" não era verdadeira com o fixture anterior (R$ 1.200 > R$ 1.000); (iv) o fallback do primeiro dia não foi pedido e foi retirado. Depois da nota, as mutações, os testes depois, a conferência real e a suíte completa. Sem rede nem bucket, sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RF-yy]. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar.

[T] Tipo de saída
Plano em tópicos, citando o nome da função ou teste; depois da confirmação, os arquivos alterados e a evidência acrescentada.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) A ordem é: primeiro grave os testes corrigidos no repositório e rode-os contra o código ATUAL, mostrando quais passam e quais falham (o do ValueError deve falhar, porque o fallback ainda existe; os demais devem passar, porque o código já estava certo e os fixtures é que eram fracos, e a evidência deve dizer isso); só depois rode as mutações em cópia temporária fora do repositório, sempre usando o arquivo de teste já corrigido. (2) Em cada mutação, mostre também que o mesmo teste passa no código sem mutação, para provar que a falha vem da mutação. (3) No teste da fronteira de R$ 100, use product_id que não colidam com os já existentes no teste e mantenha as asserções anteriores. (4) Proponha as mensagens de commit no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Se alguma mutação não fizer o teste falhar, ou algum valor real divergir, pare e mostre. Altere somente src/selecao_carteiras.py e tests/test_portfolio_selection.py; na evidência, só acrescente com tee -a. Sem rede, sem bucket, sem commit nem push. Ao terminar, mostre a saída real e a suíte completa, liste as perguntas abertas e pare."

**Data:** 2026-11-23, entre 20h00 e 21h00 (Brasília)
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/valor_carteiras.py`, `tests/test_portfolio_returns.py` e `docs/evidencias/T-18_valor_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com dez ajustes e decisões (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano propôs o módulo src/valor_carteiras.py e testes antes do código; a revisão achou o fator do CDI sem a divisão por 100 e lacunas (parâmetros duplicados, capital fixo, grade de datas e taxa nas carteiras dolar e cdi sem decisão), resolvidas na confirmação. O Copilot entregou 12 testes da T-18 e a suíte com 224 testes (segundo o relatório dele); a revisão achou o contador de dias por posição, um fallback de data inicial não pedido, testes que não discriminavam e explicações da evidência não verdadeiras, corrigidos no Prompt 38. Conferência independente do aluno e do revisor: dolar, selado e cdi bateram com a silver local.

Prompt 37 (T-18): valor das cinco carteiras ao longo do tempo, com e sem taxa, sem publicar

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-18 (specs/tasks.md), o cálculo do valor das cinco carteiras ao longo do tempo, com e sem taxa de venda. Requisitos: RF-13 e RNF-01. Decisões do aluno: docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md (com o adendo de 23/11/2026), ADR-006-regra-da-carteira-propria.md e ADR-007-taxa-de-venda.md. Código existente que esta tarefa usa: src/selecao_carteiras.py (T-17, só leitura), src/fx_asof.py e src/retorno_risco.py.

[R] Pedido
Escopo: função pura, sem rede e sem bucket, que recebe a composição inicial (saída de selecionar_carteiras) e as tabelas da silver (preco_diario, cambio_diario, cdi_diario) e devolve, para cada carteira e cada dia, o valor em R$. Não altere a composição das carteiras: ela vem da T-17 e usa só o primeiro dia.
Regras (fonte: os ADRs e RF-13; leia-os e não reinterprete):
- Valor de liquidação do dia = valor das posições + caixa. Posição de selado ou carta: unidades × market_price (US$) × PTAX de COMPRA por ASOF (a última de fechamento até o dia, nunca posterior). A compra inicial usa PTAX de venda e já está na T-17.
- Com taxa: a taxa de venda (parâmetro taxa_venda, valor do ADR-007, hipótese, validação pendente) incide sobre o valor das posições vendidas; a regra exata (sobre posições, caixa, dolar) é a do ADR-007 e do RF-13. O que o ADR-007 não disser vira pergunta aberta, não decisão sua.
- Sem taxa: mesma conta com taxa_venda = 0.
- Caixa (sobra) rende CDI, composto sobre a série cdi_diario da silver, nos dias úteis em que há taxa. A carteira cdi é só caixa rendendo CDI.
- dolar: US$ parados × PTAX de compra do dia.
- Preço carregado: se um produto não tem market_price não nulo no dia, use o último preço conhecido até o dia e marque o dia como "preço carregado". Nulo não é zero: nunca valorize uma posição a zero por falta de preço. Dia sem coleta é lacuna declarada, nunca preenchida com dado inventado: a carga de preço continua marcada como carregada, sem gravar valor inventado na silver.
- Métricas por carteira e taxa: retorno_acumulado (valor do dia sobre capital inicial, menos 1), excesso sobre o CDI (diferença para o retorno acumulado da carteira cdi), perda máxima (use src/retorno_risco.py, sem reescrever) e número de dias com preço carregado.
- Saída no formato do contrato comum, com as colunas data, group_id, carteira, valor_brl, retorno_acumulado e taxa_venda (uma linha por data, carteira e variante de taxa). Colunas extras são permitidas. Esta tarefa NÃO grava em tcg/gold_turma/carteira/.

Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, os ADR-005, ADR-006 e ADR-007, RF-13, RF-14 e RNF-01 em specs/spec.md, as tarefas T-17, T-18 e T-19 em specs/tasks.md, src/selecao_carteiras.py, src/fx_asof.py, src/retorno_risco.py, tests/test_return_risk_metrics.py e src/gold.py. Cite os trechos de RF-13 que definem a taxa, o contrato e o carregamento de preço (arquivo e linha). Responda: (a) quais colunas a silver local tem em preco_diario, cambio_diario e cdi_diario (nomes e tipos) e como a série cdi_diario informa os dias úteis; (b) como a PTAX de compra por ASOF é obtida (o fato do gold usa cotação de compra em market_price_brl, confira em src/gold.py); (c) onde o texto de RF-13 e o ADR-007 divergem ou calam sobre a taxa nas carteiras dolar e cdi e no caixa.
2. Proponha o nome do módulo (por exemplo src/valor_carteiras.py), a assinatura e a estrutura de saída: função pura, parâmetros com padrão igual ao dos ADRs, entradas nomeadas como na silver.
3. Escreva primeiro tests/test_portfolio_returns.py (nome da T-18), sem rede e sem bucket, e mostre a falha antes do código. Um teste que falharia se a regra fosse removida, com fixtures que discriminem, para: (a) PTAX de compra por ASOF no dia do valor (cotação posterior ao dia nunca usada); (b) taxa aplicada só onde o ADR-007 manda, e variante sem taxa igual à com taxa = 0; (c) unidades inteiras e sobra rendendo CDI composto em dias úteis; (d) dolar valorizado por PTAX de compra; (e) cdi só com caixa; (f) preço carregado: último preço conhecido usado, dia marcado, nunca zero para nulo; (g) retorno acumulado e excesso sobre o CDI com números conferíveis à mão; (h) perda máxima e dias com preço carregado; (i) a composição inicial não muda ao acrescentar dias posteriores; (j) a função não altera os dados de entrada e dá o mesmo resultado duas vezes; (k) saída com as colunas e tipos do contrato, sem nulo em valor_brl.
4. Faça a implementação mínima para os testes passarem, sem valores fixos de produto no código.
5. Conferência com dados reais, somente leitura da silver local: mostre o valor das cinco carteiras no primeiro e no último dia, com e sem taxa, e o número de dias com preço carregado. Não compare com valores esperados que eu não informei: mostre o que sair e me diga o que parece estranho.
6. Rode a suíte completa de projeto_final.

[A] Ajustes
Crie somente src/valor_carteiras.py (ou o nome que o plano justificar), tests/test_portfolio_returns.py e docs/evidencias/T-18_valor_carteiras.txt. Não altere src/selecao_carteiras.py, src/gold.py, src/silver.py, src/fx_asof.py, src/retorno_risco.py, testes existentes nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket nem a publicação em tcg/gold_turma/carteira/; use só a silver local. Não leia nem imprima .env. Não rode pip install. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver nos ADRs ou em RF-13 é pergunta aberta, não decisão sua; valores sem origem levam "hipótese, validação pendente". Se algum teste novo já passar antes do código, diga por quê. Para cada teste, explique na evidência que alteração do código o faria falhar. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente; correções depois só por acréscimo. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos novos, a falha antes, os testes depois, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes e decisões minhas: (1) Corrija a composição do CDI: taxa_dia está em % ao dia, como publicada, então o fator do dia é (1 + taxa_dia/100), não (1 + taxa_dia). Acrescente um teste com taxa_dia = 0.05 (fator 1.0005) que falharia se a divisão por 100 fosse omitida. (2) Grade de datas (decisão do aluno, hipótese, validação pendente): uma linha por data distinta de preco_diario maior ou igual à data inicial; datas só de câmbio ou só de CDI não criam linhas; dia sem coleta é lacuna, nunca preenchido. (3) CDI (decisão do aluno, hipótese, validação pendente): o caixa rende apenas as taxas de cdi_diario com data maior que a data inicial e menor ou igual à data da linha; a taxa do próprio dia inicial não conta; dia sem taxa publicada não rende. Teste com compra num dia sem taxa (sábado) e num dia com taxa. (4) A taxa de venda incide só nas posições de carta e selado; dolar e cdi não pagam taxa e as duas variantes dão o mesmo valor (decisão do aluno, a ser registrada por mim em adendo ao ADR-007; não altere o ADR). (5) Perda máxima = maior queda percentual entre um pico anterior e o vale seguinte da série valor_brl da carteira, por variante de taxa. O plano diz que não há implementação, mas src/retorno_risco.py existe: diga antes de implementar o que ele calcula e, se já calcular algo equivalente, reutilize-o sem alterá-lo. Documente a fórmula na docstring como hipótese, validação pendente. (6) Sem PTAX de compra ASOF para uma data, ou sem nenhum preço conhecido para uma posição, levante ValueError com mensagem clara, sem inventar valor. (7) Só None conta como preço ausente (nulo não é zero). Antes de implementar, conte e mostre quantas linhas com market_price = 0 existem em preco_diario para as posições das cinco carteiras; se houver alguma, pare e pergunte. (8) Assinatura: remova o parâmetro duplicado e use só taxas_venda: Sequence[Decimal] = (Decimal("0"), Decimal("0.15")); capital_brl: Decimal = Decimal("1000") para os retornos, sem 1000 fixo no código; group_id vem dos dados da silver (único, como na T-17), sem padrão fixo. (9) Acrescente à saída o excesso sobre o CDI por data (retorno_acumulado da carteira menos o da carteira cdi, na mesma variante de taxa) como coluna extra, com teste de números conferíveis à mão. O valor_brl do primeiro dia com taxa fica abaixo do capital, pelo spread entre PTAX de venda e de compra e pela taxa: isso é esperado, não corrija. (10) Acrescente testes: PTAX ausente levanta ValueError; datas só de câmbio ou de CDI não geram linhas; dia sem linha do produto marca preço carregado. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Esta mensagem não autoriza leitura nem gravação no bucket. Altere só os três arquivos novos. Sem git commit nem git push. Ao terminar, mostre a saída real da conferência com dados reais e da suíte completa, liste as perguntas abertas e pare."

**Data:** 2026-11-23, entre 00h00 e 01h00 (Brasília)
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `src/valor_carteiras.py`, `tests/test_portfolio_returns.py` e `docs/evidencias/T-18_valor_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com cinco ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** contador de dias por carteira e dia, ValueError sem data_inicial, testes reforçados e mutações acrescentadas à evidência (17 testes da T-18 e 229 na suíte, segundo o relatório do Copilot). Na mutação "linha ausente como zero" as duas primeiras tentativas passaram com a mutação aplicada, porque o teste executado não cobria ausência de linha; só a terceira falhou, e a nota do Copilot dizia que todas falharam. O aluno corrigiu por acréscimo à evidência, com um script do agente revisor, não com novo prompt.

Prompt 38 (T-18): correção após revisão (contador de dias, fallback de data inicial e testes)

[C] Personagem
Você é o engenheiro que corrige a T-18 (specs/tasks.md) após revisão. Requisitos: RF-13 e RNF-01. Decisões do aluno: ADR-005 (com adendo de 23/11/2026), ADR-006, ADR-007 e as decisões (1) a (10) da confirmação da T-18 (grade de datas, CDI em % ao dia sem a taxa do dia inicial, taxa só nas posições, perda máxima, ValueError sem PTAX ou preço).

[R] Pedido
Contexto: a conferência real e os 12 testes têm valores corretos e os valores de produção não devem mudar. A revisão achou os pontos abaixo. Mostre um plano em tópicos, sem editar nada, com:
1. dias_preco_carregado conta posição-dia (o incremento está dentro do laço de posições). A métrica é DIAS: conte cada carteira e dia no máximo uma vez, a partir de carregado_nesta_data. Teste novo: carteira com duas posições carregadas no mesmo dia e um segundo dia carregado dá 2, não 3 nem 4.
2. Comportamento não pedido: sem metadata.data_inicial na composição o código assume a primeira data com preço. Remova e levante ValueError("composição inicial sem data_inicial"). Teste.
3. Docstring de _perda_maxima diz "nunca positivo", mas retorna a queda como fração positiva (0 se não houve queda). Corrija. Remova o comentário obsoleto antes do return. Diga o que src/retorno_risco.py calcula (grep de queda, drawdown, mínimo) e se a perda máxima poderia reutilizá-lo; sem alterá-lo.
4. Testes que não discriminam (localize pelo nome do teste):
 (a) test_taxa_apenas_em_posicoes_e_dolar_cdi_iguais só compara maior que. Acrescente valor exato: caixa 900, posição 1 × 10 × PTAX 10 = 100, taxa 0.15, o selado vale 985.00 (cesta_raras e propria também, com seus caixas); falharia se a taxa incidisse também sobre a sobra (resultado 850.00).
 (b) test_cdi_taxa_porcentagem_e_sabado_sem_taxa: o fixture não tem taxa CDI no dia inicial, então a explicação da evidência "falharia aplicando taxa no dia inicial" não era verdadeira. Acrescente teste com cdi(D1, 0.05) na data inicial: a carteira cdi em D1 fica em 1000.00 e a taxa de D1 não entra depois.
 (c) preço carregado por AUSÊNCIA de linha: teste com o produto 1 sem linha em D2 e outro produto com linha em D2 (para a data existir na grade); preco_carregado True e valor com o último preço.
 (d) um teste de ValueError para group_id misto e outro para linha de preço duplicada (data, product_id, acabamento); se preferir remover alguma dessas validações, diga e pare.
5. Escreva ou ajuste os testes primeiro, rode contra o código ATUAL e mostre quais falham (esperado: os dos itens 1 e 2) e quais já passam e por quê. Depois aplique a correção mínima.
6. Mutações em cópia temporária fora do repositório (não altere src/ do repositório), sempre com o arquivo de teste corrigido e mostrando que o mesmo teste passa no código sem mutação: (i) remover a divisão por 100 do CDI; (ii) aplicar a taxa de venda também à sobra; (iii) trocar "> last_cdi" por ">= last_cdi"; (iv) usar cotacao_venda em vez de cotacao_compra na valorização; (v) contar dias_preco_carregado por posição; (vi) tratar linha de preço ausente como preço zero. Cada uma deve fazer falhar o teste indicado; se alguma não fizer, pare e mostre.
7. Rode de novo a conferência com dados reais (mesmos valores de antes) e a suíte completa.

[A] Ajustes
Altere somente src/valor_carteiras.py e tests/test_portfolio_returns.py. Em docs/evidencias/T-18_valor_carteiras.txt SOMENTE ACRESCENTE com tee -a: uma seção "Correção após revisão (24/11/2026)" com a nota (i) a falha F de test_sobra_cdi_composta_em_dias_uteis na execução anterior foi expectativa errada do teste (1000.00 no lugar de 910.00), não defeito do código; (ii) a explicação de test_cdi_taxa_porcentagem_e_sabado_sem_taxa sobre a taxa no dia inicial não era verdadeira com o fixture anterior; (iii) test_taxa_apenas_em_posicoes_e_dolar_cdi_iguais não provava a fórmula da taxa; (iv) o fallback de data_inicial não foi pedido; (v) dias_preco_carregado contava posições-dia. Depois da nota: testes contra o código atual, mutações, testes depois, conferência real e suíte completa, com a explicação de que alteração do código faria cada teste novo falhar. Não altere specs/tasks.md (a marcação das tarefas é do aluno, e o arquivo já está modificado) nem testes existentes fora do arquivo indicado. Sem rede nem bucket, sem git commit nem git push; proponha as mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar.

[T] Tipo de saída
Plano em tópicos, citando o nome do teste ou da função; depois da confirmação, os arquivos alterados e a evidência acrescentada.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) No teste de dias_preco_carregado, o fixture composicao() tem uma posição por carteira; para ter duas posições carregadas no mesmo dia, acrescente uma segunda posição só nesse teste (por parâmetro opcional ou cópia local), sem mudar o resultado dos outros testes. (2) No teste do ValueError de data_inicial, monte a composição sem a chave metadata e confira a mensagem exata. (3) Mostre, em cada mutação, o baseline do mesmo teste passando no código sem mutação. (4) Na conferência real, mostre também a última data de preço, a data da PTAX de compra usada nela e o fator de CDI aplicado, além dos valores de antes, que não devem mudar. (5) A decisão de reutilizar ou não retorno_risco.py fica como no plano: _perda_maxima própria, sem alterar aquele módulo. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Altere somente src/valor_carteiras.py e tests/test_portfolio_returns.py; na evidência, só acrescente com tee -a. Sem rede, sem bucket, sem commit nem push. Ao terminar, mostre a saída real e a suíte completa, liste as perguntas abertas e pare."

**Data:** 2026-11-24, entre 01h25 e 01h31 (Brasília); início aproximado.
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** `tests/test_rare_basket_stability.py` e `docs/evidencias/T-19_estabilidade_cesta.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com quatro ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano propôs quatro testes sintéticos e a conferência real; os ajustes da confirmação foram usar somente data_local/silver (as outras árvores são cópias de teste), nomear o teste que cada mutação derruba e comparar as cinco carteiras. O Copilot entregou 4 testes (233 na suíte, segundo o relatório dele); a conferência real deu composições iguais com só o primeiro dia e com os 22 dias da silver, e iguais à evidência do ADR-005. Duas das quatro explicações "falharia se..." não tinham mutação demonstrada; o aluno acrescentou à evidência, com um script do agente revisor, as mutações que derrubam o teste incremental e o de ordem das linhas, não com novo prompt.

Prompt 39 (T-19): estabilidade da composição inicial das carteiras com dados posteriores

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-19 (specs/tasks.md), o teste de estabilidade da composição inicial das carteiras selado e cesta_raras. Requisitos: RF-14 e RNF-01. Decisões do aluno: docs/adr/ADR-005-classificacao-e-selecao-das-carteiras.md (com o adendo de 23/11/2026) e ADR-007. Código existente, só leitura: src/selecao_carteiras.py (T-17).

[R] Pedido
Contexto: a T-17 já tem testes sintéticos de que preços de dias posteriores não alteram a seleção. Esta tarefa acrescenta o que a T-19 pede: provar, também com a silver local real, que a composição não muda ao acrescentar dias posteriores, e que ela coincide com docs/evidencias/ADR-005_selecao_primeiro_dia.txt (selado: product_id 565630, 1 unidade; cesta_raras: 590003, 589869, 593855, 593857, 590057, 590063, 593859, 590024, 589984 e 589865). Não altere src/.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, RF-14 e RNF-01 em specs/spec.md, a tarefa T-19 em specs/tasks.md, src/selecao_carteiras.py, tests/test_portfolio_selection.py (cite os testes de dias posteriores que já existem) e docs/evidencias/ADR-005_selecao_primeiro_dia.txt. Diga o que a T-19 acrescenta além do que a T-17 já cobre.
2. Proponha tests/test_rare_basket_stability.py, sem rede e sem bucket, com dados sintéticos: (a) a composição de selado e cesta_raras é idêntica com só o primeiro dia e com o primeiro dia mais dias posteriores; (b) dias posteriores com preços que mudariam a escolha se fossem usados (um produto que passa a custar mais, um que passa a caber no limite, um que sai do limite) não alteram nenhuma posição nem o caixa; (c) acrescentar dias posteriores um a um (D+1, D+2, D+3) mantém a composição igual a cada passo; (d) a ordem das linhas de entrada não muda o resultado. Cada teste precisa falhar se a regra for removida.
3. Escreva primeiro os testes, rode contra o código atual e mostre o resultado. Como a regra já existe, os testes devem passar; para provar que eles discriminam, rode uma mutação em cópia temporária FORA do repositório (por exemplo, fazer a seleção usar a última data em vez da primeira) e mostre a falha do teste, com o baseline do mesmo teste passando no código sem mutação.
4. Conferência com dados reais, somente leitura da silver local: calcule a seleção só com o primeiro dia e com todos os dias da silver e mostre que as duas composições são iguais entre si e iguais às da evidência do ADR-005. Faça isso em um script descartável, sem criar arquivo em src/. Se algo divergir, pare e mostre, sem ajustar.
5. Rode a suíte completa de projeto_final.

[A] Ajustes
Crie somente tests/test_rare_basket_stability.py e docs/evidencias/T-19_estabilidade_cesta.txt. Não altere src/, testes existentes nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Não rode pip install. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], testes em um commit e evidência em outro. Não crie requisito novo. Para cada teste, explique na evidência que alteração do código o faria falhar, e não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, o teste novo, a mutação com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) Na conferência real use somente data_local/silver (não leia data_local/silver_t08_a_retry nem silver_t08_b_retry, que são cópias de teste e duplicariam linhas); mostre os caminhos lidos, o número de linhas de preco_diario, a primeira e a última data e quantas datas distintas há. (2) Faça duas mutações, cada uma em cópia temporária fora do repositório, com baseline do mesmo teste passando no código sem mutação e indicando o teste que a derruba: (i) a seleção passa a usar a última data em vez da primeira; (ii) remover o filtro que descarta as linhas de dias posteriores ao primeiro. Se alguma não fizer um teste falhar, pare e mostre. (3) Na conferência real compare as cinco carteiras (selado, cesta_raras, propria, dolar e cdi), posições e caixa, com só o primeiro dia e com todos os dias; além disso confira selado e cesta_raras contra a evidência do ADR-005. (4) Na evidência, diga que os testes passam contra o código atual porque a regra já existia, e para cada teste diga que alteração faria falhar, sem afirmar falha que não foi mostrada. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Esta mensagem não autoriza leitura nem gravação no bucket. Crie somente tests/test_rare_basket_stability.py e docs/evidencias/T-19_estabilidade_cesta.txt. Sem git commit nem git push. Ao terminar, mostre a saída real e a suíte completa, liste as perguntas abertas e pare."


Prompt 40 (T-20): dashboard da pergunta 1 (Copilot, interrompido por cota)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-20 (specs/tasks.md), o dashboard da pergunta 1. Requisitos: RF-10, RF-11, RF-12 e RNF-01; objetivo OBJ-01. Regras do projeto que valem aqui (AGENTS.md): Code Card fica fora das perguntas 1, 3 e 4; filtros de preço mínimo são em dólar; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado. Código existente, só leitura: src/decomposicao.py (T-12), src/gold.py, src/fx_asof.py e src/concentracao_valor.py (critério de Code Card).

[R] Pedido
Primeira tela do dashboard: pergunta 1, ranking das cartas por variação de valor em reais, com a decomposição em efeito da carta, efeito do câmbio e efeito cruzado, alternador R$/US$, e para cada carta o product_id, a imagem e o link do produto no TCGplayer. Só entram cartas com preço acima de US$ 1 no primeiro dia; Code Card é excluída. Esta tarefa cria também a base comum que as telas das T-21 a T-26 vão reaproveitar (carregamento dos dados, alternador de moeda, imagem e link), sem implementar essas telas.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, specs/plan.md (C4 de contêineres), RF-10, RF-11, RF-12, RNF-01 e OBJ-01, a tarefa T-20 em specs/tasks.md, src/decomposicao.py, tests/test_decomposition.py, src/gold.py, requirements.txt, requirements-gold.txt e o conteúdo atual de dashboard/ (e scripts/). Responda, citando arquivo e linha: (a) qual tecnologia de dashboard o plan.md declara e se ela está nos requirements (não instale nada); (b) de onde o dashboard lê os dados localmente (caminhos, tabelas e colunas do gold e da silver local) e quais colunas trazem imagem e link do produto; se a silver ou o gold não tiverem imagem ou URL, diga e pare nessa parte como pergunta aberta, sem inventar um padrão de URL; (c) qual função de src/decomposicao.py produz os três efeitos, com entrada e saída; (d) o que RF-11 e RF-12 dizem sobre o alternador (o que muda de R$ para US$ na decomposição e no ranking), o período (primeiro ao último dia), o tamanho do ranking e a definição de "preço acima de US$ 1 no primeiro dia" (estritamente maior que 1); (e) conflitos ou lacunas entre RF-10 a RF-12, a T-20 e o código. Não resolva conflitos: liste como pergunta aberta.
2. Proponha a estrutura de arquivos dentro de dashboard/ (e justifique qualquer arquivo novo em src/ por requisito): funções puras de preparação de dados, testáveis sem servidor, separadas da camada de exibição; o que é comum às próximas telas e o que é só da pergunta 1; assinatura das funções.
3. Escreva primeiro tests/test_dashboard_q1.py, sem rede, sem bucket e sem subir servidor, e mostre a falha antes do código. Cada teste precisa falhar se a regra for removida, com fixtures que discriminem: (a) ranking em ordem decrescente de variação em reais, empate pelo menor product_id; (b) a soma dos três efeitos é igual à variação total de cada carta; (c) o alternador muda a unidade e os valores como RF-11 define; (d) filtro de preço acima de US$ 1 no primeiro dia: preço exatamente US$ 1,00 fica fora, 1,01 entra; (e) Code Card é excluída e uma Code Card com a maior variação não aparece; (f) carta sem preço no primeiro dia é excluída, não tratada como zero; (g) cada linha traz product_id, imagem e link; (h) a função não altera os dados de entrada e dá o mesmo resultado duas vezes.
4. Implemente o mínimo para os testes passarem, sem valores fixos de produto e sem padrões de URL inventados.
5. Conferência com dados reais, somente leitura da silver e do gold locais (use apenas data_local/silver; não leia as pastas silver_t08_*): mostre as 10 cartas de maior e as 10 de menor variação em reais com os três efeitos, quantas cartas havia antes e depois do filtro de US$ 1 e quantas Code Cards foram excluídas, e confira por conta própria que a soma dos efeitos fecha com a variação. Não compare com valores esperados que eu não informei: mostre o que sair e diga o que parece estranho.
6. Diga o comando exato para eu abrir a tela localmente e fazer a captura de tela que a T-20 pede; não deixe servidor rodando. A captura é minha.
7. Rode a suíte completa de projeto_final.

[A] Ajustes
Crie somente arquivos novos em dashboard/, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Não altere arquivos existentes de src/, testes existentes nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver e o gold locais. Não leia nem imprima .env. Não rode pip install; se a tecnologia declarada não estiver instalada, diga e pare. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-10 a RF-12, nos ADRs ou no AGENTS.md é pergunta aberta, não decisão sua; números sem origem levam "hipótese, validação pendente". Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando: (i) remover a exclusão de Code Card; (ii) trocar "> 1" por ">= 1" no filtro de US$ 1; (iii) ordenar de forma crescente; (iv) no alternador US$ usar os valores em reais. Se alguma mutação não fizer o teste falhar, pare e mostre. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com estas decisões minhas e ajustes: (1) Dependência (decisão do aluno): o Streamlit 1.67.0 já está no requirements-gold.txt, cujo comentário diz "Camada gold e dashboard", e já está instalado por mim; não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só em dashboard/app.py; common.py e p1.py não podem importá-lo, para os testes rodarem sem Streamlit. (2) Fonte de dados (decisão do aluno, hipótese, validação pendente): nesta tarefa o dashboard lê somente data_local/silver (raiz como parâmetro com esse padrão; nunca as pastas silver_t08_*) e monta o fato do gold em memória com as funções existentes de src/gold.py; diga qual função usa. Não crie persistência do gold. A fonte em produção fica para a T-27. (3) Alternador US$ (decisão do aluno, hipótese, validação pendente): em US$ a variação da carta é preço final menos preço inicial em dólar; o efeito do câmbio e o cruzado não se aplicam e aparecem como None (não zero), com rótulo "não se aplica"; o ranking em US$ ordena pela variação em dólar. Em R$ vale a decomposição de src/decomposicao.py sem alteração. (4) Tamanho do ranking (hipótese, validação pendente, sem origem na spec): a tela mostra as 10 maiores altas e as 10 maiores quedas; o 10 é parâmetro da função, não valor fixo no código. (5) O critério de Code Card deve reaproveitar a definição de src/concentracao_valor.py (ou de classificar em src/silver.py), sem reimplementar; diga qual. (6) Mostre, antes de implementar, se decompor_variacao exclui Code Card por conta própria; a exclusão do dashboard não pode depender disso. (7) Valide dashboard/app.py ao menos com python -m py_compile. (8) Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Esta mensagem não autoriza leitura nem gravação no bucket. Crie somente arquivos novos em dashboard/, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Sem git commit nem git push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-11-24, entre 22h10 e 22h20 (Brasília); início aproximado
- **Agente e modelo:** GitHub Copilot, Fusion.
- **Arquivos alterados:** nenhum.
- **Confirmação do plano:** o aluno confirmou o plano com as decisões acima (texto em "Respostas do aluno ao Copilot").
- **Resultado:** a execução não ocorreu: o Copilot respondeu com erro de cota (200/200 créditos, renovação em 30/11/2026, uso adicional desativado) e nenhum arquivo foi criado. O mesmo pedido foi reenviado, consolidado, ao Codex (Prompt 41).

Prompt 41 (T-20): dashboard da pergunta 1 (Codex)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-20 (specs/tasks.md), o dashboard da pergunta 1. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-10, RF-11, RF-12 e RNF-01; objetivo OBJ-01. Regras do projeto que valem aqui: Code Card fica fora das perguntas 1, 3 e 4; filtros de preço mínimo são em dólar; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado. Código existente, só leitura: src/decomposicao.py (T-12), src/gold.py, src/fx_asof.py, src/concentracao_valor.py e src/silver.py.

[R] Pedido
Primeira tela do dashboard: pergunta 1, ranking das cartas por variação de valor em reais, com a decomposição em efeito da carta, efeito do câmbio e efeito cruzado, alternador R$/US$, e para cada carta o product_id, a imagem e o link do produto no TCGplayer. Só entram cartas com preço acima de US$ 1 no primeiro dia; Code Card é excluída. Esta tarefa cria também a base comum que as telas das T-21 a T-26 vão reaproveitar (carregamento dos dados, alternador de moeda, imagem e link), sem implementar essas telas.
Decisões do aluno, já tomadas (não as reinterprete):
- Dependência: Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só em dashboard/app.py; dashboard/common.py e dashboard/p1.py não podem importá-lo, para os testes rodarem sem Streamlit.
- Fonte de dados (hipótese, validação pendente): o dashboard lê somente data_local/silver (raiz como parâmetro com esse padrão; nunca as pastas data_local/silver_t08_a_retry e data_local/silver_t08_b_retry, que são cópias de teste e duplicariam linhas) e monta o fato do gold em memória com as funções existentes de src/gold.py. Não crie persistência do gold. A fonte em produção fica para a T-27.
- Alternador US$ (hipótese, validação pendente): em US$ a variação da carta é preço final menos preço inicial em dólar; o efeito do câmbio e o cruzado não se aplicam e aparecem como None (não zero), com rótulo "não se aplica"; o ranking em US$ ordena pela variação em dólar. Em R$ vale a decomposição de src/decomposicao.py, sem alteração.
- Tamanho do ranking (hipótese, validação pendente, sem origem na spec): a tela mostra as 10 maiores altas e as 10 maiores quedas; o 10 é parâmetro da função, não valor fixo no código.
- Code Card: o critério deve reaproveitar a definição de src/concentracao_valor.py (ou de classificar em src/silver.py), sem reimplementar; diga qual.
Um agente anterior leu o código e relatou o que segue; confirme você mesmo antes de usar, citando arquivo e linha: (a) a silver de produto traz image_url e url (src/silver.py perto das linhas 304 a 323) e não há diretório local de gold; (b) src/decomposicao.py expõe decompor_variacao(...), com os campos r_brl, efeito_carta, efeito_cambio e efeito_cruzado, e filtra preco_inicio <= limite_usd (limite_usd=1.0), o que exclui exatamente US$ 1,00; (c) specs/plan.md declara Streamlit.

Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, specs/plan.md, RF-10, RF-11, RF-12, RNF-01 e OBJ-01, a tarefa T-20 em specs/tasks.md, src/decomposicao.py, tests/test_decomposition.py, src/gold.py, src/concentracao_valor.py, src/silver.py e o conteúdo de dashboard/. Responda, citando arquivo e linha: (a) os pontos (a) a (c) acima confirmados ou corrigidos; (b) qual função de src/gold.py monta o fato a partir da silver e com que entrada; (c) se decompor_variacao exclui Code Card por conta própria (a exclusão do dashboard não pode depender disso); (d) o que RF-11 e RF-12 dizem sobre o alternador, o período (primeiro ao último dia disponível) e o tamanho do ranking; (e) conflitos ou lacunas entre RF-10 a RF-12, a T-20 e o código. Não resolva conflitos: liste como pergunta aberta.
2. Proponha a estrutura de arquivos dentro de dashboard/ (nada novo em src/ sem requisito que o justifique): funções puras de preparação de dados, testáveis sem servidor, separadas da camada de exibição. Sugestão a avaliar: dashboard/__init__.py, common.py (carregar silver, alternador, metadados de produto), p1.py (ranking, decomposição, filtros e Code Card) e app.py (Streamlit); assinaturas das funções.
3. Escreva primeiro tests/test_dashboard_q1.py, sem rede, sem bucket e sem subir servidor, e mostre a falha antes do código. Cada teste precisa falhar se a regra for removida, com fixtures que discriminem: (a) ranking em ordem decrescente de variação em reais, empate pelo menor product_id; (b) a soma dos três efeitos é igual à variação total de cada carta; (c) o alternador US$ conforme a decisão acima, com None e não zero nos efeitos que não se aplicam; (d) filtro de preço acima de US$ 1 no primeiro dia: exatamente US$ 1,00 fica fora, 1,01 entra; (e) Code Card é excluída e uma Code Card com a maior variação não aparece; (f) carta sem preço no primeiro dia é excluída, não tratada como zero; (g) cada linha traz product_id, imagem e link; (h) o tamanho do ranking (10) é parâmetro; (i) a função não altera os dados de entrada e dá o mesmo resultado duas vezes.
4. Implemente o mínimo para os testes passarem, sem valores fixos de produto e sem padrões de URL inventados.
5. Conferência com dados reais, somente leitura de data_local/silver: mostre os caminhos lidos, as 10 cartas de maior e as 10 de menor variação em reais com os três efeitos, quantas cartas havia antes e depois do filtro de US$ 1, quantas Code Cards foram excluídas, e confira por conta própria que a soma dos efeitos fecha com a variação. Não compare com valores esperados que eu não informei: mostre o que sair e diga o que parece estranho.
6. Valide dashboard/app.py com python -m py_compile e diga o comando exato para eu abrir a tela localmente (python -m streamlit run dashboard/app.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela que a T-20 pede é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 233 testes passando).

[A] Ajustes
Crie somente arquivos novos em dashboard/, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Não altere arquivos existentes de src/, testes existentes, requirements nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-10 a RF-12, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta, não decisão sua. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) remover a exclusão de Code Card; (ii) trocar "> 1" por ">= 1" no filtro de US$ 1; (iii) ordenar de forma crescente; (iv) no alternador US$ usar os valores em reais. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Confirmação do plano: "Confirmado, com estas decisões minhas e ajustes: (1) Fato em memória (decisão do aluno, hipótese, validação pendente): a hipótese de montar o fato com src/gold.py não se confirma. O dashboard lê a silver local com leitura própria em dashboard/common.py (duckdb, somente leitura de data_local/silver; sem importar função privada como _ler_silver e sem usar src.gold.build, que grava), converte os preços com src.fx_asof.converter_precos e calcula com src.decomposicao.decompor_variacao, ambas públicas e sem alteração. Confirme, citando arquivo e linha, que são públicas e mostre a entrada e a saída de cada uma. carregar_silver deve devolver também o câmbio. Se converter_precos não puder ser chamada assim, pare e pergunte. (2) Code Card: sem função pública, é permitida uma constante em dashboard/common.py (RARIDADE_CODE_CARD = "Code Card") com comentário apontando silver.py:125, concentracao_valor.py:104 e decomposicao.py:52; a exclusão fica explícita no preparo do dashboard e as Code Cards excluídas são contadas. Como decompor_variacao já exclui Code Card, na mutação (i) remova a exclusão em todos os pontos da cópia temporária (o preparo do dashboard e a cópia de decomposicao.py) e diga no relatório que existe essa defesa em duas camadas. (3) Grão (decisão do aluno, a partir do RF-11): uma linha por (product_id, acabamento), com variação em R$ e variação percentual; o ranking ordena por variação em R$ decrescente, empate por product_id e depois por acabamento; mostre as 10 maiores altas e as 10 maiores quedas (parâmetro, hipótese, validação pendente). (4) Em US$ (hipótese, validação pendente): variação em dólar é preço final menos preço inicial, a percentual é essa variação sobre o preço inicial em dólar, e os efeitos de câmbio e cruzado são None com rótulo "não se aplica". (5) A saída de preparar_ranking_p1 traz as datas inicial e final e as contagens de exclusão por motivo (filtro de US$ 1, preço inicial nulo, preço final nulo, Code Card); nunca substitua preço ausente por preço de outra data. (6) As perguntas abertas serão registradas por mim em ADR depois; não altere ADR. (7) Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Esta mensagem não autoriza leitura nem gravação no bucket. Crie somente arquivos novos em dashboard/, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Sem git commit nem git push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-11-25, entre 00h10 e 00h20 (Brasília); início aproximado
- **Agente e modelo:** Codex, GPT-6-Luna default.
- **Arquivos criados:** `dashboard/__init__.py`, `dashboard/common.py`, `dashboard/p1.py`, `dashboard/app.py`, `tests/test_dashboard_q1.py` e `docs/evidencias/T-20_dashboard_q1.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões próprias; a principal corrigiu o plano do agente, que supunha montar o fato em memória com `src.gold.build` (isso grava e não serve): o dashboard lê a silver local com leitura própria em duckdb, converte com `src.fx_asof.converter_precos` e calcula com `src.decomposicao.decompor_variacao`.
- **Resultado:** o Codex entregou 9 testes e a suíte com 242 passando, `app.py` compilando e conferência real (60 comparações elegíveis acima de US$ 1, 10 Code Cards excluídas, soma dos efeitos fechando, efeito do câmbio de 8,63% igual para todas as cartas). A execução parou no limite de uso do Codex. O agente revisor acrescentou à evidência, com um script e sem novo prompt, dois testes (ordenação em US$ pela variação em dólar e preço final nulo excluído e contado) e as mutações que os derrubam, levando a suíte a 244. As capturas de tela (R$ e US$) são do aluno. As decisões de fonte dos dados, semântica do alternador US$ e tamanho 10 do ranking seguem como hipótese, validação pendente.


Prompt 42 (T-20): correção da ordenação do ranking da P1 (opencode, Gemini 3.5 Flash Lite, não confirmado)

[C] Personagem
Você é o engenheiro que corrige um desvio da T-20 (specs/tasks.md), o dashboard da pergunta 1, em relação à spec. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-10, RF-11 e RNF-01; objetivo OBJ-01. Regras do projeto que valem aqui: Code Card fica fora das perguntas 1, 3 e 4; filtros de preço mínimo são em dólar; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado.

[R] Pedido
O RF-10 e o RF-11 (1) da specs/spec.md pedem variação PERCENTUAL em reais por carta e acabamento, com a decomposição. O dashboard entregue ordena o ranking pela variação ABSOLUTA (dashboard/p1.py, chaves de ordenação por volta das linhas 139 e 143: variacao_usd e variacao_brl). Decisão do aluno: o ranking passa a ordenar pela variação PERCENTUAL (chave variacao_percentual, que já existe: em R$ é r_brl, em US$ é o percentual em dólar), maiores altas em ordem decrescente e maiores quedas em ordem crescente (a mais negativa primeiro), empate por product_id e depois por acabamento. O alternador, a decomposição, os filtros (acima de US$ 1 no primeiro dia, estritamente; Code Card fora) e o tamanho do ranking (parâmetro, 10) NÃO mudam. A tela continua mostrando também a variação absoluta, sem usá-la para ordenar.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, RF-10 e RF-11 em specs/spec.md, dashboard/p1.py, dashboard/app.py, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Diga, citando linha, onde o ranking é ordenado hoje e quais testes existentes assumem ordenação absoluta (liste um a um e diga o que cada um passa a provar).
2. Escreva ou ajuste primeiro os testes e mostre a falha antes do código: (a) ranking em R$ pelo percentual, com fixture em que a ordem absoluta e a percentual DIFEREM (carta barata com variação percentual grande e carta cara com variação absoluta grande); (b) o mesmo em US$; (c) empate de percentual desempata por product_id e depois por acabamento; (d) maiores quedas começam pela mais negativa em percentual; (e) os testes existentes que dependem de ordem absoluta são atualizados, sem enfraquecer nenhum. Cada teste precisa falhar se a regra for removida.
3. Altere o mínimo em dashboard/p1.py. Não altere src/, requirements nem specs/tasks.md.
4. Mutações em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando: (i) voltar a ordenar por variação absoluta em R$; (ii) voltar a ordenar por variação absoluta em US$; (iii) ordenar as quedas de forma decrescente. Se alguma mutação não fizer um teste falhar, pare e mostre.
5. Conferência real somente leitura de data_local/silver (nunca silver_t08_*): mostre as 10 maiores altas e as 10 maiores quedas por percentual em R$ e em US$, o que mudou em relação ao ranking absoluto anterior (quantas das 20 cartas saíram) e confira a soma dos efeitos. Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile dashboard/app.py e a suíte completa (baseline atual: 244 testes passando).

[A] Ajustes
Altere somente dashboard/p1.py e tests/test_dashboard_q1.py. Em docs/evidencias/T-20_dashboard_q1.txt SOMENTE ACRESCENTE com tee -a uma seção "Correção após revisão (25/11/2026)" dizendo que o ranking entregue ordenava por variação absoluta e que a spec pede variação percentual; depois, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte. Esta mensagem não autoriza leitura nem gravação no bucket. Não leia nem imprima .env. Não rode pip install. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-10, RF-11, nos ADRs, no AGENTS.md ou nesta mensagem é pergunta aberta. Não afirme falha que você não mostrou. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao opencode:
1. Cobrança do plano (o plano não foi confirmado): "Não confirmo ainda. O plano repete o pedido em vez de responder ao passo 1. Ainda em modo somente leitura, leia os arquivos e responda, citando arquivo e linha: (1) em qual linha de dashboard/p1.py o ranking é ordenado hoje e qual é o trecho exato; (2) liste, um a um, os testes existentes em tests/test_dashboard_q1.py que assumem ordenação absoluta (nome do teste e o que ele verifica hoje) e diga o que cada um passa a provar após a correção; (3) para cada teste novo ou ajustado (a) a (e), dê o nome e os valores do fixture; para (a), uma carta barata com variação percentual grande contra uma carta cara com variação absoluta grande (por exemplo, 10 para 15 contra 100 para 120, ambos acima de US$ 1), de modo que a ordem absoluta e a percentual sejam diferentes; faça o mesmo para as quedas (por exemplo, 10 para 5 contra 100 para 80) e para US$; (4) confirme que os testes novos serão rodados e mostrados falhando ANTES de qualquer alteração em dashboard/p1.py; (5) diga qual chave de dashboard/p1.py guarda a variação percentual em R$ e qual em US$ (linhas). Não edite nada e não rode nada além de leitura. Ao terminar, pare e espere a minha confirmação."

**Data:** 2026-11-25, entre 23h42 e 23h51 (Brasília); início aproximado
- **Agente e modelo:** opencode, Gemini 3.5 Flash Lite (modelo mostrado no rodapé do opencode; o aluno havia selecionado o Gemini 3.6 Flash).
- **Arquivos alterados:** nenhum.
- **Confirmação do plano:** não houve; o aluno cobrou a leitura dos arquivos (texto em "Respostas do aluno ao opencode").
- **Resultado:** o primeiro plano repetiu o pedido sem citar o que leu. A resposta seguinte citou trechos de código, testes e chaves que não existem em dashboard/p1.py nem em tests/test_dashboard_q1.py (inclusive uma ordenação com .get(..., 0.0), que trataria ausente como zero), com contexto de 12,1K (1%) no rodapé. O revisor rejeitou o plano, nada foi confirmado e nenhum arquivo foi alterado. O mesmo pedido foi reenviado a outro modelo (Prompt 43).

Prompt 43 (T-20): correção da ordenação do ranking da P1 (opencode, DeepSeek V4.1 Flash Free)

[C] Personagem
Você é o engenheiro que corrige um desvio da T-20 (specs/tasks.md), o dashboard da pergunta 1, em relação à spec. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-10, RF-11 e RNF-01; objetivo OBJ-01. Regras do projeto que valem aqui: Code Card fica fora das perguntas 1, 3 e 4; filtros de preço mínimo são em dólar; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado.

[R] Pedido
O RF-10 e o RF-11 (1) da specs/spec.md pedem variação PERCENTUAL em reais por carta e acabamento, com a decomposição. O dashboard entregue ordena o ranking pela variação ABSOLUTA (dashboard/p1.py, chaves de ordenação por volta das linhas 139 e 143: variacao_usd e variacao_brl). Decisão do aluno: o ranking passa a ordenar pela variação PERCENTUAL (chave variacao_percentual, que já existe: em R$ é r_brl, em US$ é o percentual em dólar), maiores altas em ordem decrescente e maiores quedas em ordem crescente (a mais negativa primeiro), empate por product_id e depois por acabamento. O alternador, a decomposição, os filtros (acima de US$ 1 no primeiro dia, estritamente; Code Card fora) e o tamanho do ranking (parâmetro, 10) NÃO mudam. A tela continua mostrando também a variação absoluta, sem usá-la para ordenar.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, RF-10 e RF-11 em specs/spec.md, dashboard/p1.py, dashboard/app.py, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt. Diga, citando linha, onde o ranking é ordenado hoje e quais testes existentes assumem ordenação absoluta (liste um a um e diga o que cada um passa a provar).
2. Escreva ou ajuste primeiro os testes e mostre a falha antes do código: (a) ranking em R$ pelo percentual, com fixture em que a ordem absoluta e a percentual DIFEREM (carta barata com variação percentual grande e carta cara com variação absoluta grande); (b) o mesmo em US$; (c) empate de percentual desempata por product_id e depois por acabamento; (d) maiores quedas começam pela mais negativa em percentual; (e) os testes existentes que dependem de ordem absoluta são atualizados, sem enfraquecer nenhum. Cada teste precisa falhar se a regra for removida.
3. Altere o mínimo em dashboard/p1.py. Não altere src/, requirements nem specs/tasks.md.
4. Mutações em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando: (i) voltar a ordenar por variação absoluta em R$; (ii) voltar a ordenar por variação absoluta em US$; (iii) ordenar as quedas de forma decrescente. Se alguma mutação não fizer um teste falhar, pare e mostre.
5. Conferência real somente leitura de data_local/silver (nunca silver_t08_*): mostre as 10 maiores altas e as 10 maiores quedas por percentual em R$ e em US$, o que mudou em relação ao ranking absoluto anterior (quantas das 20 cartas saíram) e confira a soma dos efeitos. Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile dashboard/app.py e a suíte completa (baseline atual: 244 testes passando).

[A] Ajustes
Altere somente dashboard/p1.py e tests/test_dashboard_q1.py. Em docs/evidencias/T-20_dashboard_q1.txt SOMENTE ACRESCENTE com tee -a uma seção "Correção após revisão (25/11/2026)" dizendo que o ranking entregue ordenava por variação absoluta e que a spec pede variação percentual; depois, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte. Esta mensagem não autoriza leitura nem gravação no bucket. Não leia nem imprima .env. Não rode pip install. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-10, RF-11, nos ADRs, no AGENTS.md ou nesta mensagem é pergunta aberta. Não afirme falha que você não mostrou. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao opencode:
1. Confirmação do plano: "Confirmado, com estes ajustes: (1) Não altere docs/adr/ADR-012 nem nenhum arquivo além de dashboard/p1.py, tests/test_dashboard_q1.py e docs/evidencias/T-20_dashboard_q1.txt (esta só com tee -a). (2) Faça a quarta mutação, do desempate: em cópia temporária fora do repositório, com baseline do mesmo teste passando, remova o desempate nas duas camadas (as chaves explícitas de product_id e acabamento no sorted e a ordenação de pares na linha 71). O fixture do teste de empate deve entregar as linhas de entrada em ordem diferente da esperada. Se a mutação não fizer o teste falhar, pare e mostre. (3) Empate por igualdade exata de float, sem tolerância; se o fixture do teste (c) não empatar exatamente por erro de ponto flutuante, pare e mostre, sem criar tolerância. (4) Na conferência real, reporte os três recortes (altas, quedas e as 20 cartas únicas) por moeda. (5) Mantenha os nomes dos testes atuais. (6) Em p1.py, além das chaves de ordenação, pode atualizar a docstring da linha 27 para dizer variação percentual e acrescentar um comentário curto; nada mais. Use indexação direta, nunca .get com padrão 0 ou outro jeito de tratar ausente como zero. (7) Na evidência, o título é "== Correção após revisão (25/11/2026) ==", e diga que a execução foi em 26/11/2026. Mostre a falha antes do código, os testes depois (14 esperados), as quatro mutações com baseline, a conferência real e a suíte completa (247 esperados; se mudar, explique). (8) Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem leitura nem gravação no bucket, sem ler .env, sem pip install, sem git commit nem git push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-11-25 e 26: prompt entre 23h57 e 00h06, confirmação e execução entre 00h07 e 00h17 (Brasília); início aproximado
- **Agente e modelo:** opencode, DeepSeek V4.1 Flash Free.
- **Arquivos alterados:** `dashboard/p1.py`, `tests/test_dashboard_q1.py` e `docs/evidencias/T-20_dashboard_q1.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com oito ajustes (texto em "Respostas do aluno ao opencode"), entre eles a quarta mutação, do desempate nas duas camadas.
- **Resultado:** o plano citou linhas e testes reais e foi confirmado. O agente mostrou 6 testes falhando antes do código, 14 passando depois, quatro mutações com baseline, a conferência real (60 comparações, soma dos efeitos fechando em 2,6e-16) e a suíte com 247 passando. O revisor conferiu o diff de código e testes, recalculou à mão duas linhas da conferência e conferiu as capturas, que são do aluno. Consequência registrada: três cartas baratas perto de US$ 1 entram nas maiores altas por percentual. Commits do aluno: fix(T-20) 6491673 e docs(T-20) 30f1249.

Prompt 44 (T-39): coleta de madrugada atribui o dia anterior (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que altera o coletor para a T-39 (nova tarefa, proposta do revisor, aprovada pelo aluno em 01/12/2026). Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-01 a RF-04 e RF-15 em specs/spec.md (confira os números lendo o arquivo) e RNF de idempotência e imutabilidade do bruto. Regras que valem aqui: o bruto é imutável; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado; hipótese é marcada como hipótese; nunca usar --forcar na série real.

[R] Pedido
Problema observado (fatos, 01/12/2026): o GitHub Actions executa os agendamentos 21h30, 22h30, 23h30 e 01h30 UTC (18h30 a 22h30 de Brasília) com 4 a 7 horas de atraso. Os runs caem depois da meia-noite de Brasília e o coletor grava na chave data= da data de Brasília do momento da execução, então o dia anterior fica sem preço. Dias sem preço: 23, 24, 26, 27 e 30/11. Hoje o coletor ignora preços antes das 18h de Brasília ("TCGCSV atualiza ~17h BRT") e collect não aceita data.
Hipótese a validar, NÃO tratar como fato: o TCGCSV publica uma vez por dia por volta das 17h de Brasília, então uma execução de madrugada ainda enxerga o mesmo preço publicado na tarde/noite do dia anterior e poderia gravá-lo em data=<dia anterior>.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, specs/spec.md (RF de coleta e lacunas), os ADRs existentes sobre coleta e relógio, src/collector.py (e os módulos que ele usa), .github/workflows/coleta-diaria.yml, tests/ do coletor e docs/evidencias/T-28_lacunas_coleta.txt. Diga, citando arquivo e linha, onde a data de Brasília é decidida, onde está a regra das 18h e onde a PTAX e o CDI escolhem a data.
2. Proponha a regra, em duas alternativas com prós e contras, e recomende uma: (A) janela curta, execuções de 00h00 até 05h59 de Brasília contam como o dia anterior para preço, PTAX e CDI; (B) janela até 16h59, protegida por uma verificação de que o conteúdo de prices.json é mesmo de depois da última publicação (por exemplo o arquivo público last-updated.txt do TCGCSV). Diga qual evidência prova a hipótese. Você pode fazer UMA leitura pública (GET) do last-updated.txt do TCGCSV e mostrar a saída; nenhuma outra chamada de rede e nenhuma leitura do bucket.
3. Regras que a proposta deve preservar: dia já existente continua "ja existia" e nunca é sobrescrito; execução entre a janela e as 18h continua ignorada; se a verificação não puder ser feita, a execução ignora o preço e registra o motivo, sem gravar dado possivelmente errado; a PTAX do dia anterior só é gravada se o boletim existir.
4. Testes primeiro, com relógio injetado (sem depender da hora real), mostrando a falha antes do código: 00h30 vira o dia anterior; 05h59 vira o dia anterior; 06h00 ignora (se for a alternativa A); 12h00 ignora; 18h00 grava o próprio dia; 23h59 grava o próprio dia; dia anterior já existente dá "ja existia" sem sobrescrever; PTAX sem boletim fica ausente; CDI usa a data do dia anterior. Cada teste precisa falhar se a regra for removida.
5. Altere o mínimo em src/collector.py e, se necessário, o módulo de relógio que ele já usa. Não altere o workflow nem o silver nesta tarefa; se o workflow precisar mudar, diga o que e por quê, como pergunta aberta.
6. Mutações em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando: (i) remover a regra da madrugada; (ii) deslocar o limite da janela em uma hora; (iii) permitir sobrescrita de dia existente. Se alguma mutação não fizer um teste falhar, pare e mostre.
7. Simulação sem bucket: rode a nova regra com relógio fixo nas horas reais dos runs de 23/11 a 30/11 que sabemos (por exemplo 27/11 00h43, 28/11 00h26, 30/11 00h37, 30/11 07h26) e mostre qual data= cada um gravaria. Mostre também o efeito esperado sobre os 5 dias sem preço, dizendo que dias passados NÃO são recuperados por esta mudança.
8. py_compile e a suíte completa (baseline: a atual, 247 testes passando; confirme o número).

[A] Ajustes
Altere somente src/collector.py (e o módulo de relógio, se existir) e os testes do coletor. Crie docs/adr/ADR-013-coleta-de-madrugada.md SOMENTE com o texto proposto no plano e depois da minha confirmação; o status fica "proposto, aguardando confirmação do aluno". Em docs/evidencias/T-39_coleta_madrugada.txt escreva só com tee -a: falha antes, testes depois, mutações com baseline, simulação e suíte. Não altere requirements, specs/spec.md nem specs/tasks.md (a linha da T-39 será inserida pelo aluno). Não leia nem imprima .env. Não rode pip install. Esta mensagem NÃO autoriza leitura nem gravação no bucket nem disparo de workflow. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit, ADR em outro e evidência em outro. Não crie requisito novo: o que não estiver na spec, nos ADRs, no AGENTS.md ou nesta mensagem é pergunta aberta. Não afirme falha que você não mostrou. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos citando arquivo, linha e nome do teste; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, as mutações com baseline, a simulação e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas (incluindo mudanças necessárias no workflow) e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com ajustes. Política: alternativa A (00h00 a 05h59 de Brasília contam como o dia anterior), com hipótese, validação pendente, no ADR-013. Respostas às perguntas abertas: (1) a salvaguarda "se a verificação não puder ser feita, ignorar preço" vale só para a B; não implemente a B. (2) Na madrugada, products.json e prices.json usam a mesma data-alvo anterior; nunca misture datas na mesma execução. (3) Entre 06h00 e 17h59 mantenha exatamente o comportamento atual: só ignora as chamadas de preço e continua processando PTAX e CDI com a data corrente; não interrompa a coleta toda. (4) --forcar continua exceção apenas para testes, não muda, e nunca na série real. Ajustes ao plano: (a) acrescente os testes: 00h00 exato vira o dia anterior; products.json grava na data-alvo anterior junto com prices.json; de 06h00 a 17h59 o comportamento atual é preservado (preço ignorado, PTAX e CDI com a data corrente); (b) acrescente uma mutação: products.json com data diferente da de prices.json; (c) na simulação, mostre também 23h59 e 18h00 e os horários 00h26 e 00h37; (d) no ADR-013 registre a alternativa B como rejeitada por falta de fonte de verificação (o last-updated.txt consultado retornou 404 no caminho tentado) e que ADR-008, citado pelo workflow, não existe em docs/adr/, como observação, sem criá-lo. Não altere o workflow. Pode executar na ordem: testes com a falha antes, código, mutações com baseline, simulação, py_compile e suíte. Esta mensagem não autoriza bucket nem disparo de workflow."

**Data:** 2026-12-01, prompt às 17h24 e confirmação e execução às 17h31 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/collector.py`, `tests/test_collector.py`, `docs/adr/ADR-013-coleta-de-madrugada.md` e `docs/evidencias/T-39_coleta_madrugada.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou a alternativa A com ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano citou arquivos e linhas reais, fez a única GET permitida (HTTP 404 no caminho tentado do last-updated.txt) e não declarou a hipótese como fato. O agente mostrou 6 testes falhando antes do código, os testes passando depois, quatro mutações com baseline, a simulação com os horários reais e a suíte com 257 passando. O revisor conferiu o diff e corrigiu no ADR-013 a frase sobre o período dos atrasos (22/11 a 01/12/2026). A regra não recupera dias passados (23, 24, 26, 27 e 30/11 seguem como lacuna). Commits do aluno: feat(T-39) a4c2b83, docs(T-39) 6dfdf57 e 1b6f789.

Prompt 45 (T-22): dashboard da pergunta 4 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-22 (specs/tasks.md), o dashboard da pergunta 4. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11 (item 4), RF-12 e RNF-01; objetivo OBJ-04; depende da T-15. Regras do projeto que valem aqui: Code Card fica fora das perguntas 1, 3 e 4; a pergunta 4 NÃO tem filtro de preço mínimo; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado. Código existente, só leitura: src/concentracao_valor.py (T-15) e seu teste, src/fx_asof.py, src/decomposicao.py, dashboard/common.py, dashboard/p1.py e dashboard/app.py (T-20, o modelo a seguir) e docs/adr/ADR-012-dashboard-da-pergunta-1.md.

[R] Pedido
Segunda tela do dashboard: pergunta 4. Mostrar a participação de cada raridade no valor total no último dia disponível e o número de cartas que somam 80% do valor, sem filtro de preço, com alternador R$/US$, e, para as cartas que a tela listar, product_id, imagem e link do produto no TCGplayer. Code Card é excluída (e contada). Reaproveite a base criada na T-20 (dashboard/common.py) e a lógica da T-15 (src/concentracao_valor.py); NÃO reimplemente a regra dos 80% nem a participação se a T-15 já a define: chame a função existente e diga qual.
Decisões do aluno, já tomadas (não as reinterprete):
- Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo.
- Fonte de dados (hipótese, validação pendente): lê somente data_local/silver (raiz como parâmetro; nunca data_local/silver_t08_*), com carregar_silver de dashboard/common.py, converte com src.fx_asof.converter_precos. Não use src.gold.build (grava). A fonte em produção fica para a T-27.
- Estrutura (hipótese, validação pendente): funções puras em dashboard/p4.py e tela em dashboard/app_p4.py, um arquivo de tela por pergunta por enquanto; unificar em um app só fica para outra tarefa. Não altere dashboard/app.py nem dashboard/common.py; se faltar algo em common.py, pare e pergunte.
- Code Card: use a constante RARIDADE_CODE_CARD de dashboard/common.py; a exclusão fica explícita no preparo e as excluídas são contadas.
- Nada de valores fixos de produto, de raridade nem padrões de URL inventados.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a tarefa T-22, RF-11 (item 4), RF-12, RNF-01 e OBJ-04 em specs/, src/concentracao_valor.py e o teste da T-15 (descubra o nome), dashboard/common.py, dashboard/p1.py, dashboard/app.py e o ADR-012. Responda citando arquivo e linha: (a) qual função de src/concentracao_valor.py calcula a participação por raridade e o número de cartas que somam 80%, com entrada e saída, como ela define "somam 80%" (>= ou >), como trata preço nulo, carta sem raridade e Code Card; (b) o que dashboard/common.py já oferece e o que p1.py faz que p4.py pode copiar como padrão (sem importar nada privado); (c) o que RF-11 e RF-12 dizem sobre o último dia, o alternador (o que muda de R$ para US$) e o que a tela deve exibir; (d) conflitos ou lacunas entre RF-11, RF-12, a T-22 e o código, como: quais cartas listar (a spec fala em "número de cartas", a T-22 pede product_id, imagem e link), como tratar carta sem preço no último dia, carta sem raridade, e a unidade da participação em US$. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas: dashboard/p4.py (funções puras, testáveis sem servidor), dashboard/app_p4.py (Streamlit); o que é comum e o que é só da pergunta 4.
3. Escreva primeiro tests/test_dashboard_q4.py, sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures que discriminem: (a) a participação por raridade soma 100% (tolerância declarada) e cada raridade tem o valor esperado; (b) o número de cartas que somam 80%, com uma fronteira em que a soma acumulada fica exatamente em 80% e outra logo abaixo, de acordo com a definição da T-15; (c) não há filtro de preço: uma carta abaixo de US$ 1 entra no total; (d) Code Card excluída e contada, e uma Code Card com o maior valor não aparece nem altera o total; (e) usa o último dia disponível, não o primeiro, com preços diferentes entre os dias; (f) carta sem preço no último dia não vira zero: tratamento conforme a T-15, contada; (g) o alternador muda a unidade e os valores (US$ usa preço em dólar, R$ usa market_price_brl); (h) cada carta listada traz product_id, imagem e link; (i) a função não altera as entradas e dá o mesmo resultado duas vezes.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o último dia, a participação por raridade em R$ e em US$, o número de cartas que somam 80%, quantas Code Cards foram excluídas, e confira por conta própria que a participação soma 100% e que o número de cartas confere com a saída direta de src/concentracao_valor.py. Compare com docs/evidencias da T-15 se existir (só leitura). Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile em dashboard/app_p4.py e o comando exato para abrir a tela (python -m streamlit run dashboard/app_p4.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 257 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: dashboard/p4.py, dashboard/app_p4.py, tests/test_dashboard_q4.py e docs/evidencias/T-22_dashboard_q4.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-11, RF-12, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) remover a exclusão de Code Card em todos os pontos; (ii) trocar a fronteira dos 80% (>= por >, ou o inverso, conforme a T-15); (iii) usar o primeiro dia no lugar do último; (iv) no alternador US$ usar os valores em reais; (v) acrescentar um filtro de preço mínimo. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com ajustes. (1) Formato: a função pura devolve a participação como fração (ex.: 0,42), sem formatar; só a tela formata como porcentagem com uma casa decimal em pt-BR (ex.: 42,0%). Os testes verificam a fração. (2) Lista de cartas: a tela lista as cartas que compõem os 80% (acabamentos_escolhidos da T-15), ordenadas por valor decrescente, com um parâmetro "máximo de linhas exibidas" (padrão 50, hipótese, validação pendente) e sempre mostra o total real de cartas que somam 80% e o total de cartas não-Code Card com preço válido no último dia; as cartas que não somam os 80% não são listadas. (3) Rótulo: o número que a T-15 conta é de acabamentos (produto e acabamento); a tela e a evidência dizem "cartas (produto e acabamento)" e o plano registra isso como pergunta aberta para ADR. (4) Imagem e link: use apenas campos que existam na dimensão; se um campo não existir ou vier nulo, a tela mostra "—" e a função devolve None; nunca monte URL por padrão nem preencha valor. Diga na conferência real quais colunas da dimensão você usou. (5) Code Card: conte e mostre as Code Cards da dimensão e, separadamente, quantas Code Cards tinham preço no último dia, se os dados permitirem; se não permitirem, pare e pergunte. (6) Acrescente o teste: carta sem raridade vira o grupo "sem raridade" e entra na soma de 100%. (7) Mantenha as mutações (i) a (v), com baseline do mesmo teste passando. (8) Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem leitura nem gravação no bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-01, prompt às 22h25 e confirmação às 22h28 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p4.py`, `dashboard/app_p4.py`, `tests/test_dashboard_q4.py` e `docs/evidencias/T-22_dashboard_q4.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano chamou `calcular_concentracao_valor` da T-15 em vez de reimplementar a regra, manteve a fronteira de 80% inclusiva e excluiu a Code Card de forma explícita. O agente mostrou os testes falhando antes, as cinco mutações com baseline, a conferência real em `data_local/silver` (último dia 2026-11-29; R$ 5.355,23 e US$ 966,23; participações somando 1,0; 21 itens somam 80% entre 252; Code Cards 10 na dimensão e 9 com preço) e a suíte com 267 passando. Depois da revisão, o revisor apontou que o rótulo "produto e acabamento" estava impreciso (Prompt 46). Capturas de tela do aluno.

Prompt 46 (T-22): correção do rótulo da contagem da pergunta 4 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que corrige um rótulo da T-22 (specs/tasks.md), a tela da pergunta 4. Leia AGENTS.md antes de tudo e siga-o. Regras do projeto: nulo não é zero; hipótese é marcada como hipótese; não crie requisito novo.

[R] Pedido
A tela dashboard/app_p4.py escreve "Cartas (produto e acabamento)" (linhas 163, 182 e 185) e a evidência docs/evidencias/T-22_dashboard_q4.txt usa CARTAS_PRODUTO_ACABAMENTO_QUE_SOMAM_80. Mas src/concentracao_valor.py (linhas 101 a 137) escolhe UM acabamento por produto, o de menor preço no último dia (min por valor, desempate pelo nome do acabamento), e a contagem é de produtos: 252 produtos, 21 somam 80%. O rótulo atual sugere contar combinações produto e acabamento, o que não é verdade. Mostre um plano em tópicos, sem editar nada, com:
1. Leia, sem alterar: AGENTS.md, src/concentracao_valor.py (linhas 95 a 140 e a docstring), dashboard/app_p4.py, dashboard/p4.py e o ADR ou a evidência da T-15 que expliquem por que se escolhe o acabamento de menor preço (se existir, cite arquivo e linha; se não existir, diga que é regra sem ADR, hipótese, validação pendente).
2. Proponha o texto novo para os rótulos da tela (contagem de produtos, e uma nota curta: "valor de cada produto = acabamento de menor preço no último dia, regra da T-15") e para a coluna acabamento da lista ("acabamento usado no valor"), sem mudar nenhum cálculo.
3. Diga se algum teste existente depende do texto antigo; se não depender, proponha um teste que garanta que a lista traz o acabamento escolhido pela T-15 (já coberto? diga qual).
4. Evidência: SOMENTE acrescentar com tee -a uma seção "== Correção do rótulo (01/12/2026) ==" explicando o equívoco e o texto novo; não reescreva a seção antiga.

[A] Ajustes
Altere somente dashboard/app_p4.py (texto) e, se for necessário, dashboard/p4.py (somente nomes de chaves de texto, sem mudar cálculo) e acrescente ao fim da evidência. Não altere src/, outros testes, requirements, ADRs nem specs/tasks.md. Esta mensagem não autoriza bucket. Não leia nem imprima .env. Sem pip install, sem git commit nem git push; proponha as mensagens de commit. A suíte deve continuar com 267 testes passando; mostre a saída real. Não afirme o que não mostrou. Mostre o plano e espere minha confirmação.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos alterados, o py_compile e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com ajustes. (1) Aplique os rótulos propostos nas três ocorrências de dashboard/app_p4.py e em qualquer outra que o grep encontre; ao final, mostre a saída de grep -n "produto e acabamento" dashboard/app_p4.py dashboard/p4.py, que deve ficar vazia. (2) Pode acrescentar o teste test_lista_p4_usa_acabamento_de_menor_preco_escolhido_pela_t15 em tests/test_dashboard_q4.py (arquivo novo da T-22, por isso dentro do escopo), com um produto de dois acabamentos de preços distintos e um empate de preço entre dois acabamentos, para provar a escolha pelo menor preço e o desempate pelo nome. Mostre a falha antes quando possível, o teste passando e uma mutação em cópia temporária fora do repositório (escolher o maior preço em vez do menor), com baseline do mesmo teste passando; se a mutação não fizer o teste falhar, pare e mostre. Não altere src/, dashboard/p4.py (salvo texto de chaves, se necessário), outros testes, requirements, ADRs nem specs/tasks.md. (3) Evidência: só acrescente com tee -a a seção "== Correção do rótulo (01/12/2026) ==", incluindo o teste novo, a mutação com baseline e a regra do menor preço marcada como hipótese, validação pendente (T-15, docs/evidencias/T-15_concentracao_valor.txt:156). (4) Rode py_compile de dashboard/app_p4.py e a suíte completa (esperado: 268 testes; se mudar, explique). Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Ao terminar, mostre a saída real, as perguntas abertas e pare."

**Data:** 2026-12-01, prompt às 22h38 e confirmação às 22h40 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/app_p4.py`, `tests/test_dashboard_q4.py` e `docs/evidencias/T-22_dashboard_q4.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano leu a T-15, não achou ADR para a regra do acabamento de menor preço e a manteve como hipótese, validação pendente. O agente trocou os rótulos para "produtos", acrescentou a nota da regra e o campo "Acabamento usado no valor", incluiu o teste novo com a mutação "escolher o maior preço" (baseline passou, mutada falhou) e a suíte terminou com 268 passando. O revisor conferiu o teste, os textos e a evidência. Commits do aluno: feat(T-22) 023882d e os de evidência e registro.

Prompt 47 (T-23): dashboard da pergunta 3 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-23 (specs/tasks.md), o dashboard da pergunta 3. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11 (item 3), RF-12 e RNF-01; objetivo OBJ-03; depende da T-14. Regras do projeto que valem aqui: Code Card fica fora das perguntas 1, 3 e 4; a pergunta 3 NÃO tem filtro de preço mínimo; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado; PTAX segue o critério ASOF já implementado em src/fx_asof.py. Código existente, só leitura: a função da T-14 (descubra o módulo e o teste), src/fx_asof.py, src/decomposicao.py, dashboard/common.py, dashboard/p1.py, dashboard/p4.py, dashboard/app.py, dashboard/app_p4.py (modelos a seguir), docs/adr/ADR-012-dashboard-da-pergunta-1.md e a evidência da T-14 em docs/evidencias.

[R] Pedido
Terceira tela do dashboard: pergunta 3. Mostrar os índices em base 100 das coleções e a PTAX também em base 100 no mesmo gráfico, sem filtro de preço, com alternador R$/US$, excluindo Code Card (e contando as excluídas), mostrando o período comum e a cobertura que a T-14 define. Reaproveite a base da T-20 e da T-22 (dashboard/common.py) e a lógica da T-14: NÃO reimplemente o índice, o período comum nem a cobertura se a T-14 já os define; chame a função existente e diga qual.
Decisões do aluno, já tomadas (não as reinterprete):
- Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo. Para o gráfico, use apenas o que o Streamlit instalado já oferece (por exemplo st.line_chart); se precisar de outra biblioteca, pare e pergunte.
- Fonte de dados (hipótese, validação pendente): lê somente data_local/silver (raiz como parâmetro; nunca data_local/silver_t08_*), com carregar_silver de dashboard/common.py, converte com src.fx_asof.converter_precos. Não use src.gold.build (grava). A fonte em produção fica para a T-27.
- Estrutura (hipótese, validação pendente): funções puras em dashboard/p3.py e tela em dashboard/app_p3.py. Não altere dashboard/app.py, dashboard/common.py nem arquivos da T-20 e da T-22; se faltar algo em common.py, pare e pergunte.
- Code Card: use a constante RARIDADE_CODE_CARD de dashboard/common.py; a exclusão fica explícita no preparo e as excluídas são contadas.
- Nada de valores fixos de produto, de raridade, de coleção nem padrões de URL inventados.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a tarefa T-23 e a T-14, RF-11 (item 3), RF-12, RNF-01 e OBJ-03 em specs/, o módulo da T-14 e seu teste, a evidência da T-14, dashboard/common.py, dashboard/p4.py e dashboard/app_p4.py. Responda citando arquivo e linha: (a) qual função da T-14 calcula os índices base 100 das coleções, o período comum e a cobertura, com entrada e saída, qual é a data-base, como trata preço nulo, dia sem coleta e Code Card; (b) como a T-14 trata a PTAX em base 100 (se trata) e se o índice em US$ e em R$ difere; (c) o que RF-11 e RF-12 dizem sobre o período, o alternador (o que muda de R$ para US$, inclusive se a PTAX aparece no modo US$) e o que a tela deve exibir; (d) quais coleções existem hoje em data_local/silver (descubra pelos dados, sem inventar) e se há mais de uma; se houver apenas uma, diga como a T-14 e a spec tratam "índices das coleções"; (e) conflitos ou lacunas entre RF-11, RF-12, a T-23 e o código. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas: dashboard/p3.py (funções puras, testáveis sem servidor), dashboard/app_p3.py (Streamlit); o que é comum e o que é só da pergunta 3.
3. Escreva primeiro tests/test_dashboard_q3.py, sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures que discriminem: (a) os índices começam em 100 na data-base; (b) a PTAX também em base 100 vem na mesma estrutura de dados do gráfico, no mesmo eixo de datas; (c) período comum e cobertura conforme a T-14; (d) não há filtro de preço: uma carta abaixo de US$ 1 entra; (e) Code Card excluída e contada, e uma Code Card de maior valor não altera o índice; (f) dia sem coleta fica como lacuna, sem interpolação e sem zero; (g) o alternador muda a unidade e os valores conforme o que a spec define; (h) a função não altera as entradas e dá o mesmo resultado duas vezes.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o período comum, a cobertura, os primeiros e os últimos valores dos índices e da PTAX em base 100 em R$ e em US$, quantas Code Cards foram excluídas, e confira por conta própria que os índices começam em 100 e que os valores batem com a saída direta da função da T-14. Compare com a evidência da T-14 (só leitura). Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile em dashboard/app_p3.py e o comando exato para abrir a tela (python -m streamlit run dashboard/app_p3.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 268 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: dashboard/p3.py, dashboard/app_p3.py, tests/test_dashboard_q3.py e docs/evidencias/T-23_dashboard_q3.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-11, RF-12, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) remover a exclusão de Code Card em todos os pontos; (ii) mudar a data-base do índice ou da PTAX; (iii) acrescentar um filtro de preço mínimo; (iv) no alternador US$ usar os valores em reais (ou o inverso, conforme a spec); (v) preencher dia sem coleta por interpolação ou zero; (vi) omitir a PTAX da estrutura do gráfico. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as decisões abaixo para as perguntas abertas. (i) A T-14 desmarcada no tasks.md não bloqueia: use o módulo, o teste e a evidência existentes como dependência satisfeita e registre que a marcação é decisão do aluno. (ii) Com só SV08 na silver local, a tela mostra uma série de coleção e a PTAX, com aviso fixo "comparação entre coleções limitada: só a coleção SV08 está disponível na fonte local"; a função de preparo e a tela devem aceitar várias coleções (mapa group_id para dados, como a T-14), sem inventar nenhuma; a pergunta sobre ler outras coleções da turma fica para o aluno levar ao professor. (iii) Code Cards: mostre e conte as duas coisas separadamente, as Code Cards da dimensão e as que têm preço não nulo no período comum; se os dados não permitirem a segunda, pare e pergunte. (iv) Mantenha a regra da T-14 de carregar o último preço da carta nas datas sem preço (não altere a T-14) e mostre na tela quantidade_carregados como informação; registre como pergunta aberta para ADR que isso diverge da regra de lacuna declarada; datas sem nenhuma coleta continuam ausentes da série, sem interpolação e sem zero. (v) No modo US$, mantenha a PTAX base 100 no gráfico como a T-14 devolve, com rótulo "PTAX (R$ por US$), base 100" e nota "hipótese, validação pendente" sobre esse ponto da spec. Mantenha preco_minimo_usd=None e registre a divergência entre OBJ-03 (menciona filtro mínimo) e a T-23 (sem filtro) como pergunta aberta; não edite a spec. Ajustes ao plano: (a) o teste de Code Card deve verificar as duas contagens; (b) acrescente o teste de que quantidade_carregados é exibido e não altera o índice; (c) mantenha as seis mutações (i) a (vi), com baseline do mesmo teste passando; se alguma não fizer o teste falhar, pare e mostre. (d) Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte (esperado: 268 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-01, prompt às 22h58 e confirmação às 23h02 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p3.py`, `dashboard/app_p3.py`, `tests/test_dashboard_q3.py` e `docs/evidencias/T-23_dashboard_q3.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as cinco perguntas abertas (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano localizou a função da T-14 (`calcular_comparacao_colecoes`) e a reutilizou com `preco_minimo_usd=None`, sem reimplementar o índice. A silver local tem uma única coleção (SV08, group_id=23651), e a tela declara essa limitação. O agente mostrou os testes falhando antes (módulo inexistente), seis mutações mais uma extra com baseline, a conferência real (período comum 2026-10-31 a 2026-11-29, 26 de 26 datas, 11.723 linhas; índice em R$ 100 para 93,2542 e em US$ 100 para 91,2048; PTAX base 100 para 102,2470; Code Cards 10 na dimensão e 10 com preço no período comum) e a suíte com 278 passando. O revisor conferiu o código, o teste do carry-forward (fixture corrigida sem enfraquecer a verificação) e as capturas, que são do aluno. Perguntas abertas registradas para ADR e mentoria: outras coleções da turma, carry-forward por carta da T-14 versus lacuna declarada, filtro mínimo do OBJ-03, PTAX no modo US$ e cotação de compra. Commits do aluno: feat(T-23) 6294115 e docs(T-23) 8caa5b1.

Prompt 48 (T-21): dashboard da pergunta 2 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-21 (specs/tasks.md), o dashboard da pergunta 2. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11 (item 2), RF-12 e RNF-01; objetivo OBJ-02; depende da T-13. Regras do projeto que valem aqui: nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado; PTAX segue o critério ASOF já implementado em src/fx_asof.py; hipótese é marcada como hipótese. Código existente, só leitura: a função da T-13 (descubra o módulo e o teste), src/fx_asof.py, src/decomposicao.py, dashboard/common.py, dashboard/p1.py, dashboard/p3.py, dashboard/p4.py, dashboard/app.py, dashboard/app_p3.py, dashboard/app_p4.py (modelos a seguir), docs/adr/ADR-012-dashboard-da-pergunta-1.md e a evidência da T-13 em docs/evidencias.

[R] Pedido
Quarta tela do dashboard: pergunta 2. Comparar a evolução dos produtos selados com a das cartas Double Rare em diante, em índice base 100, com alternador R$/US$, e, para os produtos aplicáveis, mostrar product_id, imagem e link do produto no TCGplayer. Reaproveite a base da T-20, da T-22 e da T-23 (dashboard/common.py) e a lógica da T-13: NÃO reimplemente o índice, a elegibilidade "Double Rare em diante", a ordem das raridades nem a data-base se a T-13 já os define; chame a função existente e diga qual.
Decisões do aluno, já tomadas (não as reinterprete):
- Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo. Para o gráfico, use apenas o que o Streamlit instalado já oferece (por exemplo st.line_chart); se precisar de outra biblioteca, pare e pergunte.
- Fonte de dados (hipótese, validação pendente): lê somente data_local/silver (raiz como parâmetro; nunca data_local/silver_t08_*), com carregar_silver de dashboard/common.py, converte com src.fx_asof.converter_precos quando a T-13 não o fizer internamente. Não use src.gold.build (grava). A fonte em produção fica para a T-27.
- Estrutura (hipótese, validação pendente): funções puras em dashboard/p2.py e tela em dashboard/app_p2.py. Não altere dashboard/app.py, dashboard/common.py nem arquivos da T-20, T-22 e T-23; se faltar algo em common.py, pare e pergunte.
- Nada de valores fixos de produto, de raridade nem padrões de URL inventados. A ordem das raridades e o limite "Double Rare em diante" vêm da T-13 ou da spec; se não vierem de lá, é pergunta aberta.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a tarefa T-21 e a T-13, RF-11 (item 2), RF-12, RNF-01 e OBJ-02 em specs/, o módulo da T-13 e seu teste, a evidência da T-13, dashboard/common.py, dashboard/p3.py e dashboard/app_p3.py. Responda citando arquivo e linha: (a) qual função da T-13 calcula os índices de selados e de cartas Double Rare em diante, com entrada e saída, qual é a data-base, como define "selado" e "Double Rare em diante", como trata preço nulo, dia sem coleta, produto sem raridade e Code Card; (b) se os índices em R$ e em US$ diferem e como a T-13 usa a PTAX; (c) o que RF-11 e RF-12 dizem sobre o alternador (o que muda de R$ para US$), sobre filtro de preço mínimo (a pergunta 2 tem ou não filtro) e sobre Code Card nesta pergunta; (d) o que "quando aplicáveis" significa para product_id, imagem e link em um índice agregado: quais produtos listar; (e) conflitos ou lacunas entre RF-11, RF-12, a T-21 e o código. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas: dashboard/p2.py (funções puras, testáveis sem servidor), dashboard/app_p2.py (Streamlit); o que é comum e o que é só da pergunta 2.
3. Escreva primeiro tests/test_dashboard_q2.py, sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures que discriminem: (a) os dois índices começam em 100 na data-base; (b) a elegibilidade "Double Rare em diante": raridade abaixo de Double Rare fica fora e Double Rare entra, na ordem definida pela T-13; (c) selados e cartas ficam na mesma estrutura de dados do gráfico, no mesmo eixo de datas; (d) dia sem coleta fica como lacuna, sem interpolação e sem zero; (e) o alternador muda a unidade e os valores conforme o que a spec define; (f) filtro de preço e Code Card conforme o que a spec define (teste que prove a decisão tomada); (g) product_id, imagem e link dos produtos listados, ou None quando não existirem; (h) a função não altera as entradas e dá o mesmo resultado duas vezes.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o período, os primeiros e os últimos valores dos índices em R$ e em US$, quantos produtos selados e quantas cartas Double Rare em diante entraram, quantas foram excluídas e por quê, e confira por conta própria que os índices começam em 100 e que os valores batem com a saída direta da função da T-13. Compare com a evidência da T-13 (só leitura). Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile em dashboard/app_p2.py e o comando exato para abrir a tela (python -m streamlit run dashboard/app_p2.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 278 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: dashboard/p2.py, dashboard/app_p2.py, tests/test_dashboard_q2.py e docs/evidencias/T-21_dashboard_q2.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-11, RF-12, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) incluir raridades abaixo de Double Rare; (ii) mudar a data-base; (iii) no alternador US$ usar os valores em reais (ou o inverso, conforme a spec); (iv) preencher dia sem coleta por interpolação ou zero; (v) omitir os selados ou as cartas da estrutura do gráfico; (vi) remover a regra de filtro ou de Code Card que a spec definir para esta pergunta. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as decisões abaixo. (1) Filtro: nenhum; chame a T-13 com preco_minimo_usd=None, não use o 5 do teste da T-13 como requisito, e registre como pergunta aberta para ADR e professor a divergência entre OBJ-02 (menciona filtro mínimo em dólar sem valor) e RF-12/T-21 (sem filtro para P2); não edite a spec. (2) Produtos listados: a tela lista os selados e as cartas Double Rare em diante que entraram nas cestas, com product_id, imagem e link (None quando não existirem, mostrado como "—"; nunca montar URL por padrão). As cartas listadas são limitadas por um parâmetro "máximo de linhas" (padrão 50, hipótese, validação pendente), ordenadas por valor decrescente na data-base, e a tela sempre mostra o total real de cada cesta. A seleção é calculada em dashboard/p2.py usando a lista de raridades da T-13 importada de src/selado_vs_cartas.py (se ela não for pública, pare e pergunte; não copie a lista); não altere a T-13. Acrescente um teste que obrigue as quantidades listadas a serem iguais às quantidades devolvidas pela T-13 na data-base, para provar que a seleção não diverge, e uma mutação (mudar a regra de seleção) com baseline passando. (3) Exclusões: a tela mostra as contagens devolvidas pela T-13 e, separadamente, contagens descritivas da dimensão (cartas sem raridade, cartas com raridade fora da lista, Code Card), rotuladas como informativas, sem usá-las no cálculo. (4) Cotação: preserve o padrão atual (cotação de compra) e marque na tela e na evidência "hipótese, validação pendente", sem decidir compra ou venda. Ajustes: (a) o rótulo dos índices deve dizer o que a T-13 calcula (índice dos selados, média; índice das cartas, soma), ambos base 100 na data-base; (b) a tela mostra a lista padrão de raridades usada e que ela é hipótese da T-13, ADR pendente; (c) a tela chama converter_precos antes da T-13; (d) mantenha as seis mutações (i) a (vi) e a mutação nova da regra de seleção, todas com baseline do mesmo teste passando; se alguma não fizer o teste falhar, pare e mostre; (e) registre como perguntas abertas para ADR: lista padrão de raridades, filtro do OBJ-02, cotação de compra, seleção de produtos calculada fora da T-13. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte (esperado: 278 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-01, prompt às 23h23 e confirmação às 23h26 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p2.py`, `dashboard/app_p2.py`, `tests/test_dashboard_q2.py` e `docs/evidencias/T-21_dashboard_q2.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as quatro perguntas abertas (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano localizou a função da T-13 (`calcular_comparacao`), notou que ela não converte PTAX (a tela chama `converter_precos` antes) e listou as raridades padrão como hipótese da T-13. O agente mostrou os testes falhando antes (módulo inexistente), oito mutações com baseline (a tentativa inválida da mutação de lacuna foi registrada e repetida), a conferência real (período 2026-10-31 a 2026-11-29, 25 pares de selados e 79 de cartas, índices em R$ 102,9191 e 92,7266 e em US$ 100,7755 e 90,6888) e a suíte com 287 passando. O revisor conferiu o código (a seleção auxiliar tem trava que compara as quantidades com as da T-13) e as capturas, que são do aluno. Perguntas abertas para ADR e mentoria: lista padrão de raridades, filtro mínimo do OBJ-02, cotação de compra e seleção de produtos calculada fora da T-13. Commits do aluno: feat(T-21) f2253d8, docs(T-21) 6a19cf4 e e16dacc.

Prompt 49 (T-24): dashboard da pergunta 5 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-24 (specs/tasks.md), o dashboard da pergunta 5. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11 (item 5), RF-12 e RNF-01; objetivo OBJ-05; depende da T-16. Regras do projeto que valem aqui: nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado; PTAX segue o critério ASOF já implementado em src/fx_asof.py; hipótese é marcada como hipótese; filtros de preço mínimo são em dólar. Código existente, só leitura: a função da T-16 (descubra o módulo e o teste), src/fx_asof.py, src/decomposicao.py, dashboard/common.py, dashboard/p1.py, dashboard/p2.py, dashboard/p3.py, dashboard/p4.py, dashboard/app.py, dashboard/app_p2.py, dashboard/app_p3.py, dashboard/app_p4.py (modelos a seguir), docs/adr/ADR-012-dashboard-da-pergunta-1.md e a evidência da T-16 em docs/evidencias.

[R] Pedido
Quinta tela do dashboard: pergunta 5. Comparar retorno e desvio-padrão dos retornos diários das cartas com preço acima de US$ 5, com alternador R$/US$, e, para as cartas listadas, mostrar product_id, imagem e link do produto no TCGplayer. Reaproveite a base das telas anteriores (dashboard/common.py) e a lógica da T-16: NÃO reimplemente o retorno, o desvio-padrão, o filtro de US$ 5 nem o tratamento de lacunas se a T-16 já os define; chame a função existente e diga qual.
Decisões do aluno, já tomadas (não as reinterprete):
- Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo. Para visualizar, use apenas o que o Streamlit instalado já oferece (por exemplo st.dataframe e st.scatter_chart); se precisar de outra biblioteca, pare e pergunte.
- Fonte de dados (hipótese, validação pendente): lê somente data_local/silver (raiz como parâmetro; nunca data_local/silver_t08_*), com carregar_silver de dashboard/common.py, converte com src.fx_asof.converter_precos quando a T-16 não o fizer internamente. Não use src.gold.build (grava). A fonte em produção fica para a T-27.
- Estrutura (hipótese, validação pendente): funções puras em dashboard/p5.py e tela em dashboard/app_p5.py. Não altere dashboard/app.py, dashboard/common.py nem arquivos das telas anteriores; se faltar algo em common.py, pare e pergunte.
- Nada de valores fixos de produto, de raridade nem padrões de URL inventados. O limite de US$ 5 vem da T-24/OBJ-05 e deve ser um parâmetro com esse padrão, aplicado como a T-16 define (data de referência, estrito ou não); se a T-16 não definir, é pergunta aberta.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a tarefa T-24 e a T-16, RF-11 (item 5), RF-12, RNF-01 e OBJ-05 em specs/ e docs/, o módulo da T-16 e seu teste, a evidência da T-16, dashboard/common.py, dashboard/p4.py e dashboard/app_p4.py. Responda citando arquivo e linha: (a) qual função da T-16 calcula retorno e desvio-padrão dos retornos diários, com entrada e saída, qual é a definição de retorno (simples, acumulado, médio), do desvio-padrão (amostral ou populacional) e do filtro de US$ 5 (em que data, estrito ou não, em R$ ou US$), e como trata preço nulo, dia sem coleta, carta sem retornos suficientes e Code Card; (b) como o alternador muda os resultados e se o filtro de US$ 5 continua em dólar nos dois modos; (c) o que RF-11 e RF-12 dizem sobre a pergunta 5, sobre Code Card e sobre o que exibir; (d) quais cartas listar e como ordenar ou apresentar retorno contra desvio-padrão; (e) conflitos ou lacunas entre RF-11, RF-12, a T-24 e o código. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas: dashboard/p5.py (funções puras, testáveis sem servidor), dashboard/app_p5.py (Streamlit); o que é comum e o que é só da pergunta 5.
3. Escreva primeiro tests/test_dashboard_q5.py, sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures que discriminem: (a) retorno e desvio-padrão por carta conforme a T-16, com valores calculados à mão; (b) o filtro de US$ 5 com uma carta exatamente em US$ 5 e outra logo acima, conforme a definição da T-16; (c) o filtro é em dólar nos dois modos (uma carta que passa em dólar mas teria outro resultado em reais); (d) Code Card conforme a decisão da spec ou da T-16 (teste que prove a decisão); (e) dia sem coleta fica como lacuna, sem interpolação e sem zero; carta sem retornos suficientes não vira zero; (f) o alternador muda a unidade e os valores; (g) product_id, imagem e link das cartas listadas, ou None; (h) a função não altera as entradas e dá o mesmo resultado duas vezes; (i) o seletor de quantidade listada limita as linhas sem alterar o total.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o período, quantas cartas passaram no filtro e quantas ficaram de fora, as cinco de maior retorno e as cinco de maior desvio-padrão em R$ e em US$, e confira por conta própria, à mão, o retorno e o desvio-padrão de duas cartas contra a saída direta da T-16. Compare com a evidência da T-16 (só leitura). Não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile em dashboard/app_p5.py e o comando exato para abrir a tela (python -m streamlit run dashboard/app_p5.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 287 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: dashboard/p5.py, dashboard/app_p5.py, tests/test_dashboard_q5.py e docs/evidencias/T-24_dashboard_q5.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-11, RF-12, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) trocar a fronteira do filtro de US$ 5 (estrito por inclusivo ou o inverso, conforme a T-16); (ii) aplicar o filtro em reais no modo R$; (iii) remover a regra de Code Card definida para esta pergunta; (iv) trocar a definição de desvio-padrão (amostral por populacional ou o inverso) ou a de retorno; (v) preencher dia sem coleta por interpolação ou zero; (vi) no alternador US$ usar os valores em reais. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as decisões abaixo. (1) O limite de US$ 5 é um controle numérico da tela com padrão 5 (hipótese de apresentação, validação pendente), não negativo, repassado como preco_minimo_usd à T-16; acrescente teste com outro limite. O filtro continua em dólar nos dois modos. (2) Apresentação: dispersão do retorno do período contra o desvio-padrão com todas as cartas elegíveis (st.scatter_chart) e tabela limitada por um parâmetro "máximo de linhas" (padrão 50, hipótese, validação pendente), ordenada por retorno decrescente (ordem declarada na tela como hipótese), com product_id, acabamento, imagem, link, retorno, desvio-padrão e a marca code_card; sempre mostre o total real de cartas elegíveis; sem ranking extra. Imagem e link só se existirem na dimensão, "—" e None quando não existirem; nunca montar URL por padrão. (3) Exiba o acabamento. (4) Mantenha o que a T-16 calcula (retornos entre datas observadas adjacentes) e declare na tela, de forma visível: "retornos entre datas observadas adjacentes; datas inteiramente ausentes não geram retornos diários"; registre como pergunta aberta para ADR a divergência com a leitura literal de "retornos diários". (5) Mantenha a cotação de compra do conversor como está, com nota "hipótese, validação pendente" na tela e na evidência. Code Card: a spec só a exclui de P1, P3 e P4; mantenha a regra da T-16 (incluída e marcada code_card=True), conte e mostre a quantidade de Code Cards entre as cartas elegíveis e registre como pergunta aberta para ADR. Ajustes: (a) a tela mostra período, cobertura, quantidade de cartas elegíveis e excluídas pelo filtro e por retornos insuficientes; (b) a tela chama converter_precos antes da T-16; (c) mantenha as seis mutações (i) a (vi) com baseline do mesmo teste passando; para (iii), como a T-16 inclui Code Card, a mutação é excluí-la, e o teste deve falhar; se alguma mutação não fizer o teste falhar, pare e mostre; (d) registre como perguntas abertas para ADR: retornos adjacentes versus diários, Code Card na P5, cotação de compra, limite interativo, ordenação da tabela. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura com duas cartas conferidas à mão, py_compile e suíte (esperado: 287 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-01, prompt às 23h43 e confirmação às 23h47 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p5.py`, `dashboard/app_p5.py`, `tests/test_dashboard_q5.py` e `docs/evidencias/T-24_dashboard_q5.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as cinco perguntas abertas (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano localizou a função da T-16 (`calcular_retorno_risco`), descreveu suas regras (retorno do período, desvio amostral, filtro estrito em US$, Code Card incluída e marcada) e notou que a T-16 calcula retornos entre datas adjacentes presentes. O agente mostrou os testes falhando antes (módulo inexistente), seis mutações com baseline (uma tentativa com erro de indentação foi registrada e repetida), a conferência real (período 2026-10-31 a 2026-11-29, 32 séries elegíveis, 394 excluídas pelo filtro, nenhuma Code Card elegível), duas séries conferidas à mão contra a T-16 e a suíte com 300 passando. O revisor conferiu o código, a conferência à mão e as capturas, que são do aluno, e encontrou um defeito de borda (Prompt 50). Commits do aluno: feat(T-24) 452329b, docs(T-24) 129e129 e 1d7fddb.

Prompt 50 (T-24): correção do caso sem séries elegíveis (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que corrige um defeito da T-24 (specs/tasks.md), a tela da pergunta 5. Leia AGENTS.md antes de tudo e siga-o. Regras: nulo não é zero; hipótese é marcada como hipótese; não crie requisito novo.

[R] Pedido
Em dashboard/app_p5.py, o campo "Máximo de linhas" usa st.number_input(min_value=1, max_value=total, value=min(50, total)). Se o preço mínimo informado deixar zero séries elegíveis (total = 0), min_value fica maior que max_value e o Streamlit provavelmente lança exceção, derrubando a tela. Mostre um plano em tópicos, sem editar nada, com:
1. Leia, sem alterar: AGENTS.md, dashboard/app_p5.py, dashboard/p5.py, src/retorno_risco.py (o que a T-16 faz quando nenhuma série é elegível: devolve vazio ou levanta erro, citando linha) e tests/test_dashboard_q5.py.
2. Confirme o defeito por reprodução, sem servidor: se o Streamlit instalado oferecer streamlit.testing.v1.AppTest, escreva um teste que rode a tela com limite alto (por exemplo 100000) e mostre a exceção; se não oferecer, reproduza com a função de preparo e a chamada isolada do number_input e diga o que for impossível testar. Mostre a falha antes da correção.
3. Proponha a correção mínima: quando não houver série elegível, a tela mostra uma mensagem clara ("nenhuma carta acima de US$ X no período"), não renderiza o seletor, o gráfico nem a tabela, e não quebra; as contagens (excluídas pelo filtro etc.) continuam visíveis. Se a T-16 levantar erro com zero séries, o tratamento deve estar em dashboard/p5.py ou na tela, sem alterar a T-16.
4. Testes: o caso vazio, o caso de uma única série (total = 1), e o caso normal sem regressão; cada um deve falhar se a correção for removida. Mutação em cópia temporária fora do repositório, com baseline do mesmo teste passando: remover o tratamento do caso vazio.
5. py_compile e a suíte completa (baseline: 300 testes; confirme).

[A] Ajustes
Altere somente dashboard/app_p5.py e, se necessário, dashboard/p5.py; acrescente testes somente em tests/test_dashboard_q5.py (arquivo da T-24) e acrescente à evidência docs/evidencias/T-24_dashboard_q5.txt com tee -a uma seção "== Correção do caso sem séries elegíveis (02/12/2026) ==". Não altere src/, outros testes, requirements, ADRs nem specs/tasks.md. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push; proponha as mensagens de commit. Não afirme falha que você não mostrou. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a mutação com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Escolha no formulário de opções do plano: "Só o caso vazio falha ao remover o tratamento; 1 série e normal são testes de não regressão (recomendado)"
2. Confirmação do plano: "Confirmado, com a opção recomendada (só o caso vazio falha ao remover o tratamento; 1 série e normal são testes de não regressão, e mostre que eles passam antes e depois da correção). Ajustes: (1) trate somente o erro específico da T-16 de ausência de série elegível: capture ValueError e reaja apenas se a mensagem for a de "nenhuma série elegível" (cite a linha), relançando qualquer outro ValueError; não use um except amplo. (2) Se as contagens de exclusão não puderem ser obtidas sem alterar a T-16 (porque ela levanta o erro em vez de devolver o resultado), mostre apenas a mensagem "nenhuma carta acima de US$ X no período", sem inventar contagens, e diga isso na evidência. (3) A mensagem deve mostrar o limite informado na unidade correta (US$). (4) Mantenha o escopo: somente dashboard/app_p5.py, dashboard/p5.py e tests/test_dashboard_q5.py, mais o acréscimo com tee -a na evidência. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, correção, mutação com baseline, py_compile e suíte (esperado: 300 antes dos novos). Ao terminar, mostre a saída real, as perguntas abertas e pare."

**Data:** 2026-12-01 e 02: prompt às 23h59 (01/12) e confirmação às 00h01 (02/12) (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/app_p5.py`, `tests/test_dashboard_q5.py` e `docs/evidencias/T-24_dashboard_q5.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com a opção recomendada e quatro ajustes (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano confirmou, lendo `src/retorno_risco.py:225-226`, que a T-16 levanta `ValueError("nenhuma série elegível")` quando nada passa no filtro, e que a tela quebrava antes do seletor. O agente reproduziu o defeito (`StreamlitInvalidMinMaxError`, min_value 1 maior que max_value 0), tratou somente essa mensagem em `dashboard/app_p5.py` e acrescentou quatro testes. A evidência registra as tentativas com defeito de harness (`NameError`, timeouts do AppTest) e a execução válida: antes da correção 1 falhou e 2 passaram, depois 3 passaram, a mutação sem o tratamento falhou com baseline passando e a suíte terminou com 304 passando. Ponto de atenção para o acabamento: os testes AppTest levam cerca de 12 s e um deles estourou o tempo na primeira tentativa do baseline. Commits do aluno: fix(T-24) e docs(T-24).


Prompt 51 (T-25): painel das carteiras (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-25 (specs/tasks.md), o painel das carteiras. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-13; objetivo OBJ-06; depende da T-18 e da T-19. Regras do projeto que valem aqui: nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida com dado inventado; a PTAX segue o critério ASOF de src/fx_asof.py; a taxa de venda de 15% é hipótese, validação pendente (ADR-007); a compra usa a PTAX de venda e a liquidação a PTAX de compra, conforme os ADRs de carteira. Código e documentos existentes, só leitura: src/valor_carteiras.py (T-18) e seus testes, a saída e o contrato da T-19 (descubra o módulo, o esquema e a evidência), ADR-005, ADR-006, ADR-007 e ADR-011, dashboard/common.py, dashboard/p1.py a dashboard/p5.py e dashboard/app_p*.py (modelos a seguir), docs/evidencias da T-17, T-18 e T-19.

[R] Pedido
Painel das carteiras do dashboard. Mostrar as cinco carteiras (selado, cesta_raras, propria, dolar, cdi) com R$ 1.000 no primeiro dia, a evolução do valor ao longo do tempo, o resultado final com e sem a taxa de venda de 15% e as métricas definidas no OBJ-06 e no RF-13, com a carteira dolar parada em dólar e a carteira cdi acumulando a taxa. Use somente o cálculo da T-18 (chame a função existente e diga qual) e o contrato da T-19; NÃO reimplemente o valor das carteiras, a taxa nem a conversão. O painel lê a silver local e calcula, não publica nada.
Decisões do aluno, já tomadas (não as reinterprete):
- Streamlit 1.67.0 já está em requirements-gold.txt e instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo. Use apenas o que o Streamlit instalado já oferece (por exemplo st.line_chart e st.dataframe); se precisar de outra biblioteca, pare e pergunte.
- Fonte de dados (hipótese, validação pendente): lê somente data_local/silver (raiz como parâmetro; nunca data_local/silver_t08_*) com carregar_silver de dashboard/common.py. Não use src.gold.build (grava). Nenhuma leitura nem gravação no bucket e nenhuma publicação em tcg/gold_turma/carteira/ nesta tarefa; a publicação é decisão e autorização separadas do aluno.
- Estrutura (hipótese, validação pendente): funções puras em dashboard/p_carteiras.py e tela em dashboard/app_carteiras.py. Não altere dashboard/app.py, dashboard/common.py, src/valor_carteiras.py nem arquivos das telas anteriores; se faltar algo, pare e pergunte.
- Nada de valores fixos de produto, de raridade nem de PTAX no código novo.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a tarefa T-25, a T-18 e a T-19, RF-13 e OBJ-06 em specs/ e docs/, src/valor_carteiras.py e seus testes, o contrato e a saída da T-19, os ADRs de carteira e as evidências. Responda citando arquivo e linha: (a) qual função da T-18 calcula o valor diário das cinco carteiras, com entrada, saída, data inicial, tratamento de dias sem coleta e de preço nulo, e como aplica a taxa de 15%; (b) quais são as métricas pedidas pelo OBJ-06 e pelo RF-13 e se a T-18 já as calcula; (c) o que a T-19 define como contrato comum (colunas, nomes das carteiras, sem e com taxa) e se a tela deve seguir esse contrato; (d) o que as telas anteriores oferecem para reaproveitar; (e) conflitos ou lacunas entre RF-13, a T-25, a T-18 e a T-19. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas: dashboard/p_carteiras.py (funções puras, testáveis sem servidor), dashboard/app_carteiras.py (Streamlit).
3. Escreva primeiro tests/test_portfolio_dashboard.py, sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures discriminantes e valores calculados à mão: (a) as cinco carteiras começam em R$ 1.000 no primeiro dia; (b) a carteira dolar fica parada em dólar e só varia pela PTAX; (c) a carteira cdi acumula a taxa conforme a T-18; (d) resultado final com e sem taxa de 15% (a taxa só incide onde a T-18 manda); (e) dia sem coleta fica como lacuna, sem interpolação e sem zero; (f) os dados do gráfico e da tabela seguem o contrato da T-19; (g) a função não altera as entradas e dá o mesmo resultado duas vezes; (h) as métricas do OBJ-06 e do RF-13, uma por teste.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o último dia disponível, o valor de cada carteira nesse dia, com e sem taxa, e compare com a saída direta de src/valor_carteiras.py. Compare também com a evidência da T-18 e explique qualquer diferença (a PTAX mudou depois dela e há dias novos na silver); não compare com valores que eu não informei: mostre o que sair e diga o que parece estranho.
6. python -m py_compile em dashboard/app_carteiras.py e o comando exato para abrir a tela (python -m streamlit run dashboard/app_carteiras.py, a partir de projeto_final); não deixe servidor rodando. A captura de tela é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 304 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: dashboard/p_carteiras.py, dashboard/app_carteiras.py, tests/test_portfolio_dashboard.py e docs/evidencias/T-25_painel_carteiras.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local. Não leia nem imprima .env. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver em RF-13, OBJ-06, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) trocar PTAX de venda por compra na compra, ou o inverso na liquidação; (ii) a taxa de 15% aplicada na carteira errada ou ausente; (iii) a carteira dolar acompanhando o preço das cartas em vez de ficar parada em dólar; (iv) preencher dia sem coleta por interpolação ou zero; (v) a base inicial diferente de R$ 1.000; (vi) uma métrica do OBJ-06 calculada errada. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: Confirmado, com as decisões abaixo. (1) Base de R$ 1.000: não normalize a série da T-18; mostre "capital inicial: R$ 1.000,00" separado e o valor da T-18 no primeiro dia como ele sai (compra pela PTAX de venda, avaliação pela de compra), com nota "hipótese, validação pendente (ADR-006, ADR-007)". (2) Autorizo ler apenas o arquivo local data_local/silver/cdi_diario/group_id=23651/cdi.parquet, dentro de dashboard/app_carteiras.py, sem alterar dashboard/common.py e sem tocar em nenhum outro arquivo da silver além dos que carregar_silver já lê; a função pura recebe o CDI do chamador. Nenhum acesso ao bucket. (3) O gráfico e a tabela seguem as seis colunas do RF-13 (data, group_id, carteira, valor_brl, retorno_acumulado, taxa_venda); as métricas da T-18 e o preco_carregado ficam à parte; registre como pergunta aberta para ADR que a T-19 não define o contrato e que a interpretação veio do RF-13. (4) Mantenha a seleção atual da T-17/T-18 apesar da divergência ADR-005/RF-13 e registre-a como pergunta aberta; não bloqueia. Ajustes: (a) um seletor "sem taxa" e "com taxa de 15% (hipótese, validação pendente)" decide qual versão aparece no gráfico, e uma tabela mostra o resultado final das duas versões lado a lado, usando uma única chamada da T-18 com taxas_venda=(0, 0.15); (b) a tela mostra o último dia disponível, os dias sem coleta como lacunas declaradas (sem interpolação) e o número de dias com preço carregado; (c) a tela mostra a carteira dolar parada em dólar e a cdi com a taxa publicada, como a T-18 calcula; (d) mantenha as seis mutações (i) a (vi), com baseline do mesmo teste passando; se alguma não fizer o teste falhar, pare e mostre; (e) na conferência real, compare com a chamada direta da T-18 e com a evidência da T-18 (valores de 21/11) e explique a diferença (PTAX nova e dias novos); (f) registre como perguntas abertas para ADR: a base de R$ 1.000 versus o primeiro valor, o contrato RF-13 sem T-19, a divergência ADR-005/RF-13 e a taxa de 15%. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte (esperado: 304 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare.

**Data:** 2026-12-02, prompt às 22h15 e confirmação às 22h19 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p_carteiras.py`, `dashboard/app_carteiras.py`, `tests/test_portfolio_dashboard.py` e `docs/evidencias/T-25_painel_carteiras.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as perguntas abertas (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o painel chama `selecionar_carteiras` (T-17) e `calcular_valor_carteiras` (T-18) sem recalcular nada, com taxa de venda 0 e 15% (hipótese, ADR-007), e projeta as seis colunas do RF-13 (data, group_id, carteira, valor_brl, retorno_acumulado, taxa_venda). A tela lê a silver local e o CDI só do parquet local, recusando `silver_t08_*`. O agente mostrou os testes falhando antes, sete mutações com baseline, a conferência real somente leitura (primeiro dia com taxa: selado 902,46, cesta 918,82 e própria 891,37, iguais à evidência da T-18) e a suíte com 317 passando. O revisor conferiu código, evidência e capturas (sem e com taxa) e anotou para o acabamento: eixo vertical começando em zero deixa as curvas coladas, e o nome de um teste de `excesso_sobre_cdi` ficou enganoso. Commits do aluno: feat(T-25) 6e3459c, docs(T-25) 2fca768 e 382fa87.


Prompt 52 (T-27): pipeline local raw para silver e gold (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-27 (specs/tasks.md), o pipeline que encadeia coleta, silver e gold e alimenta o dashboard. Leia AGENTS.md antes de tudo e siga-o. Regras do projeto que valem aqui: o raw é imutável e nunca é regravado; silver e gold são derivados e reconstruíveis; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida; a PTAX segue o critério ASOF de src/fx_asof.py; hipótese é marcada como hipótese, validação pendente; a chave data= do coletor é a data de Brasília (ADR-013); --forcar nunca é usado em série real. Código e documentos existentes, só leitura: src/collector.py, src/silver/ (módulos e CLI de rebuild), src/gold/ (build), src/fx_asof.py, dashboard/common.py, a tarefa T-27 e as vizinhas (T-26, T-28) em specs/tasks.md, RF e RNF ligados à T-27 em specs/, os ADRs de arquitetura e de coleta (incluindo ADR-013), .github/workflows/ e docs/evidencias das tarefas de silver, gold e coleta.

[R] Pedido
Implementar o pipeline da T-27 como módulo src/pipeline.py (o AGENTS.md não tem lista de módulos; ele lista comandos na seção Comandos. A inclusão do comando python -m src.pipeline nessa seção, em Permitidos para simulação e execução local e em "somente com autorização expressa" para qualquer destino no bucket, é decisão minha e já foi feita por mim antes desta mensagem; confirme lendo o AGENTS.md e, se não estiver lá, pare e avise). O pipeline orquestra as etapas que já existem, NA ORDEM definida pela T-27 e pelos ADRs, chamando as funções existentes e dizendo quais; NÃO reimplemente coleta, normalização, cálculo de gold nem conversão cambial. O pipeline deve poder ser executado por linha de comando (python -m src.pipeline ...) com modo de simulação (sem gravar nada) como padrão ou claramente separado do modo que grava, e deve declarar no fim o que fez: etapas executadas, etapas puladas e por quê, partições lidas e gravadas, lacunas encontradas.
Decisões já tomadas (não as reinterprete):
- Nenhuma leitura nem gravação no bucket nesta tarefa: o destino padrão é local (data_local/). Qualquer caminho para o bucket (--destino s3, publicação em tcg/gold_turma/) fica DESABILITADO ou atrás de uma flag explícita que o código recuse sem uma confirmação adicional; a execução real no bucket é decisão e autorização minhas, em mensagem separada. Não exponha credenciais, não leia nem imprima .env.
- Não crie nem altere arquivos de requirements, não rode pip install; use apenas o que já está instalado.
- Não altere arquivos existentes de src/, dashboard/, workflows nem testes existentes; se faltar algo neles, pare e pergunte.
- Falha em uma etapa interrompe as seguintes e devolve código de saída diferente de zero com mensagem clara; nunca engolir erro, nunca declarar sucesso parcial como total.
- Idempotência: rodar duas vezes seguidas sobre os mesmos dados produz o mesmo resultado; o pipeline nunca apaga nem altera o raw.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a T-27 e as vizinhas, os RF/RNF/OBJ ligados, os ADRs relevantes, os módulos acima e seus testes, os workflows e as evidências. Responda citando arquivo e linha: (a) o que a T-27 pede exatamente (entradas, saídas, ordem das etapas, critério de aceite); (b) quais funções ou CLIs existentes cobrem cada etapa, com assinatura, parâmetros, o que gravam e onde; (c) como cada etapa trata dia sem coleta, preço nulo e partição já existente; (d) o que o dashboard e o README (T-28) esperam do pipeline; (e) conflitos ou lacunas entre a T-27, os ADRs e o código. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas de src/pipeline.py (funções puras e testáveis, CLI fina) e o formato do relatório final.
3. Escreva primeiro tests/test_pipeline.py, sem rede, sem bucket e sem servidor, usando diretórios temporários, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida: (a) a ordem das etapas; (b) falha em uma etapa interrompe as seguintes e dá código de saída diferente de zero; (c) modo de simulação não grava nenhum arquivo; (d) o raw nunca é alterado nem apagado; (e) idempotência (duas execuções, mesmo resultado); (f) o destino bucket é recusado sem a confirmação adicional; (g) lacunas aparecem no relatório e não são preenchidas; (h) o relatório lista etapas executadas e puladas.
4. Implemente o mínimo para os testes passarem.
5. Execução real somente local: rode o pipeline em modo de simulação e depois no modo que grava, mas apenas em uma CÓPIA da silver/gold dentro de um diretório temporário fora do repositório, nunca em data_local/ real e sem bucket; mostre os comandos, o relatório e a comparação com a saída direta das etapas existentes.
6. python -m py_compile em src/pipeline.py e o comando exato de uso.
7. Rode a suíte completa de projeto_final (baseline atual: 317 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos: src/pipeline.py, tests/test_pipeline.py e docs/evidencias/T-27_pipeline.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, workflows, requirements, ADRs, AGENTS.md nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver nos RF/RNF, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números e regras sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) trocar a ordem das etapas; (ii) engolir o erro de uma etapa; (iii) o modo de simulação gravando; (iv) o pipeline escrevendo no raw; (v) aceitar o destino bucket sem a confirmação; (vi) preencher lacuna. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a execução local e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as decisões abaixo. (1) A T-27 é só raw→silver→gold; não coleta (coleta exige rede e grava no raw, e continua no workflow). O pipeline nunca importa src.collector, e mantenha PYTHON_DOTENV_DISABLED=true nas execuções. (2) Não remover derivados antigos: sobrescrever somente as chaves geradas e listar no relatório as partições órfãs encontradas, sem apagar. (3) Lacunas: a janela vai da primeira à última data de preço disponível no raw (sem estender até hoje); declare como "hipótese, validação pendente". Lacuna é registrada no relatório, nunca preenchida. (4) O dashboard continua lendo a silver; o consumo da gold pelo dashboard fica como pergunta aberta para ADR. (5) Modo seguro por padrão: sem flag o pipeline roda em simulação e não grava nada; gravar localmente exige a flag --gravar. O destino S3 é recusado antes de qualquer E/S. Ajustes: (a) a simulação lê o raw da raiz informada e não grava nada; (b) o relatório lista etapas executadas e puladas com motivo, partições lidas e gravadas (ou previstas), lacunas, órfãs e contagens; (c) os testes e as seis mutações do plano ficam, cada mutação com baseline do mesmo teste passando; se alguma não falhar, pare e mostre; (d) a execução real é só em cópia temporária fora do repositório, nunca em data_local/ real; (e) registre como perguntas abertas para ADR: ADR-003, ADR-004 e ADR-008 ausentes em docs/adr, coleta dentro ou fora do pipeline, política de derivados antigos, janela de lacunas, consumo da gold pelo dashboard e persistência da gold em aberto no plan.md. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, execução em cópia temporária, py_compile e suíte (esperado: 317 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."
2. Resposta ao bloqueio do import transitivo (formulário do agente): "Opção escolhida: "Permitir import transitivo; não chamar coletor e manter PYTHON_DOTENV_DISABLED=true". Observação: Corrijo a restrição anterior: o pipeline não importa src.collector diretamente nem chama nenhuma função de coleta, mas o import transitivo via src.silver (src/silver.py:41) e src.gold (src/gold.py:25) é permitido. Condições: (1) o pipeline só roda com PYTHON_DOTENV_DISABLED=true; se a variável não estiver definida, a CLI define antes de importar as etapas ou recusa com mensagem clara (escolha a opção mais simples e diga qual); (2) acrescente um teste que prove que o pipeline não chama coleta, nem rede, nem lê .env, e a mutação correspondente com baseline passando; (3) registre como pergunta aberta para ADR o acoplamento silver/gold ao collector (import transitivo, que também faz load_dotenv ao importar). Não altere src/silver.py, src/gold.py nem src/collector.py."

**Data:** 2026-12-02, prompt às 23h09, confirmação às 23h16 e resposta ao bloqueio às 23h19 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/pipeline.py`, `tests/test_pipeline.py` e `docs/evidencias/T-27_pipeline.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as perguntas abertas e, depois, esclareceu o bloqueio do import transitivo de `src.collector` por `src.silver` e `src.gold` (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o pipeline chama apenas `silver.rebuild` e `gold.build`, na ordem, sem coleta e sem leitura de `.env` (define `PYTHON_DOTENV_DISABLED=true` antes dos imports). Sem `--gravar` apenas simula; fonte ou destino S3 são recusados antes de qualquer E/S; partições antigas não geradas são preservadas e listadas como órfãs; lacunas são apenas reportadas (janela da primeira à última data de preço do raw, hipótese, validação pendente). O agente mostrou a falha antes (módulo inexistente), oito mutações com baseline (ordem, erro engolido, simulação gravando, escrita no raw, S3 aceito, lacuna preenchida, coleta e leitura de `.env`), a comparação em cópia temporária com as chamadas diretas (contagens, chaves e bytes iguais; uma primeira tentativa em que a gold lia a silver antiga foi corrigida) e a suíte com 328 passando. O revisor aprovou e anotou a ressalva: o raw local só vai de 31/10 a 13/11, então o pipeline em `data_local` real geraria gold parcial; a leitura do bucket (`--fonte s3`) fica como decisão do aluno e pergunta para o ADR e para a mentoria. Commits do aluno: feat(T-27) 13a56e1, docs(T-27) bc91aeb e f2c48e1.


Prompt 53 (T-26): placar da turma (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-26 (specs/tasks.md), o placar da turma. Leia AGENTS.md antes de tudo e siga-o. Regras do projeto que valem aqui: nunca escrever no prefixo de outra coleção; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida; a taxa de venda de 15% é hipótese, validação pendente (ADR-007); hipótese é marcada como hipótese. Código e documentos existentes, só leitura: a tarefa T-26 e as vizinhas (T-25, T-27) em specs/tasks.md; RF e OBJ ligados à T-26 em specs/ e docs/ (descubra quais, incluindo o que a especificação diz sobre o placar, o contrato de carteira da turma e a publicação em tcg/gold_turma/carteira/); ADR-005, ADR-006, ADR-007 e ADR-011; src/valor_carteiras.py (T-18), src/selecao_carteiras.py (T-17), dashboard/p_carteiras.py e dashboard/app_carteiras.py (T-25, modelos a seguir), dashboard/common.py, src/pipeline.py (T-27) e docs/evidencias da T-18, T-25 e T-27.

[R] Pedido
Implementar o placar da turma conforme a T-26. Descubra e diga exatamente o que a T-26 pede (entradas, saídas, critério de aceite, de onde vêm os dados das outras carteiras e o que significa "placar"). Reaproveite o cálculo existente da T-18 e a projeção do contrato RF-13 da T-25 (chame as funções existentes e diga quais); NÃO reimplemente valor de carteira, taxa nem conversão. 
Decisões já tomadas (não as reinterprete):
- Nenhuma leitura nem gravação no bucket nesta tarefa, nem em prefixo de outra coleção. Se a T-26 exigir dados de outras carteiras da turma ou publicação em tcg/gold_turma/carteira/, implemente apenas o que funciona com dados locais e fixtures, deixe a leitura e a publicação reais DESABILITADAS (recusadas no código sem confirmação adicional) e registre como pergunta aberta; leitura ou publicação reais são decisão e autorização minhas, em mensagem separada. Não exponha credenciais, não leia nem imprima .env.
- Streamlit 1.67.0 já está instalado. Não crie nem altere arquivos de requirements e não rode pip install. Importe streamlit só no arquivo da tela; as funções de preparo não podem importá-lo; use apenas o que o Streamlit instalado oferece.
- Estrutura (hipótese, validação pendente): funções puras em um módulo novo (proponha o nome, por exemplo dashboard/p_placar.py) e tela em arquivo novo (por exemplo dashboard/app_placar.py), seguindo o padrão das telas anteriores. Não altere dashboard/app.py, dashboard/common.py, src/ existentes nem telas anteriores; se faltar algo, pare e pergunte.
- Fonte local (hipótese, validação pendente): data_local/silver via carregar_silver, nunca data_local/silver_t08_*. Nada de valores fixos de produto, raridade ou PTAX no código novo.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia antes, sem alterar: AGENTS.md, a T-26 e as vizinhas, RF/OBJ ligados, ADRs, os módulos acima e seus testes, e as evidências. Responda citando arquivo e linha: (a) o que a T-26 pede exatamente; (b) quais funções existentes fornecem o valor e o contrato das carteiras; (c) o que o placar compara (apenas as cinco carteiras do aluno, ou também carteiras de outros alunos?), de onde viria o dado dos outros, e se isso exige bucket; (d) critério de ranking e de empate; (e) o que reaproveitar das telas anteriores; (f) conflitos ou lacunas entre a T-26, o RF, os ADRs e o código. Não resolva conflitos: liste como pergunta aberta.
2. Estrutura e assinaturas (funções puras testáveis sem servidor, tela fina).
3. Escreva primeiro os testes (arquivo novo tests/test_scoreboard.py), sem rede, sem bucket e sem servidor, e mostre a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures discriminantes e valores calculados à mão: ranking, desempate, uso exclusivo do cálculo da T-18, carteira ausente ou lacuna sem virar zero, com e sem taxa de 15%, função não altera entradas e dá o mesmo resultado duas vezes, e recusa de leitura ou publicação no bucket.
4. Implemente o mínimo para os testes passarem.
5. Conferência real somente leitura de data_local/silver: mostre os caminhos lidos, o último dia disponível, o placar resultante e compare com a saída direta da T-18 e com a tela da T-25; explique qualquer diferença. Não compare com valores que eu não informei.
6. python -m py_compile na tela e o comando exato para abrir (a partir de projeto_final); não deixe servidor rodando. A captura é minha.
7. Rode a suíte completa de projeto_final (baseline atual: 328 testes passando; confirme o número).

[A] Ajustes
Crie somente arquivos novos (módulo de preparo, tela, tests/test_scoreboard.py e docs/evidencias/T-26_placar_turma.txt). Não altere arquivos existentes de src/, dashboard/, testes existentes, workflows, requirements, ADRs, AGENTS.md nem specs/tasks.md (marcar a tarefa é do aluno). Esta mensagem não autoriza leitura nem gravação no bucket. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver nos RF, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar e, para as regras principais, mostre a falha em cópia temporária fora do repositório, sempre com o baseline do mesmo teste passando no código sem mutação: (i) inverter a ordem do ranking; (ii) quebrar o desempate; (iii) recalcular o valor fora da T-18; (iv) tratar carteira ausente como zero; (v) aplicar a taxa na carteira errada; (vi) aceitar leitura ou publicação no bucket sem confirmação. Se alguma mutação não fizer o teste falhar, pare e mostre. Não afirme falha que você não mostrou. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não declare sucesso sem mostrar a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as decisões abaixo. (1) Use o nome de teste da T-26: tests/test_class_leaderboard.py (corrijo o meu pedido anterior); use também o nome de evidência que a T-26 indicar, se houver, senão docs/evidencias/T-26_placar_turma.txt. (2) Taxa: mostre as duas versões lado a lado (sem taxa e 15% hipótese, validação pendente) e calcule os três indicadores em cada uma. (3) Período: o período comum a todas as coleções comparadas, com a cobertura de cada coleção declarada; hipótese, validação pendente. (4) "Vencendo": valor final da primeira carteira estritamente maior que o da segunda no último dia comum; empate não conta como vitória. (5) Menor perda máxima: calcule por carteira e variante (ADR-011) e mostre uma tabela carteira × coleção para selado, cesta_raras e propria, destacando a menor de cada carteira; dolar e cdi aparecem só como referência; registre como pergunta aberta para ADR qual carteira representa a coleção. (6) Empate: liste todas as coleções empatadas, sem escolher uma; identifique por group_id e pelo nome só se a dimensão local o tiver, senão "—". (7) Perda máxima de outras coleções: permita calcular o pico-vale a partir de valor_brl com a mesma definição do ADR-011, em função pequena, com teste de equivalência contra a T-18 na coleção própria; declare como hipótese, validação pendente, e registre como pergunta aberta que o contrato RF-13 não traz perda_maxima. (8) Sem dados dos colegas: a tela mostra só a coleção própria e declara "placar da turma indisponível localmente"; a entrada da função aceita carteiras por group_id no formato RF-13 para uso futuro; leitura e publicação no bucket continuam desabilitadas e recusadas. (9) Registre como perguntas abertas para ADR: de onde vêm os dados das outras coleções, critério de "vencendo", período comparável, carteira que representa a coleção, política de empate e contrato sem perda_maxima. Mantenha as mutações do plano com baseline do mesmo teste passando; se alguma não falhar, pare e mostre. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte (esperado: 328 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-03, prompt às 18h06 e confirmação às 18h10 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p_placar.py`, `dashboard/app_placar.py`, `tests/test_class_leaderboard.py` e `docs/evidencias/T-26_placar_turma.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou com decisões para as perguntas abertas (texto em "Respostas do aluno ao Copilot").
- **Resultado:** o plano leu a T-26 (`specs/tasks.md:50`), que pede três indicadores (selado vencendo cdi, cesta_raras vencendo dolar e menor perda máxima) e não um ranking, e notou que não há dados locais de outras coleções. O agente implementou `preparar_placar` (funções puras sobre o contrato RF-13 por group_id, vitória estrita, empates listados, carteira ausente e nulo como cobertura, nunca zero), um helper de perda máxima pico-vale com teste de equivalência contra a T-18 e `ler_bucket`/`publicar_bucket` que recusam. Mostrou a falha antes do código, seis mutações com baseline, a conferência real contra a T-18 e a T-25 (último dia 02/12) e a suíte com 341 passando. A revisão encontrou uma lacuna: a tela não passava a coleção própria por `preparar_placar`, então os três indicadores nunca apareciam (Prompt 54).

Prompt 54 (T-26): indicadores da coleção local no placar (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que completa a T-26 (specs/tasks.md), o placar da turma. Leia AGENTS.md antes de tudo e siga-o. Regras: nulo não é zero; dia sem coleta é lacuna declarada; a taxa de 15% é hipótese, validação pendente (ADR-007); nada de bucket; não crie requisito novo. Código existente, só leitura: dashboard/p_placar.py, dashboard/app_placar.py, tests/test_class_leaderboard.py, docs/evidencias/T-26_placar_turma.txt (já commitados, exceto a evidência), dashboard/p_carteiras.py, dashboard/app_carteiras.py, src/valor_carteiras.py e specs/tasks.md (linha da T-26).

[R] Pedido
A tarefa T-26 exige que a evidência mostre período, cobertura e os três indicadores (quantas coleções tiveram selado vencendo cdi, quantas tiveram cesta_raras vencendo dolar, e qual coleção teve a menor perda máxima). Hoje dashboard/p_placar.py:preparar_placar calcula tudo isso, mas a tela dashboard/app_placar.py só usa preparar_dados_locais e nunca passa a coleção própria (group_id=23651) por preparar_placar; os três indicadores só foram exercitados com fixtures. Corrija: a tela deve alimentar preparar_placar com as linhas do contrato RF-13 da coleção local (use as linhas que a projeção da T-25 já produz; descubra a chave exata, citando arquivo e linha) e mostrar período comum, cobertura e os três indicadores, nas duas variantes (sem taxa e 15% com a nota "hipótese, validação pendente"), com o rótulo visível "1 coleção local: não é o placar da turma; as demais coleções exigem leitura do bucket, desabilitada". Nada de números inventados; com uma só coleção os indicadores são contagens sobre 1 coleção. Mantenha o aviso de indisponibilidade da turma.
Decisões já tomadas (não as reinterprete): sem leitura nem gravação no bucket; sem alterar arquivos fora de dashboard/p_placar.py, dashboard/app_placar.py, tests/test_class_leaderboard.py e da evidência; sem requirements nem pip install; a função de apresentação que formata os indicadores deve ser pura (sem streamlit) e ficar em dashboard/p_placar.py.
Mostre um plano em tópicos, sem editar nada, com:
1. Leia e responda citando arquivo e linha: (a) onde nascem as linhas RF-13 na projeção da T-25 e em que formato (tipos de data, Decimal, taxa_venda); (b) se preparar_placar aceita essas linhas sem adaptação; (c) o que a tela mostra hoje; (d) conflitos ou lacunas. Não resolva conflitos: liste como pergunta aberta.
2. Testes primeiro em tests/test_class_leaderboard.py (acrescente; não altere os testes existentes), mostrando a falha antes do código: (a) uma função pura que formata os indicadores a partir do resultado de preparar_placar, com valores calculados à mão para 1 coleção; (b) o rótulo "1 coleção local" aparece e o placar da turma continua indisponível; (c) as duas variantes ficam separadas; (d) com linhas reais da projeção T-25 (fixtures pequenas) o resultado de preparar_placar coincide com os valores da T-18 da mesma fixture; (e) AppTest da tela com timeout alto (120 s), sem servidor, confirmando que os três indicadores e o rótulo aparecem.
3. Implemente o mínimo; conferência real somente leitura de data_local/silver: mostre período, cobertura e os três indicadores para a coleção 23651 e compare com os valores finais e a perda máxima já registrados na evidência da T-26 e da T-25; explique qualquer diferença.
4. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) não passar as linhas da coleção para preparar_placar (indicadores vazios); (ii) misturar as variantes de taxa; (iii) remover o rótulo de 1 coleção; (iv) contar empate como vitória. Se alguma não fizer o teste falhar, pare e mostre.
5. py_compile, a suíte completa (baseline atual: 341 testes; confirme) e o comando exato para abrir a tela (python -m streamlit run dashboard/app_placar.py, a partir de projeto_final); não deixe servidor rodando. A captura é minha.

[A] Ajustes
Altere somente dashboard/p_placar.py, dashboard/app_placar.py e tests/test_class_leaderboard.py (arquivos da T-26) e acrescente à evidência docs/evidencias/T-26_placar_turma.txt, com 2>&1 | tee -a, uma seção "== Indicadores da coleção local (03/12/2026) ==". Corrija de passagem a palavra "valoración" no docstring de p_placar.py. Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Sem bucket, sem ler .env. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, as mutações com baseline, a conferência real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado. Mantenha a apresentação por carteira já acordada (menor perda máxima por carteira e variante, destacando selado, cesta_raras e propria; dolar e cdi como referência), sem criar mínimo agregado; registre como pergunta aberta para ADR qual carteira define o terceiro indicador da T-26. Use o rótulo visível "1 coleção local: não é o placar da turma; as demais coleções exigem leitura do bucket, desabilitada" e mantenha o aviso de indisponibilidade da turma. O AppTest usa timeout alto (120 s). Mantenha as quatro mutações com baseline do mesmo teste passando; se alguma não falhar, pare e mostre. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, conferência real somente leitura, py_compile e suíte (esperado: 341 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-03, prompt às 18h24 e confirmação às 18h26 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p_placar.py`, `dashboard/app_placar.py`, `tests/test_class_leaderboard.py` e `docs/evidencias/T-26_placar_turma.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano com a apresentação por carteira, o rótulo de 1 coleção local e o AppTest com timeout alto.
- **Resultado:** a tela passa as linhas RF-13 da T-25 (`painel_local["linhas_contrato"]`) para `preparar_placar` e mostra período comum, cobertura e os indicadores por variante de taxa, com o rótulo "1 coleção local: não é o placar da turma" e o aviso de indisponibilidade. Uma função pura (`formatar_indicadores_locais`) formata os indicadores. O agente mostrou os testes falhando antes, quatro mutações com baseline (omitir as linhas, misturar variantes, remover o rótulo, contar empate como vitória), a conferência real (período 31/10 a 02/12, 28 dias; sem taxa selado e cesta venceram 1/1; com 15% 0/1; lacunas 23, 24, 26, 27 e 30/11 declaradas) e a suíte com 346 passando. O revisor conferiu o diff, os cálculos à mão e a captura, que é do aluno. Commits do aluno: feat(T-26) db1770e e 3d71a07, docs(T-26) 8fa5cb1 e b0a3ef1.


Prompt 55 (T-40): acabamento dos gráficos e dos testes das telas (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-40 (specs/tasks.md), o acabamento dos gráficos e dos testes das telas. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11, RF-12, RF-13. Regras do projeto que valem aqui: nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida; hipótese é marcada como hipótese, validação pendente; nenhuma regra de cálculo muda nesta tarefa. Código e documentos existentes, só leitura salvo o que o pedido autorizar: dashboard/common.py, dashboard/p1.py a p5.py, dashboard/p_carteiras.py, dashboard/p_placar.py, dashboard/app.py (tela da pergunta 1), dashboard/app_p2.py a app_p5.py, dashboard/app_carteiras.py, dashboard/app_placar.py, todos os testes de dashboard em tests/ e docs/evidencias/T-20 a T-26.

[R] Pedido
Dois problemas conhecidos: (1) nos gráficos de linha e de dispersão o eixo vertical começa em zero, o que cola as curvas e esconde a variação (por exemplo, as cinco carteiras entre R$ 900 e R$ 1.100 no painel das carteiras); (2) os testes AppTest usam o timeout padrão de 3 s e estouram na leitura da silver; além disso o teste da T-25 sobre excesso_sobre_cdi tem nome enganoso (..._matches_t18_final_row, mas só confere um valor calculado à mão).
Corrija: nas telas das perguntas 1 a 5 e no painel das carteiras, faça os gráficos de linha e de dispersão usarem um domínio vertical calculado a partir dos próprios dados (mínimo e máximo observados mais uma margem), com st.altair_chart ou outro recurso que o Streamlit instalado já ofereça. Gráficos de barras mantêm a base em zero (barra com base cortada engana); só linha e dispersão mudam. Dados ausentes continuam ausentes: nada de zero, nada de interpolar. Use AppTest com timeout alto (120 s) nos testes de tela. Renomeie o teste enganoso da T-25 para refletir o que ele confere.
Decisões já tomadas (não as reinterprete):
- Streamlit 1.67.0 e o que ele já traz (inclusive altair, se estiver instalado) são suficientes. Não crie nem altere requirements e não rode pip install; se altair não estiver instalado ou importável, pare e pergunte.
- A margem do domínio é hipótese de apresentação, validação pendente: 5% da amplitude para cada lado (parâmetro, não valor fixo escondido). Se amplitude for zero (série constante), a função usa uma margem mínima definida por você e declarada; mostre qual e por quê.
- A função do domínio é pura, testável sem servidor, em um módulo novo dashboard/graficos.py (sem importar streamlit). Nada de valores fixos de produto, de raridade nem de PTAX.
- Arquivos que você pode alterar: os dashboard/app*.py das seis telas, e o teste da T-25 para renomear o teste (só o nome); crie dashboard/graficos.py, tests/test_dashboard_graficos.py e docs/evidencias/T-40_acabamento_graficos.txt. Não altere dashboard/p*.py, src/, requirements, ADRs nem specs/tasks.md (marcar a tarefa é do aluno). Se precisar de algo além disso, pare e pergunte.
Mostre um plano em tópicos, sem editar nada, com:
1. Inventário, citando arquivo e linha: para cada uma das seis telas, quais gráficos existem (linha, dispersão, barras, outro), de que dado vêm e como o eixo é definido hoje; quais testes AppTest existem e com que timeout; onde está o teste da T-25 a renomear e o que ele confere de fato. Liste conflitos ou lacunas como perguntas abertas.
2. Assinatura de dashboard/graficos.py (por exemplo, calcular_dominio_y(valores, margem) devolvendo mínimo e máximo, e uma função que monta o gráfico altair a partir de uma tabela longa) e como cada tela a usa, sem mudar os dados que alimentam o gráfico.
3. Testes primeiro (tests/test_dashboard_graficos.py e ajustes de AppTest), sem rede, sem bucket e sem servidor, com a falha antes do código: (a) domínio calculado à mão para uma série; (b) série constante; (c) valores ausentes são ignorados no cálculo do domínio e não viram zero; (d) mais de uma série no mesmo gráfico usa o domínio conjunto; (e) gráfico de barras continua com base em zero; (f) a função não altera as entradas e dá o mesmo resultado duas vezes; (g) AppTest de cada tela roda sem exceção com timeout 120 s e mostra o gráfico.
4. Implemente o mínimo; depois confirme que os valores finais e as tabelas de cada tela são idênticos aos de antes (compare a saída das funções p*.py antes e depois, sem alterá-las) e que os testes existentes continuam passando.
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) domínio fixo em zero; (ii) ausente tratado como zero no cálculo do domínio; (iii) gráfico de barras com domínio ajustado; (iv) domínio calculado só da primeira série. Se alguma não fizer o teste falhar, pare e mostre.
6. python -m py_compile nas telas alteradas, a suíte completa de projeto_final (baseline atual: 346 testes; confirme) e os comandos exatos para abrir cada tela (python -m streamlit run dashboard/<arquivo>.py, a partir de projeto_final). Não deixe servidor rodando. As capturas são minhas.

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Esta mensagem não autoriza leitura nem gravação no bucket; use só a silver local (nunca data_local/silver_t08_*). Não leia nem imprima .env. Não crie requisito novo: o que não estiver em RF-11, RF-12, RF-13, nos ADRs, no AGENTS.md ou nas decisões acima é pergunta aberta. Números sem origem levam "hipótese, validação pendente". Para cada teste, explique na evidência que alteração do código o faria falhar. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos alterados e novos, a falha antes, os testes depois, as mutações com baseline, a comparação antes e depois dos valores de cada tela e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmado, com as respostas: (1) Q1 e Q4 não têm gráfico; teste só que renderizam sem exceção com timeout de 120 s, sem acrescentar gráficos (acrescentar gráfico seria requisito novo; a apresentação é da T-41). (2) Autorizo alterar tests/test_dashboard_q5.py somente para elevar os timeouts existentes do AppTest de 30 s para 120 s, sem mudar nenhuma asserção. Também autorizo alterar tests/test_portfolio_dashboard.py somente para renomear o teste enganoso da T-25 (o nome deve refletir que confere o valor de excesso_sobre_cdi calculado à mão), sem mudar o corpo. (3) Para amplitude zero use a margem mínima proposta, max(|valor| × 0,001; 0,01), declarada como hipótese de apresentação, validação pendente. (4) Mantenha as quatro mutações com baseline do mesmo teste passando; se alguma não falhar, pare e mostre. (5) A comparação antes e depois deve mostrar que as saídas das funções p*.py são idênticas. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Pode executar: testes com a falha antes, código, mutações com baseline, py_compile e suíte (esperado: 346 antes dos novos). Ao terminar, mostre a saída real, liste as perguntas abertas e pare."
2. Autorização do ajuste do teste legado da Q3 (formulário do agente): "Opção escolhida: "Autorizo apenas atualizar o mock e asserção desse teste". Observação: Autorizo alterar tests/test_dashboard_q3.py somente no mock do FakeStreamlit (para capturar altair_chart) e na asserção do gráfico, mantendo a mesma verificação: os dados do gráfico (índice e quantidade de carregados) devem ser comparados com os mesmos valores esperados de antes, extraídos da especificação Altair; não enfraqueça nem remova nenhuma asserção, e não altere mais nada nesse arquivo. Mostre na evidência o diff desse teste e a falha antes da atualização (1 falha, causa: mock captura só line_chart). Se algum outro teste legado das telas precisar de ajuste parecido, pare e pergunte antes. Depois conclua: py_compile, suíte completa, mutações com baseline, comparação antes e depois dos valores, e liste as perguntas abertas."

**Data:** 2026-12-03, prompt às 18h51, confirmação às 18h56 e autorização do teste da Q3 às 19h06 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/graficos.py` (novo), `dashboard/app_p2.py`, `dashboard/app_p3.py`, `dashboard/app_p5.py`, `dashboard/app_carteiras.py`, `tests/test_dashboard_graficos.py` (novo), `tests/test_dashboard_q3.py` (mock e leitura do ponto do gráfico), `tests/test_dashboard_q5.py` (timeouts de 30 s para 120 s), `tests/test_portfolio_dashboard.py` (renomeia o teste da T-25) e `docs/evidencias/T-40_acabamento_graficos.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano, restringiu Q1 e Q4 (sem gráfico) a testes de renderização, autorizou os timeouts da Q5, o renome do teste da T-25 e, depois, a atualização do mock do teste da Q3.
- **Resultado:** o agente criou helpers puros (`calcular_dominio_y`, `grafico_linha`, `grafico_dispersao`, `grafico_barras`) com domínio vertical calculado dos dados (margem de 5% e margem mínima para série constante, hipótese de apresentação, validação pendente), `None` mantido como ausente e barras com base em zero. Mostrou a falha antes do código, quatro mutações com baseline, a comparação das saídas de `p1` a `p5` e da T-25 antes e depois (iguais) e a suíte com 358 passando. A revisão, antes do commit, encontrou pela captura do aluno que o gráfico saiu vazio no navegador: o Altair serializava as datas como objetos (Prompt 56).

Prompt 56 (T-40): datas ISO nos gráficos (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que corrige um defeito da T-40 (specs/tasks.md), os gráficos com domínio vertical calculado. Leia AGENTS.md antes de tudo e siga-o. Regras: nulo não é zero; dia sem coleta é lacuna, nunca preenchida; hipótese é marcada como hipótese; nenhuma regra de cálculo muda; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: dashboard/graficos.py, tests/test_dashboard_graficos.py, tests/test_dashboard_q3.py, dashboard/app_p2.py, dashboard/app_p3.py, dashboard/app_carteiras.py, docs/evidencias/T-40_acabamento_graficos.txt (linha da inspeção da especificação Altair).

[R] Pedido
Defeito confirmado pelo aluno em captura de tela: no painel das carteiras (e, pela mesma função, nas perguntas 2 e 3) o gráfico de linha aparece VAZIO no navegador: o eixo vertical está correto, mas não há linhas nem datas no eixo horizontal. Causa provável, já visível na evidência: grafico_linha monta alt.Data(values=linhas) com datetime.date e o Altair serializa cada data como objeto {'year': 2026, 'month': 11, 'date': 1}, que o Vega-Lite não interpreta como data em valores de dados (ele espera texto ISO, como "2026-11-01"). O AppTest não renderiza o gráfico no navegador, por isso os 358 testes passaram. Confirme a causa lendo o código e a especificação (cite arquivo e linha) e corrija: campos de data (date e datetime) devem ir para os dados do gráfico como texto ISO (date.isoformat()), com o encoding temporal mantido; None continua None; nada mais muda nos dados (copie, não altere as entradas); o domínio vertical e as margens não mudam.
Decisões já tomadas (não as reinterprete):
- Arquivos que você pode alterar: dashboard/graficos.py; tests/test_dashboard_graficos.py (acrescente testes; não enfraqueça os existentes); tests/test_dashboard_q3.py somente no trecho que compara a data do ponto do gráfico (hoje compara o objeto {'year','month','date'}; passa a comparar o texto ISO), mantendo a mesma verificação de índice e de quantidade; e a evidência docs/evidencias/T-40_acabamento_graficos.txt com 2>&1 | tee -a, seção "== Correção das datas do gráfico (03/12/2026) ==". Não altere dashboard/p*.py, as telas app*.py, src/, requirements, ADRs nem specs/tasks.md. Sem pip install: se precisar de uma ferramenta de renderização que não está instalada, não instale; diga o que fica sem prova automática.
- Limite honesto: o AppTest e a especificação JSON não provam o desenho no navegador. A prova visual é a captura de tela do aluno; declare isso na evidência. Se vl-convert-python ou outra ferramenta de renderização JÁ estiver instalada, use-a para renderizar o gráfico em imagem de teste temporária e mostre; se não estiver, não tente instalar.
Mostre um plano em tópicos, sem editar nada, com:
1. Confirmação da causa com arquivo e linha, e quais telas usam grafico_linha com data no eixo X (e se grafico_dispersao ou grafico_barras têm o mesmo problema com datas).
2. Testes primeiro, com a falha antes do código: (a) a especificação de grafico_linha com datas tem, em data.values, o campo de data como texto ISO igual a date.isoformat(); (b) datetime também vira texto ISO; (c) nenhum valor em data.values é dict (nenhum objeto aninhado) para os campos de data; (d) None continua None; (e) as entradas não são alteradas e o resultado é repetível; (f) o domínio vertical continua o mesmo de antes (valores calculados à mão).
3. Implemente o mínimo; ajuste o teste da Q3 como autorizado; rode a suíte completa (baseline: 358 testes; confirme).
4. Mutação em cópia temporária fora do repositório, com baseline do mesmo teste passando: remover a conversão ISO. O teste deve falhar. Se não falhar, pare e mostre.
5. py_compile e o comando exato para abrir app_carteiras.py, app_p2.py e app_p3.py (a partir de projeto_final), para o aluno conferir a captura; não deixe servidor rodando.

[A] Ajustes
Sem git commit nem git push; proponha a mensagem no formato tipo(T-xx): descrição [RF-yy] (um commit para código e testes e outro para a evidência). Sem bucket, sem ler .env. Não afirme falha que você não mostrou; não declare que o gráfico "aparece" sem prova: diga que a conferência visual é do aluno. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a mutação com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Opção escolhida: "Confirmo; pode executar o plano". Observação: Confirmado. Mantenha a mutação (remover a conversão ISO) com baseline do mesmo teste passando; se não falhar, pare e mostre. Não afirme que o gráfico "aparece": registre na evidência que a conferência visual é do aluno. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-03, prompt às 19h15 e confirmação às 19h19 (Brasília); início aproximado
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/graficos.py`, `tests/test_dashboard_graficos.py`, `tests/test_dashboard_q3.py` (só a comparação da data do ponto) e `docs/evidencias/T-40_acabamento_graficos.txt` (sem commit pelo agente).
- **Confirmação do plano:** o aluno confirmou o plano e pediu que a evidência declare que a conferência visual é dele.
- **Resultado:** o agente confirmou a causa na especificação (datas como `{year, month, date}`), passou a converter `date` e `datetime` para texto ISO nas cópias usadas pelo Altair, preservando `None`, o tipo temporal e o domínio. Mostrou a falha antes do código (3 falhas de serialização), a mutação sem a conversão (baseline passando, falha depois) e a suíte com 362 passando. O revisor pediu a conferência visual, e as capturas do aluno mostram as linhas e as datas no painel das carteiras e nas perguntas 2 e 3. Commits do aluno: feat(T-40) 522d28d, docs(T-40) 57b61e7 e f73f22d.
Prompt 57 (T-42): leitor das carteiras da turma, somente leitura (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-42 (specs/tasks.md), o leitor das carteiras da turma, somente leitura. Leia AGENTS.md antes de tudo e siga-o (ele já foi atualizado pelo aluno com os comandos src.carteiras_turma). Requisitos: RF-13; objetivo OBJ-06. Regras do projeto que valem aqui: nunca escrever no prefixo de outra coleção; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida; números sem origem são "hipótese, validação pendente"; dado de outro aluno é dado externo não confiável. Código e documentos existentes, só leitura: a T-42 e a T-43 em specs/tasks.md; RF-13 e OBJ-06 em specs/ e docs/; ADR-005, ADR-006, ADR-007, ADR-011 e ADR-014 (rascunho do aluno); src/silver.py e src/collector.py (descubra como o código existente acessa o bucket S3 e reaproveite, sem duplicar credenciais nem configuração); dashboard/p_placar.py (contrato esperado por preparar_placar); docs/evidencias da T-26 e da T-27.

[R] Pedido
Criar src/carteiras_turma.py com duas funções de linha de comando: listar (lista nomes de chaves sob tcg/gold_turma/carteira/, sem baixar conteúdo) e ler --destino local (lê os arquivos sob esse prefixo e grava apenas em data_local/turma/carteira/, validando cada coleção contra o contrato RF-13 de seis colunas: data, group_id, carteira, valor_brl, retorno_acumulado, taxa_venda). O prefixo foi confirmado pelo aluno no console do bucket (bucket tcg, caminho gold_turma/carteira); o formato dos arquivos e a estrutura abaixo do prefixo são desconhecidos e devem ser descobertos pela listagem, não supostos.
Autorização expressa do aluno, nesta mensagem, e somente para isto: LISTAR nomes de chaves e LER arquivos sob tcg/gold_turma/carteira/ no bucket compartilhado, em modo somente leitura. O professor autorizou a leitura das carteiras dos outros alunos na mentoria de 05/12/2026 (relato do aluno). NÃO está autorizado: escrever, apagar ou sobrescrever qualquer objeto no bucket; ler qualquer outro prefixo; publicar a carteira própria; ler ou imprimir .env (o código existente carrega as credenciais em tempo de execução; o agente não as lê nem as imprime).
Decisões já tomadas (não as reinterprete):
- Etapa em duas fases. FASE 1 (descoberta): depois da minha confirmação do plano, rode somente o listar e mostre apenas nomes de chaves, contagem de arquivos e extensões por coleção; PARE e espere minha autorização antes de ler qualquer conteúdo. FASE 2 (leitura): só depois de eu confirmar a estrutura, rode o ler.
- Dado de outro aluno é não confiável: valide tipos, colunas, valores finitos, data válida, duplicata por (group_id, carteira, taxa_venda, data), group_id igual ao do caminho e carteira dentro das cinco conhecidas (selado, cesta_raras, propria, dolar, cdi). Coleção com contrato inválido não derruba a leitura nem vira zero: entra num relatório de cobertura com o motivo, e as demais continuam. Não corrija nem complete dados dos outros.
- Privacidade e repositório: o conteúdo lido fica só em data_local/turma/carteira/ (fora do Git). Na evidência e no relatório mostre apenas group_ids, nomes de colunas, contagens de linhas, intervalo de datas e motivos de invalidez; NÃO cole valores de carteira de outros alunos. Não ponha nada de data_local/ em commit.
- Proteção contra escrita: o módulo não deve conter nenhum caminho de código que escreva no bucket (sem put, delete nem copy); acrescente um teste que prove que uma tentativa de escrita levanta erro (use um fake de bucket que falha em qualquer escrita).
- Nada de pip install nem alteração de requirements. Sem rede nos testes: use fake de bucket e diretórios temporários.
Mostre um plano em tópicos, sem editar nada e sem acessar o bucket, com:
1. Leia antes e responda citando arquivo e linha: (a) o que a T-42 e a T-43 pedem; (b) como o código existente acessa o S3 (classe, configuração, variáveis de ambiente, timeouts), e o que dá para reaproveitar somente para leitura; (c) o contrato RF-13 e o que preparar_placar espera na entrada; (d) conflitos ou lacunas entre RF-13, T-42, T-26 e o código. Não resolva conflitos: liste como perguntas abertas.
2. Estrutura e assinaturas de src/carteiras_turma.py (funções puras de validação testáveis sem rede, camada fina de leitura do bucket, CLI com os subcomandos listar e ler) e o formato do relatório de cobertura.
3. Testes primeiro em tests/test_carteiras_turma.py, sem rede e sem bucket real, mostrando a falha antes do código. Cada teste deve falhar se a regra for removida, com fixtures discriminantes: contrato válido; coluna ausente; tipo errado; valor_brl nulo (fica nulo, nunca zero); valor não finito; data inválida; duplicata; group_id diferente do caminho; carteira desconhecida; uma coleção inválida não derruba as outras; escrita no bucket recusada; a leitura grava só no diretório local; a função não altera entradas e dá o mesmo resultado duas vezes; o relatório não contém valores de carteira.
4. Implemente o mínimo para os testes passarem (a FASE 1 só depois da confirmação do plano; a FASE 2 só depois da minha autorização da estrutura).
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) aceitar escrita no bucket; (ii) tratar valor nulo como zero; (iii) aceitar group_id diferente do caminho; (iv) uma coleção inválida derrubar a leitura; (v) gravar fora de data_local/turma/carteira/. Se alguma mutação não fizer o teste falhar, pare e mostre.
6. Depois da FASE 2: relatório de cobertura real por coleção (group_id, arquivos, linhas, carteiras presentes, intervalo de datas, motivos de invalidez), py_compile e a suíte completa de projeto_final (baseline atual: 362 testes; confirme).

[A] Ajustes
Crie somente arquivos novos: src/carteiras_turma.py, tests/test_carteiras_turma.py e docs/evidencias/T-42_carteiras_turma.txt. Não altere arquivos existentes de src/, dashboard/, testes existentes, workflows, requirements, ADRs, AGENTS.md nem specs/tasks.md (marcar a tarefa é do aluno). Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy], código e testes em um commit e a evidência em outro. Não crie requisito novo: o que não estiver nos RF, ADRs, AGENTS.md ou nas decisões acima é pergunta aberta; as perguntas abertas serão registradas por mim em ADR depois. Números sem origem levam "hipótese, validação pendente". Use indexação direta e nunca trate ausente como zero. Para cada teste, explique na evidência que alteração do código o faria falhar. Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo ou acessar o bucket.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos novos, a falha antes, os testes depois, a listagem da FASE 1 (e parada), e, após minha autorização, a FASE 2, as mutações com baseline, a cobertura real e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (14h47): Confirmado, com as decisões abaixo. (1) Nulos: somente valor_brl e retorno_acumulado aceitam nulo (preservado como nulo, nunca zero); data, group_id, carteira e taxa_venda são obrigatórios; taxa_venda deve ser número finito entre 0 e 1. (2) A unidade de validação é a coleção: qualquer linha inválida torna a coleção inteira inválida para consumo, com o motivo no relatório; não aceite linhas parciais nem corrija dados de outros alunos. (3) Guarde os bytes originais lidos em data_local/turma/carteira/bruto/ (somente para auditoria) e as linhas validadas e normalizadas em data_local/turma/carteira/validas/; apenas validas/ é a entrada da T-43. Nada disso vai para o Git. (4) FASE 1: rode somente o listar e mostre nomes de chaves, contagem de arquivos e extensões por coleção; PARE e espere minha autorização antes de ler qualquer conteúdo. (5) Registre como perguntas abertas para ADR: formato e organização dos objetos descobertos, nulabilidade além de valor_brl, política de coleção inválida e contrato sem perda_maxima. Mantenha as cinco mutações com baseline do mesmo teste passando; se alguma não falhar, pare e mostre. Se algum ajuste exigir mudar algo além do que descrevi, pare e pergunte. Sem pip install, sem ler .env, sem git commit nem git push, sem escrita no bucket. Pode executar: testes com a falha antes, o módulo, a FASE 1 e parar. Ao terminar a FASE 1, mostre a saída real, liste as perguntas abertas e pare.
2. Autorização da correção do prefixo (15h04): Autorização expressa do aluno, na mesma mensagem: LISTAR somente nomes de chaves, sem ler conteúdo, no mesmo local autorizado. Correção do prefixo: no console do bucket o caminho é bucket "tcg", pasta "gold_turma/carteira/". O nome do bucket não faz parte da chave; as chaves existentes do projeto começam em "raw/tcgplayer/...". Portanto o prefixo de chave a listar é "gold_turma/carteira/" dentro do bucket configurado. (1) Confirme, lendo o código, como o módulo montou o prefixo na listagem que retornou 0 e corrija para o prefixo de chave "gold_turma/carteira/" sem repetir o nome do bucket. Mostre o diff. (2) Rode de novo somente o listar e mostre nomes de chaves, contagem de arquivos e extensões por coleção. (3) Diferencie, na saída, "listagem vazia" de "erro de acesso ou permissão" (mostre o código de status ou a exceção sem imprimir credenciais) e mostre o nome do bucket configurado, que não é segredo. (4) Se ainda vier vazio, NÃO liste outros prefixos nem a raiz do bucket (fora da autorização): pare e reporte o que viu. (5) Não leia conteúdo de nenhum arquivo; PARE depois da listagem e espere minha autorização da FASE 2. Sem escrita no bucket, sem ler .env, sem pip install, sem git commit nem git push.
3. Autorização da fase 2, leitura e gravação local (15h09): Autorização expressa do aluno, na mesma mensagem, para a FASE 2: LER os 9 arquivos .parquet sob "gold_turma/carteira/" no bucket tcg, em modo somente leitura, gravando apenas em data_local/turma/carteira/ (bruto/ e validas/). Antes de ler, mostre os nomes completos das 9 chaves (apenas nomes). Condições: (1) Para group_id 23473, que tem 2 arquivos, NÃO una nem escolha um deles: valide cada arquivo separadamente, reporte o nome, as colunas, os tipos, o número de linhas e o intervalo de datas de cada um, e trate a coleção como ambígua (fora de validas/) até eu decidir; registre como pergunta aberta. (2) Para os demais, valide contra o contrato RF-13 conforme as decisões já confirmadas (coleção inteira inválida se qualquer linha for inválida; nulo só em valor_brl e retorno_acumulado; taxa_venda finita entre 0 e 1; group_id igual ao do caminho; carteira entre as cinco conhecidas). Se as colunas ou os tipos dos arquivos reais divergirem do contrato, não adapte nem renomeie nada: reporte a divergência por coleção (colunas esperadas, colunas encontradas, tipos) e deixe a coleção fora de validas/. (3) No relatório e na evidência mostre apenas group_id, nomes das chaves, colunas, tipos, contagem de linhas, intervalo de datas, carteiras presentes e motivos de invalidez; NÃO cole valores de carteira. (4) Depois da leitura, rode as cinco mutações com baseline do mesmo teste passando, o py_compile e a suíte completa (baseline: 362; confirme), acrescente tudo à evidência com tee -a, liste as perguntas abertas e pare. Sem escrita no bucket, sem outros prefixos, sem ler .env, sem pip install, sem git commit nem git push.

**Data:** 2026-12-05, prompt às 14h36, confirmação do plano às 14h47, autorizações às 15h04 e 15h09 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/carteiras_turma.py` (novo), `tests/test_carteiras_turma.py` (novo) e `docs/evidencias/T-42_carteiras_turma.txt` (novo), sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou o plano e autorizou a leitura somente leitura do prefixo de carteiras da turma no bucket, com gravação apenas em `data_local/turma/carteira/`.
- **Resultado:** o agente criou o leitor (`listar_chaves`, `validar_colecao`, `ler_carteiras_turma` e a CLI `listar` e `ler --destino local`), com validação atômica por coleção contra as seis colunas do RF-13. A primeira listagem veio vazia porque o prefixo repetia o nome do bucket (`tcg/gold_turma/carteira/`); corrigido para `gold_turma/carteira/`, listou 9 arquivos `.parquet` de 8 grupos. A releitura deixou cinco coleções válidas, e as demais ficaram de fora por colunas extras e por arquivo vazio, o que levou ao Prompt 58.

Prompt 58 (T-42): colunas extras e arquivo vazio (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que ajusta a T-42 (specs/tasks.md), o leitor das carteiras da turma, somente leitura. Leia AGENTS.md antes de tudo e siga-o. Regras: dado de outro aluno é externo e não confiável; nulo não é zero; nada de escrita no bucket; hipótese é marcada como hipótese, validação pendente; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/carteiras_turma.py, tests/test_carteiras_turma.py, docs/evidencias/T-42_carteiras_turma.txt (seções de cobertura e de perguntas abertas).

[R] Pedido
Duas decisões do aluno (mentoria de 05/12/2026 e confirmação de hoje) mudam a validação:
1. Colunas extras são PERMITIDAS. Hoje validar_colecao e _motivos_esquema_parquet tratam colunas extras como inválidas (coleções 23237 e 24325 ficaram de fora por dias_preco_carregado, excesso_cdi e perda_maxima). Mude para: as seis colunas do RF-13 (data, group_id, carteira, valor_brl, retorno_acumulado, taxa_venda) devem existir com tipos compatíveis; colunas além delas são ignoradas na saída normalizada (validas/ só com as seis), mas listadas no relatório como colunas_extras_ignoradas por arquivo. Coluna ausente, tipo errado e as demais regras de validação continuam invalidando a coleção. Valores das colunas extras não são usados nem copiados para validas/ (dado não contratado; nenhum cálculo do projeto depende deles).
2. Arquivo vazio (0 linhas) é IGNORADO e relatado ("arquivo vazio ignorado"), e deixa de tornar a coleção ambígua. Regra para a coleção: depois de descartar os arquivos vazios, se restar exatamente um arquivo não vazio e ele for válido, a coleção é válida e usa esse arquivo; se restar mais de um arquivo não vazio, a coleção continua ambígua e fora de validas/ (não una nem escolha); se não restar nenhum, a coleção é inválida por "coleção sem linhas". Declare essa regra no relatório e na evidência como "hipótese, validação pendente" (caso da coleção 23473: carteira-2026-12-02.parquet com 0 linhas e carteira.parquet com 10 linhas).
Decisões já tomadas (não as reinterprete):
- Autorização expressa do aluno, nesta mensagem: reler os arquivos sob "gold_turma/carteira/" no bucket tcg, SOMENTE LEITURA, gravando apenas em data_local/turma/carteira/ (bruto/ e validas/), para refazer a validação com as regras novas. Não está autorizado: escrever no bucket, ler outro prefixo, publicar a carteira própria, ler ou imprimir .env.
- Arquivos que você pode alterar: src/carteiras_turma.py e tests/test_carteiras_turma.py (arquivos da T-42, inclusive os testes que hoje afirmam que coluna extra invalida a coleção ou que arquivo vazio gera ambiguidade, que passam a afirmar as regras novas, explicando na evidência cada mudança de asserção); acrescente à evidência docs/evidencias/T-42_carteiras_turma.txt com 2>&1 | tee -a a seção "== Ajuste: colunas extras e arquivo vazio (05/12/2026) ==". Não altere outros arquivos, requirements, AGENTS.md, ADRs nem specs/tasks.md. Sem pip install.
- Privacidade: na evidência e no relatório mostre apenas group_id, nomes de chaves, colunas, tipos, contagens, intervalos de datas, carteiras presentes e motivos; nenhum valor de carteira.
Mostre um plano em tópicos, sem editar nada e sem acessar o bucket, com:
1. Onde, no código atual, as colunas extras e o arquivo vazio são tratados (arquivo e linha) e quais testes mudam de asserção.
2. Testes primeiro, mostrando a falha antes do código: (a) coluna extra é aceita, ignorada na saída normalizada e listada em colunas_extras_ignoradas; (b) coluna contratual ausente continua invalidando; (c) tipo errado continua invalidando; (d) arquivo vazio mais um arquivo válido não vazio gera coleção válida com o relatório do vazio ignorado; (e) dois arquivos não vazios continuam ambíguos e fora de validas/; (f) só arquivos vazios gera coleção inválida; (g) valores das colunas extras não aparecem em validas/ nem no relatório; (h) a função não altera entradas e é repetível.
3. Implemente o mínimo; depois, e somente depois da minha confirmação do plano, rode de novo "python -m src.carteiras_turma ler --destino local" e mostre a cobertura por coleção (esperado, a conferir e não a assumir: as sete coleções válidas e 23473 conforme a regra nova).
4. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) voltar a rejeitar coluna extra; (ii) contar arquivo vazio como ambiguidade; (iii) aceitar dois arquivos não vazios sem ambiguidade (união silenciosa); (iv) copiar colunas extras para validas/. Se alguma não falhar, pare e mostre.
5. py_compile e a suíte completa de projeto_final (baseline atual: 394 testes; confirme).

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit, evidência em outro). Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo ou acessar o bucket.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a releitura com a cobertura real, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano: "Confirmo o plano e autorizo a edição somente de src/carteiras_turma.py, tests/test_carteiras_turma.py e o append em docs/evidencias/T-42_carteiras_turma.txt (seção "== Ajuste: colunas extras e arquivo vazio (05/12/2026) =="). Decisões: (1) colunas extras aceitas e ignoradas, listadas em colunas_extras_ignoradas por arquivo, sem copiar seus valores para validas/ nem para o relatório; (2) arquivo vazio ignorado e relatado, regra de zero/um/vários não vazios como "hipótese, validação pendente". Primeiro escreva os testes e mostre a falha; depois implemente o mínimo. Autorizo a releitura SOMENTE LEITURA do prefixo gold_turma/carteira/ no bucket tcg, gravando apenas em data_local/turma/carteira/, depois dos testes passarem. Sem escrita no bucket, sem outro prefixo, sem ler .env. Na evidência mostre só group_id, chaves, colunas, tipos, contagens, datas e motivos, nenhum valor. Faça as quatro mutações com baseline, py_compile e a suíte completa. Sem commit nem push."

**Data:** 2026-12-05, prompt às 15h35 e confirmação do plano às 15h38 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/carteiras_turma.py`, `tests/test_carteiras_turma.py` e `docs/evidencias/T-42_carteiras_turma.txt` (seção "Ajuste: colunas extras e arquivo vazio"), sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou o plano, autorizou a edição só desses três arquivos e a releitura somente leitura do mesmo prefixo.
- **Resultado:** colunas extras passaram a ser aceitas, ignoradas e listadas em `colunas_extras_ignoradas`; arquivo vazio passou a ser ignorado e relatado (regra de zero, um ou vários não vazios, hipótese, validação pendente). Mostrou 4 testes falhando antes do código, 36 da T-42 passando, quatro mutações mortas com baseline passando, `py_compile` e a suíte com 398 passando (baseline 394). A releitura deu sete coleções válidas (23473, 24073, 24269, 24325, 24380, 24541, 24688), com o arquivo vazio de 23473 ignorado. A 23237 continua fora por 16 linhas com nome de carteira desconhecido; o aluno decidiu mantê-la como lacuna declarada, sem mudar regra. Commits do aluno: fix(T-42) 833bc33, docs(T-42) 1381798 e 337ec8a.
Prompt 59 (T-43): placar real da turma, cada coleção no seu período (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-43 (specs/tasks.md), o placar real da turma na tela. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-12, RF-13 (confira a linha da T-43 em specs/tasks.md e os ADRs 006, 007, 011 e 014). Regras do projeto que valem aqui: dado de outro aluno é externo e não confiável; nulo não é zero; dia sem coleta é lacuna declarada, nunca preenchida; hipótese é marcada como hipótese, validação pendente; nenhuma regra de cálculo existente muda; não crie requisito novo. Código e documentos existentes, só leitura salvo o que o pedido autorizar: dashboard/p_placar.py, dashboard/app_placar.py, dashboard/p_carteiras.py, dashboard/app_carteiras.py, dashboard/graficos.py, dashboard/common.py, src/carteiras_turma.py, tests/test_class_leaderboard.py, tests/test_carteiras_turma.py, docs/evidencias/T-26_*.txt e T-42_*.txt.

[R] Pedido
A T-26 construiu o placar com indicadores (selado vs cdi, cesta_raras vs dolar, perda máxima por carteira) mas sem dados reais da turma. A T-42 já gravou, somente local, as carteiras normalizadas de sete coleções válidas em data_local/turma/carteira/validas/group_id=N/carteiras.json (23473, 24073, 24269, 24325, 24380, 24541, 24688; a 23237 ficou como lacuna declarada). Faça a tela do placar mostrar a carteira própria (group_id 23651, vinda do cálculo local já existente do painel das carteiras) junto com as coleções da turma lidas desses arquivos.
Decisões já tomadas pelo aluno (não as reinterprete):
- Período: cada coleção é calculada sobre o PRÓPRIO período, do primeiro ao último dia que ela tem. Não use interseção de datas entre coleções (ela é vazia: os períodos diferem). A tela mostra, por coleção, o período (primeira e última data) e o número de dias, e um aviso fixo de que os períodos são diferentes e por isso os indicadores não são comparáveis em condições iguais. Esse aviso e a escolha do período próprio são "hipótese de apresentação, validação pendente".
- Sem ranking nem ordenação por desempenho: ordene por group_id (a carteira própria destacada). Ranking entre períodos diferentes seria requisito novo; registre a pergunta em perguntas abertas, não implemente.
- Os indicadores usam as funções existentes de dashboard/p_placar.py (preparar_placar, calcular_perda_maxima etc.), sem alterar suas regras. Se uma coleção não tem uma carteira necessária para um indicador, o indicador fica ausente (não zero) com o motivo na tela. Datas de uma coleção sem coleta ficam como lacuna; nada de preencher.
- A tela lê SOMENTE arquivos locais: data_local/turma/carteira/validas/ e o cálculo local da carteira própria. Esta tarefa NÃO autoriza nenhum acesso ao bucket, nem leitura nem escrita; ler_bucket e publicar_bucket seguem recusando. Não leia nem imprima .env. Se validas/ não existir ou estiver vazio, a tela mostra a mensagem de ausência, sem exceção e sem dados inventados.
- Privacidade: mostre group_id e indicadores; sem nomes de alunos.
- Arquivos que você pode alterar: dashboard/p_placar.py (acrescentar funções puras; não mudar o comportamento das existentes), dashboard/app_placar.py, tests/test_class_leaderboard.py (somente acrescentar testes) e, se precisar, um novo tests/test_placar_real.py; crie docs/evidencias/T-43_placar_real.txt. Não altere src/, requirements, ADRs, AGENTS.md nem specs/tasks.md (marcar a tarefa é do aluno). Sem pip install. Se precisar de algo além disso, pare e pergunte.
Mostre um plano em tópicos, sem editar nada, com:
1. Inventário, citando arquivo e linha: o que preparar_placar e app_placar.py recebem hoje; o formato de carteiras.json em validas/ (leia a estrutura de UM arquivo e mostre só chaves e tipos, nenhum valor) e como convertê-lo para a entrada do placar; de onde vem a carteira própria e em que formato; o que a lacuna do período diferente exige. Conflitos e lacunas como perguntas abertas.
2. Assinatura das funções puras novas (por exemplo, carregar_colecoes_locais(raiz), periodo_da_colecao(...), montar_placar_real(propria, colecoes)) e como a tela as usa.
3. Testes primeiro, sem rede, sem bucket, com dados sintéticos, com a falha antes do código: (a) período por coleção é o próprio, calculado à mão para duas coleções com períodos diferentes; (b) nenhuma interseção de datas é usada (duas coleções sem dias em comum ainda geram indicadores); (c) coleção sem uma carteira necessária deixa o indicador ausente, não zero, com motivo; (d) lacunas de data não são preenchidas; (e) saída ordenada por group_id, carteira própria marcada; (f) pasta validas/ ausente ou vazia gera a mensagem, sem exceção; (g) o aviso de períodos diferentes aparece na tela e o período de cada coleção é exibido; (h) nenhuma chamada de bucket (o cliente S3 não é criado; teste com espião); (i) entradas não são alteradas e o resultado é repetível; (j) AppTest da tela roda sem exceção com timeout 120 s.
4. Implemente o mínimo; depois confirme que as saídas existentes de preparar_placar e dos indicadores da T-26 são idênticas para a mesma entrada (compare antes e depois, sem alterá-las) e que a suíte existente passa.
5. Rode a tela de verdade sobre data_local/turma/carteira/validas/ (apenas local) e mostre, sem imprimir valores de carteira, o número de coleções carregadas, o período e os dias de cada uma e quais indicadores ficaram ausentes e por quê.
6. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) calcular só o período comum a todas as coleções; (ii) indicador ausente tratado como zero; (iii) remover o período e o aviso da saída; (iv) incluir no placar uma coleção que a T-42 marcou como inválida. Se alguma não fizer o teste falhar, pare e mostre.
7. py_compile nos arquivos alterados, a suíte completa de projeto_final (baseline: 398 testes; confirme) e o comando exato para abrir a tela (python -m streamlit run dashboard/app_placar.py, a partir de projeto_final). Não deixe servidor rodando. A captura é minha.

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit, evidência em outro). Grave as saídas com 2>&1 | tee -a em arquivo novo, sem sobrescrever evidência existente. Para cada teste, explique na evidência que alteração do código o faria falhar. Números sem origem levam "hipótese, validação pendente". Não afirme falha que você não mostrou; não declare sucesso sem a saída real; não diga que a tela "aparece" bem: a conferência visual é do aluno. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos, citando arquivo, linha e nome do teste; depois da confirmação, os arquivos alterados e novos, a falha antes, os testes depois, a execução local sobre validas/, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (19h24): "Confirmo o plano. Respostas: (1) a atualização do texto de T-43 e ADR-014 sobre "período comum" NÃO faz parte desta tarefa (não altere ADR nem specs/tasks.md); registre apenas como pergunta aberta na evidência. (2) Ranking entre períodos diferentes: só pergunta para ADR, sem implementação. (3) Use aviso genérico de que coleções inválidas ou ausentes não participam, sem nomear grupos e sem nenhuma outra fonte; o escopo é só validas/ e a carteira própria. Autorizo a edição somente de dashboard/p_placar.py (só acrescentar funções), dashboard/app_placar.py, tests/test_class_leaderboard.py (só acrescentar), um novo tests/test_placar_real.py se precisar, e a criação de docs/evidencias/T-43_placar_real.txt. Autorizo a execução local sobre data_local/turma/carteira/validas/ e a silver local, sem valores de carteira na saída. Sem bucket, sem ler .env, sem pip install, sem git commit nem git push. Testes primeiro com a falha antes do código; mantenha as quatro mutações com baseline do mesmo teste passando (se alguma sobreviver, pare e mostre); compare antes e depois as saídas existentes de preparar_placar e dos indicadores da T-26; py_compile e suíte completa (baseline 398). Se algo exigir mudar além do que descrevi, pare e pergunte. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."
2. Autorização do ajuste dos testes de tela legados (19h28): "Autorizo ajustar somente as asserções dos dois testes de tela obsoletos em tests/test_class_leaderboard.py (os que esperam placar da turma indisponível e período comum local), para o comportamento da T-43 (coleções reais de validas/, período próprio por coleção, aviso de períodos diferentes). Não enfraqueça nem remova nenhuma verificação: cada asserção antiga deve virar uma asserção equivalente do comportamento novo. Não altere os testes de lógica existentes nem mais nada nesse arquivo além de acrescentar os testes novos. Mostre na evidência o diff desses dois testes e a falha antes da atualização, com a causa. Se algum outro teste legado precisar de ajuste parecido, pare e pergunte antes."

**Data:** 2026-12-05, prompt às 16h05, confirmação do plano às 19h24 e autorização dos testes legados às 19h28 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `dashboard/p_placar.py` (funções novas), `dashboard/app_placar.py`, `tests/test_class_leaderboard.py` (duas asserções legadas atualizadas), `tests/test_placar_real.py` (novo) e `docs/evidencias/T-43_placar_real.txt` (novo), sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou o plano, deixou a atualização do texto de T-43 e ADR-014 para depois, manteve o ranking como pergunta, escolheu o aviso genérico de coleções inválidas e, depois, autorizou o ajuste das duas asserções legadas da tela.
- **Resultado:** o agente criou `carregar_colecoes_locais`, `periodo_da_colecao` e `montar_placar_real` (período próprio por coleção, ordem por group_id, carteira própria marcada, indicador ausente com motivo e sem zero) e adaptou a tela com aviso de períodos diferentes. Mostrou 11 testes falhando antes do código, quatro mutações mortas com baseline passando e saídas da T-26 idênticas (hashes iguais). A execução local carregou 7 coleções da turma mais a 23651, cada uma no seu período. A suíte fechou com 408 passando e 1 falha no teste de credenciais, causada por `src/carteiras_turma.py` (T-42, variável `token`), corrigida em separado (64640a5) e chegando a 409 passando. As capturas do aluno conferiram aviso, cobertura e indicadores ausentes. Pendências: "None" nas tabelas (T-41) e perda máxima com 1 dia (pergunta aberta). Commits do aluno: feat(T-43) a0beb04, docs(T-43) ceab377 e 67cea25.
Prompt 60 (T-44): silver e gold no bucket, só no prefixo próprio (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-44 (specs/tasks.md), silver e gold no bucket, só no prefixo próprio. Leia AGENTS.md antes de tudo e siga-o, em especial as regras de bucket, de prefixo e de autorização expressa. Requisitos: RF-02, RF-13 (confira a linha da T-44 em specs/tasks.md e os ADRs 009, 010, 013 e 014, itens 1.4, 1.10 e 3.8). Regras do projeto que valem aqui: o raw é imutável; silver e gold são derivados; nunca escrever em prefixo de outra coleção; nunca apagar objeto; credenciais nunca são impressas, lidas de .env por você nem gravadas em arquivo; hipótese é marcada como hipótese, validação pendente; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/pipeline.py, src/silver.py, src/gold.py, src/collector.py, src/carteiras_turma.py, tests/test_pipeline.py, tests/test_prefix_isolation.py, tests/test_silver_prefix.py, tests/test_silver_retro_catalog.py, docs/evidencias/T-27_pipeline.txt e T-39_coleta_madrugada.txt.

[R] Pedido
Hoje o bucket tcg tem só o raw de group_id=23651; a silver e a gold existem apenas em data_local/. O raw local cobre só 31/10 a 13/11, então a silver local e a gold local estão incompletas em relação ao bucket. O aluno decidiu: ler o raw do bucket (somente leitura) e gravar silver e gold no bucket, só sob o prefixo da coleção própria. Hoje src/pipeline.py recusa --fonte s3 e --destino s3 (T-27), e src.silver já tem um modo s3 (veja a linha de comando da silver no AGENTS.md). A gold hoje é um arquivo DuckDB gerado por gold.build.
Decisões já tomadas (não as reinterprete):
- Fonte: raw do bucket, prefixo exato do raw de group_id=23651 (confirme o prefixo exato por listagem, sem repetir o nome do bucket na chave: erro que já tivemos na T-42). Destino: o prefixo de silver e o de gold de group_id=23651 que o layout do projeto já define (AGENTS.md, ADR-009, ADR-010, specs/plan.md); se o layout não definir o prefixo da gold, PARE e proponha as opções no plano, sem escolher sozinho.
- Padrão é simular; gravar exige --gravar (já é a regra do pipeline). Escrita no bucket exige, além disso, autorização expressa do aluno em mensagem própria depois do plano e da simulação; esta mensagem NÃO autoriza escrita. Esta mensagem autoriza somente: listar e ler (GetObject) objetos sob o prefixo do raw próprio; gravar só em data_local/ e em diretório temporário para a simulação.
- Proibido: qualquer escrita no raw; qualquer escrita fora do prefixo próprio de silver e gold; delete_object ou qualquer remoção; sobrescrever objeto existente (liste os destinos antes; se algum já existir, pare e mostre); ler outro prefixo de outra coleção; ler, imprimir ou gravar credenciais ou o conteúdo de .env (use collector.get_s3(), como a T-42).
- Arquivos que você pode alterar: src/pipeline.py (permitir fonte e destino s3 sob as guardas acima, sem relaxar nenhuma outra) e tests/test_pipeline.py (acrescentar testes; os testes existentes que afirmam que s3 é recusado passam a afirmar a recusa SEM --gravar e SEM a confirmação nova, explicando na evidência cada mudança de asserção). Crie tests/test_pipeline_s3.py e docs/evidencias/T-44_silver_gold_bucket.txt. Altere src/silver.py ou src/gold.py somente se for indispensável e mostre no plano o porquê; sem requirements, sem pip install, sem ADRs, sem AGENTS.md, sem specs/tasks.md.
- Privacidade e tamanho: na evidência mostre só chaves, contagens, tamanhos e tipos; nenhum valor de preço, de carteira ou de outro aluno.
Mostre um plano em tópicos, sem editar nada e sem acessar o bucket, com:
1. Inventário, citando arquivo e linha: como o pipeline decide fonte e destino hoje e onde recusa s3; como src.silver trata s3 (prefixos, chaves, formato Parquet); como gold.build grava (formato, caminho) e que opções existem para persistir a gold no bucket (um arquivo DuckDB como objeto ou Parquet por tabela), com sua recomendação e o motivo; quais testes de prefixo e de isolamento já protegem as chaves; qual é o prefixo exato do raw, da silver e da gold próprios. Conflitos e lacunas como perguntas abertas.
2. Desenho das guardas: função pura que valida cada chave de destino (só sob o prefixo próprio de silver e gold, nunca sob raw, nunca de outro group_id), flag explícita de confirmação de escrita no s3 além de --gravar, política de objeto existente (parar), verificação de ordem (nada é escrito antes de a lista completa de destinos ser validada), e como a gold local e a do bucket ficam consistentes (mesma derivação).
3. Testes primeiro, com armazenamento falso, sem rede e sem bucket real, com a falha antes do código: (a) simulação não chama put_object; (b) toda chave de destino está sob o prefixo próprio; (c) chave sob raw ou sob outro group_id é recusada antes de qualquer escrita; (d) objeto de destino já existente faz parar sem escrever nada; (e) sem --gravar ou sem a confirmação de escrita não há escrita; (f) delete_object nunca é chamado; (g) segunda execução com os mesmos dados não escreve nada novo (ou para por objeto existente, conforme a política); (h) entradas não são alteradas; resultado repetível; (i) a leitura do raw só usa o prefixo do raw próprio.
4. Implemente o mínimo; depois, e somente depois da minha confirmação do plano, execute a FASE 1 (somente leitura): liste o raw próprio no bucket (chaves, contagem, primeira e última data, lacunas), baixe-o para um diretório temporário fora do repositório e rode a simulação da reconstrução, mostrando as chaves de silver e gold que seriam gravadas, as contagens de linhas por tabela e a lista de destinos já existentes (esperado: nenhum, a conferir e não assumir). PARE aí e espere minha autorização expressa para a FASE 2.
5. FASE 2 (só depois da minha autorização expressa, que virá em mensagem própria e listará os prefixos): gravar, reler o que foi gravado (lista de chaves, contagens, tipos, comparação com a simulação) e repetir o comando para provar que não muda nada. Sem apagar nada. Não deixe processos em segundo plano.
6. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) permitir chave sob o raw; (ii) permitir chave de outro group_id; (iii) escrever sem --gravar; (iv) chamar delete_object ao encontrar objeto existente; (v) sobrescrever objeto existente. Se alguma não falhar, pare e mostre.
7. py_compile e a suíte completa de projeto_final (baseline atual: 409 testes; confirme).

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit, evidência em outro). Grave as saídas com 2>&1 | tee -a em arquivo novo. Para cada teste, explique na evidência que alteração do código o faria falhar. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo ou acessar o bucket.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a FASE 1 com listagem e simulação, e então pare e aguarde a FASE 2.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (20h10): "Confirmo o plano. Respostas: (1) Persistência da gold: Parquet por tabela em gold/group_id=23651/, como o gold.build já gera; não altere src/gold.py nem src/silver.py. (2) Quarentena: fica fora da gravação no bucket; destinos só silver e gold. (3) Objetos derivados existentes: preserve e reporte os órfãos; pare somente se algum destino planejado colidir. O baseline da suíte é 409 passando: a falha de test_tracked_text_files_contain_no_credentials foi corrigida no commit 64640a5, confirme a contagem. Autorizo a edição somente de src/pipeline.py, tests/test_pipeline.py (acrescentar testes e atualizar apenas as asserções do teste antigo que recusa todo s3, explicando cada mudança), tests/test_pipeline_s3.py (novo) e docs/evidencias/T-44_silver_gold_bucket.txt. Autorizo a FASE 1 somente leitura: listar e baixar (GetObject) apenas os três prefixos raw de group_id=23651 para diretório temporário fora do repositório, e simular a reconstrução em memória. NÃO autorizo nenhuma escrita no bucket: a FASE 2 exige minha mensagem própria listando os prefixos. Sem delete_object, sem ler .env, sem imprimir credenciais, sem pip install, sem git commit nem git push. Testes primeiro com a falha antes do código; cinco mutações com baseline do mesmo teste passando; py_compile e suíte completa. Ao terminar a FASE 1, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-05, prompt às 20h06 e confirmação do plano às 20h10 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/pipeline.py`, `tests/test_pipeline.py`, `tests/test_pipeline_s3.py` (novo) e `docs/evidencias/T-44_silver_gold_bucket.txt` (novo), sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou o plano, escolheu Parquet por tabela para a gold, deixou a quarentena fora do bucket, mandou preservar órfãos e autorizou apenas a leitura do raw e a simulação; a gravação ficou para uma mensagem própria.
- **Resultado:** o agente liberou fonte e destino s3 no pipeline com simulação por padrão, flag `--confirmar-escrita-s3`, validação de chave de destino, recusa de destino existente e nenhum `delete_object`; 11 testes falharam antes do código, cinco mutações foram mortas e a suíte chegou a 421 passando (uma falha do varredor de credenciais por variável `token` foi corrigida com renomeação). A Fase 1 ficou bloqueada porque o pipeline força `PYTHON_DOTENV_DISABLED=true` e o `get_s3` não achou `S3_ENDPOINT`; o aluno passou a executar as fases no próprio terminal. A revisão encontrou a brecha de fonte local com destino s3 (Prompt 61) e, na primeira simulação do aluno, o erro de layout das chaves (Prompt 62).

Prompt 61 (T-44): destino S3 exige fonte S3 (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que ajusta a T-44 (specs/tasks.md), silver e gold no bucket. Leia AGENTS.md antes de tudo e siga-o. Regras: raw imutável; nada de escrita no bucket nesta mensagem; credenciais nunca são lidas de .env por você nem impressas; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/pipeline.py, tests/test_pipeline.py, tests/test_pipeline_s3.py, docs/evidencias/T-44_silver_gold_bucket.txt.

[R] Pedido
A revisão encontrou uma brecha de segurança em src/pipeline.py: run_pipeline aceita fonte e destino independentes. Com --fonte local --destino s3 --gravar --confirmar-escrita-s3, a silver e a gold seriam derivadas do raw LOCAL (que cobre só 31/10 a 13/11, incompleto) e gravadas no bucket como se fossem as camadas da coleção. O plano que o aluno confirmou dizia que S3 só seria fonte e destino juntos, e o código não impõe isso.
Corrija: destino s3 exige fonte s3 (recusa com PipelineError e mensagem clara, ANTES de criar cliente S3, de ler qualquer coisa e de qualquer gravação, inclusive na simulação). Fonte s3 com destino local continua permitida (só leitura do bucket e escrita local sob --gravar). Mantenha todas as guardas atuais.
Decisões já tomadas (não as reinterprete):
- Arquivos que você pode alterar: src/pipeline.py (só essa guarda e a mensagem), tests/test_pipeline_s3.py (acrescentar testes; não enfraquecer os existentes) e docs/evidencias/T-44_silver_gold_bucket.txt com 2>&1 | tee -a, seção "== Ajuste: destino S3 exige fonte S3 (05/12/2026) ==". Não altere outros arquivos, silver.py, gold.py, requirements nem ADRs.
- Esta mensagem NÃO autoriza nenhum acesso ao bucket (nem leitura nem escrita) e não autoriza ler .env. Não repita a FASE 1: o aluno a executará na própria máquina.
Mostre um plano curto em tópicos, sem editar nada, com: (1) onde a checagem entra em run_pipeline (arquivo e linha) e por que antes de _s3_storage; (2) testes primeiro, com a falha antes do código: (a) fonte local + destino s3 em simulação é recusada sem chamar get_s3; (b) fonte local + destino s3 + gravar + confirmar é recusada sem chamar get_s3 e sem put; (c) fonte s3 + destino local continua funcionando; (d) fonte s3 + destino s3 continua funcionando; (e) a CLI devolve código de erro e mensagem; (3) uma mutação em cópia temporária fora do repositório, com baseline do mesmo teste passando: remover a checagem; (4) py_compile e a suíte completa (baseline: 421 testes passando; confirme). Espere minha confirmação antes de editar.

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy]. Não afirme falha que você não mostrou; não declare sucesso sem a saída real.

[T] Tipo de saída
Plano curto; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a mutação com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (20h24): "Confirmo o plano. Autorizo a edição somente de src/pipeline.py (apenas a guarda de destino s3 exigir fonte s3, e a mensagem), tests/test_pipeline_s3.py (apenas acrescentar testes) e o append em docs/evidencias/T-44_silver_gold_bucket.txt (seção "== Ajuste: destino S3 exige fonte S3 (05/12/2026) =="). Testes primeiro, mostrando a falha antes do código; uma mutação (remover a checagem) em cópia temporária com baseline do mesmo teste passando; py_compile e suíte completa (baseline 421). Sem acesso ao bucket, sem ler .env, sem pip install, sem git commit nem git push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-05, prompt às 20h23 e confirmação do plano às 20h24 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/pipeline.py`, `tests/test_pipeline_s3.py` e `docs/evidencias/T-44_silver_gold_bucket.txt`, sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou a guarda antes da inicialização do cliente S3 e a mutação de remoção da guarda.
- **Resultado:** a guarda `destino s3 exige fonte s3` foi colocada antes de `_ensure_dotenv_disabled`, `_load_stages` e `_s3_storage`; 3 testes falharam antes do código, a mutação foi morta com baseline passando e a suíte chegou a 425 passando. O objetivo era impedir que silver e gold fossem derivadas do raw local incompleto e gravadas no bucket.

Prompt 62 (T-44): layout real das chaves de silver e gold (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que corrige um defeito da T-44 (specs/tasks.md), silver e gold no bucket. Leia AGENTS.md antes de tudo e siga-o. Regras: raw imutável; nenhuma escrita nem leitura de bucket nesta mensagem; credenciais nunca são lidas de .env por você nem impressas; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/pipeline.py, src/silver.py, src/gold.py, tests/test_pipeline.py, tests/test_pipeline_s3.py, tests/test_silver_prefix.py, tests/test_prefix_isolation.py, docs/evidencias/T-44_silver_gold_bucket.txt.

[R] Pedido
Defeito confirmado pela execução real da FASE 1, que o aluno rodou no terminal dele (simulação, sem --gravar): a saída foi "ERRO: chave de destino S3 fora do prefixo próprio: silver/colecao/group_id=23651/colecao.parquet", com código de saída 1 e nenhum objeto escrito. O layout REAL de silver é silver/<tabela>/group_id=23651/..., e validar_chave_destino_s3 assume silver/group_id=23651/... (group_id logo depois da camada). Consequência dupla: (1) a guarda recusa chaves legítimas de silver; (2) DERIVED_PREFIXES lista silver/group_id=23651/, prefixo que não existe no layout real, então a checagem de colisão não encontraria objetos existentes de silver. Os testes passaram porque o armazenamento falso usava chaves digitadas à mão no layout errado e os estágios silver e gold eram substituídos por funções falsas.
Corrija:
1. Descubra no código (src/silver.py e src/gold.py) o layout real das chaves: quais tabelas de silver existem e como cada chave é montada (inclusive a que tem data=...), e o de gold. Mostre no plano, com arquivo e linha, e não suponha.
2. validar_chave_destino_s3 passa a aceitar exatamente o layout real da coleção própria: silver/<tabela>/group_id=23651/... (tabela de uma lista fechada derivada do código de silver) e gold/group_id=23651/... (como o gold.build grava). Continua recusando raw, quarentena, outro group_id, caminho vazio, "." ou "..", barra inicial, barra invertida e tabela desconhecida.
3. A listagem de destinos existentes passa a usar prefixos próprios no layout real: um prefixo silver/<tabela>/group_id=23651/ por tabela da lista fechada, mais gold/group_id=23651/. Nunca liste "silver/" nem "gold/" inteiros (isso tocaria coleções de outros alunos). A leitura do raw continua só nos três prefixos próprios.
4. Teste de contrato: pelo menos um teste executa silver.rebuild e gold.build REAIS (sem substituí-los por funções falsas) sobre um raw sintético mínimo em memória ou em tmp_path e verifica que TODAS as chaves que eles produzem, exceto quarentena, passam em validar_chave_destino_s3 e começam por um dos prefixos de listagem. Se o layout de silver ou gold mudar, esse teste deve falhar.
5. Reescreva as chaves de teste digitadas à mão (SILVER_KEY, GOLD_KEY, etc.) para o layout real, sem enfraquecer nenhum teste existente.
Decisões já tomadas (não as reinterprete):
- Arquivos que você pode alterar: src/pipeline.py (só validar_chave_destino_s3, DERIVED_PREFIXES ou equivalente e a listagem de destinos), tests/test_pipeline_s3.py (ajustar chaves e acrescentar testes), e docs/evidencias/T-44_silver_gold_bucket.txt com 2>&1 | tee -a, seção "== Correção: layout real das chaves de silver e gold (05/12/2026) ==", que deve começar registrando, como saída do aluno e não sua, o erro real acima. Não altere src/silver.py, src/gold.py, requirements, ADRs, AGENTS.md nem specs/tasks.md. Sem pip install. Se precisar de algo além, pare e pergunte.
- Esta mensagem NÃO autoriza nenhum acesso ao bucket (leitura ou escrita) nem ler .env. A FASE 1 será repetida pelo aluno no terminal dele.
Mostre um plano em tópicos, sem editar nada, com: (1) o layout real encontrado, com arquivo e linha, e a lista fechada de tabelas de silver; (2) as assinaturas e prefixos propostos; (3) testes primeiro, com a falha antes do código: (a) chave real de silver/<tabela>/group_id=23651/ é aceita; (b) chave de gold real é aceita; (c) silver/group_id=23651/x.parquet (layout antigo, sem tabela) é recusada; (d) tabela desconhecida, outro group_id, raw, quarentena, "..", barra inicial e barra invertida são recusados; (e) o teste de contrato com silver.rebuild e gold.build reais; (f) a listagem de destinos usa um prefixo por tabela mais o da gold e nunca "silver/" ou "gold/" inteiros; (g) colisão em um objeto existente no layout real para a execução antes de qualquer put; (4) uma mutação em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) voltar a aceitar o layout antigo; (ii) listar "silver/" inteiro; (iii) aceitar tabela fora da lista; (5) py_compile e a suíte completa (baseline: 425 testes passando; confirme). Espere minha confirmação antes de editar.

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy]. Não afirme falha que você não mostrou; não declare sucesso sem a saída real.

[T] Tipo de saída
Plano em tópicos; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (20h34): "Confirmo o plano. Ajuste: a lista fechada de tabelas também vale para a gold: validar gold/group_id=23651/<tabela>.parquet com as seis tabelas definidas em src/gold.py (derive a lista do código, sem digitar à mão) e recusar nome fora da lista; acrescente um teste e inclua na mutação (iii) a gold. Mantenha as três mutações com baseline do mesmo teste passando: (i) voltar ao layout antigo; (ii) listar silver/ ou gold/ inteiros; (iii) aceitar tabela fora da lista. Autorizo a edição somente de src/pipeline.py (validar_chave_destino_s3, prefixos de listagem e a listagem de destinos), tests/test_pipeline_s3.py e o append em docs/evidencias/T-44_silver_gold_bucket.txt (seção "== Correção: layout real das chaves de silver e gold (05/12/2026) ==", começando pelo erro real da execução do aluno). Testes primeiro, mostrando a falha antes do código; py_compile e suíte completa (baseline 425). Sem acesso ao bucket, sem ler .env, sem pip install, sem git commit nem git push. Se algo exigir mudar além disso, pare e pergunte. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-05, prompt às 20h32 e confirmação do plano às 20h34 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/pipeline.py`, `tests/test_pipeline_s3.py` e `docs/evidencias/T-44_silver_gold_bucket.txt`, sem commit pelo agente.
- **Confirmação do plano:** o aluno confirmou a correção do layout, estendeu a lista fechada de tabelas à gold e manteve as três mutações.
- **Resultado:** a validação passou a aceitar `silver/<tabela>/group_id=23651/...` (cinco tabelas) e a gold com os nomes de `gold.SCHEMAS`, a listagem de destinos usa um prefixo por tabela e há um teste de contrato com `silver.rebuild` e `gold.build` reais. 13 testes falharam antes do código, as três mutações foram mortas e a suíte chegou a 440 passando. Depois, o aluno repetiu a Fase 1 (40 chaves previstas, nenhuma fora do prefixo, 5 lacunas conhecidas), executou a Fase 2 no próprio terminal (40 objetos gravados, repetição recusada por destino existente) e a releitura do bucket confirmou as contagens da simulação. Commits do aluno: feat(T-44) 49f2e51, docs(T-44) e3ddda6, fix(T-44) 5fd6303, docs(T-44) 3afa8ac e 81cdb4c, marcação 12462b6.
Prompt 63 (T-45): publicar a carteira própria em gold_turma/carteira/ (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-45 (specs/tasks.md), publicar a carteira própria em gold_turma/carteira/. Leia AGENTS.md antes de tudo e siga-o, em especial as regras de bucket, de prefixo e de autorização expressa. Requisitos: RF-13 e o "Desafio: a carteira do colecionador" (segundo contrato comum: data DATE, group_id INTEGER, carteira VARCHAR com os cinco nomes selado, cesta_raras, propria, dolar e cdi, valor_brl DOUBLE, retorno_acumulado DOUBLE, taxa_venda DOUBLE; o resultado de cada aluno vai para tcg/gold_turma/carteira/). Regras do projeto que valem aqui: dado derivado nunca altera o raw; nulo não é zero; nunca escrever em prefixo de outra coleção; nunca apagar objeto; credenciais nunca são lidas de .env por você nem impressas; hipótese é marcada como hipótese, validação pendente; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/carteiras_turma.py (validar_colecao, _COLUNAS e o prefixo PREFIXO_TURMA), src/pipeline.py (padrão de guardas e da flag --confirmar-escrita-s3), src/collector.py, dashboard/p_carteiras.py (preparar_painel_carteiras), dashboard/p_placar.py (preparar_dados_locais), dashboard/common.py (GROUP_ID, carregar_silver), tests/test_carteiras_turma.py, tests/test_pipeline_s3.py, docs/evidencias/T-42_carteiras_turma.txt, T-43_placar_real.txt e T-44_silver_gold_bucket.txt.

[R] Pedido
Hoje as carteiras de 9 arquivos de 8 coleções da turma estão no prefixo gold_turma/carteira/ do bucket tcg, no padrão group_id=NNNN/carteira.parquet (confirmado pela listagem da T-42; a chave NÃO repete o nome do bucket); a nossa, 23651, não está lá. Crie a publicação da carteira própria.
Decisões já tomadas (não as reinterprete):
- Origem dos dados: as linhas do contrato já calculadas pelo fluxo local existente (preparar_dados_locais a partir da silver local, que o aluno reconstruiu do raw do bucket antes desta tarefa), com as duas variantes de taxa (0 e 0,15) como o painel já mostra. Nenhuma regra de cálculo muda. Reaproveite as funções existentes; não duplique cálculo.
- Arquivo: um único Parquet com EXATAMENTE as seis colunas do contrato, nesta ordem e tipos: data date32, group_id int32, carteira string, valor_brl double, retorno_acumulado double, taxa_venda double; ordenado por data, carteira e taxa_venda; nulos permitidos somente em valor_brl e retorno_acumulado (lacuna declarada, nunca zero). Nenhuma coluna extra. Antes de qualquer gravação, valide o próprio arquivo com a MESMA validar_colecao da T-42 (ele precisa passar como coleção válida do group_id 23651), sem reimplementar a regra.
- Destino: somente a chave gold_turma/carteira/group_id=23651/carteira.parquet (hipótese de nome, a partir do padrão da turma; validação pendente). Nunca outra chave, nunca outro group_id, nunca delete. Se a chave já existir, a execução PARA sem escrever (esta tarefa não sobrescreve).
- Padrão é simular; gravar exige --gravar e --confirmar-escrita-s3, como no pipeline. Esta mensagem NÃO autoriza escrita no bucket. Esta mensagem autoriza somente: gerar o Parquet e a simulação em data_local/ (diretório já ignorado pelo Git) e ler a silver local. Nenhuma leitura do bucket por você: o aluno executará, no terminal dele, a simulação com listagem de destino e a gravação; você prepara o código e os testes com armazenamento falso. Não leia nem imprima .env.
- Arquivos que você pode criar: src/publicar_carteira.py (módulo com CLI python -m src.publicar_carteira, subcomando "publicar"), tests/test_publicar_carteira.py e docs/evidencias/T-45_publicar_carteira.txt. Não altere src/carteiras_turma.py, src/pipeline.py, dashboard/, requirements, ADRs, AGENTS.md nem specs/tasks.md. Sem pip install. Se precisar de algo além, pare e pergunte.
- Privacidade: na evidência mostre só chaves, colunas, tipos, contagens, intervalo de datas e carteiras; não imprima valores.
Mostre um plano em tópicos, sem editar nada e sem acessar o bucket, com:
1. Inventário, citando arquivo e linha: de onde saem as linhas do contrato da carteira própria e em que formato; como validar_colecao recebe a coleção; como o pipeline faz get_s3, confirmação e recusa de colisão (para copiar o padrão); onde ficam os dados locais. Conflitos e lacunas como perguntas abertas.
2. Desenho: assinatura das funções puras (montar_tabela_contrato, validar_antes_de_publicar, chave_destino, publicar), as guardas (chave fixa, recusa de objeto existente, duas flags) e a ordem (validar tudo, listar o destino, só então gravar).
3. Testes primeiro, com armazenamento falso, sem rede e sem bucket, com a falha antes do código: (a) o Parquet tem exatamente as seis colunas, na ordem e com os tipos do contrato; (b) o arquivo gerado passa em validar_colecao da T-42; (c) coluna extra, tipo errado, group_id diferente de 23651 ou carteira fora das cinco impedem a publicação antes de qualquer escrita; (d) nulo continua nulo (não vira zero) e só é aceito em valor_brl e retorno_acumulado; (e) a simulação não chama put_object; (f) a chave de destino é sempre gold_turma/carteira/group_id=23651/carteira.parquet; chave de outro group_id ou fora do prefixo é recusada; (g) objeto existente no destino faz parar sem escrever; (h) sem --gravar ou sem --confirmar-escrita-s3 não há escrita; (i) delete_object nunca é chamado; (j) entradas não são alteradas e a saída é repetível (mesmos bytes lógicos).
4. Implemente o mínimo; depois, e somente depois da minha confirmação do plano, gere o Parquet local e mostre a simulação (colunas, tipos, linhas, datas inicial e final, carteiras e variantes de taxa presentes, contagem de nulos), sem acessar o bucket. PARE aí: o aluno executa a verificação do destino e a gravação.
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) gravar em outro group_id; (ii) sobrescrever objeto existente; (iii) aceitar coluna extra; (iv) gravar sem --gravar; (v) pular a validação da T-42. Se alguma não falhar, pare e mostre.
6. py_compile e a suíte completa de projeto_final (baseline atual: 440 testes; confirme).

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit, evidência em outro). Grave as saídas com 2>&1 | tee -a em arquivo novo. Para cada teste, explique na evidência que alteração do código o faria falhar. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos novos, a falha antes, os testes depois, a simulação local, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (17h40): "Aprovo o plano. Respostas: (1) Leitura adicional para o CDI: autorizo ler somente dashboard/app_placar.py e dashboard/app_carteiras.py para ver como _carregar_cdi obtém o cdi_diario; não importe módulos de tela (importam Streamlit): implemente a leitura do CDI em função pura no módulo novo e acrescente um teste de consistência que prove que as linhas publicadas são iguais às que a tela do placar usa para a carteira própria, com os mesmos dados. (2) Destino do Parquet local: data_local/turma/carteira/gerada/group_id=23651/carteira.parquet serve (fora do Git). (3) ADR da carteira própria: o ADR-006 existe e a T-45 não recalcula a regra, só publica o resultado já calculado; não pare por isso, o aluno confere a ordem dos commits com git log e eu registro qualquer pendência na ADR-014. Autorizo a criação somente de src/publicar_carteira.py, tests/test_publicar_carteira.py e docs/evidencias/T-45_publicar_carteira.txt. Sem acesso ao bucket, sem ler .env, sem pip install, sem git commit nem git push. Testes primeiro com a falha antes do código; cinco mutações com baseline do mesmo teste passando; py_compile e suíte completa (baseline 440). Pare depois da simulação local, sem gravar no bucket. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-07, prompt às 17h35 e confirmação do plano às 17h40 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/publicar_carteira.py`, `tests/test_publicar_carteira.py` e `docs/evidencias/T-45_publicar_carteira.txt`, sem commit pelo agente.
- **Confirmação do plano:** o aluno autorizou a leitura de `dashboard/app_placar.py` e `dashboard/app_carteiras.py` só para ver como o CDI é obtido, exigiu leitura do CDI em função pura e um teste de consistência com as linhas do placar, fixou o destino local fora do Git e mandou parar após a simulação local, sem gravar no bucket.
- **Resultado:** o módulo monta o Parquet com as seis colunas do contrato, valida com a `validar_colecao` da T-42 antes de qualquer escrita, lista o destino e recusa objeto existente, e só grava com `--gravar` e `--confirmar-escrita-s3`. 21 testes novos, suíte com 461 passando, cinco mutações mortas com baseline; Parquet local de 320 linhas (31/10 a 06/12). Depois o aluno executou no terminal a simulação, a gravação (um objeto em `gold_turma/carteira/group_id=23651/carteira.parquet`, 15.279 bytes, sha256 igual ao local) e a repetição, que foi recusada com "objeto de destino já existe". Commits 7917366, 28dd10c e 9ed4f9a.
Prompt 64 (T-46): substituição controlada dos derivados próprios no bucket (Copilot, GPT-6 Luna)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-46 (specs/tasks.md), atualização controlada dos objetos derivados próprios no bucket. Leia AGENTS.md antes de tudo e siga-o, em especial as regras de bucket, de prefixo e de autorização expressa. Requisitos: RF-02 e RF-13 (confira a linha da T-46 em specs/tasks.md e os ADRs 009, 010, 013 e 014). Regras do projeto que valem aqui: o raw é imutável; silver e gold são derivados; nunca escrever em prefixo de outra coleção; nunca apagar objeto; credenciais nunca são lidas de .env por você nem impressas; hipótese é marcada como hipótese, validação pendente; não crie requisito novo. Código existente, só leitura salvo o que o pedido autorizar: src/pipeline.py (validar_chave_destino_s3, DERIVED_PREFIXES, listagem de destinos, recusa de colisão), src/publicar_carteira.py (publicar, PublicacaoError, CHAVE_DESTINO), src/carteiras_turma.py, src/silver.py, src/gold.py, src/collector.py, tests/test_pipeline_s3.py, tests/test_publicar_carteira.py, docs/evidencias/T-44_silver_gold_bucket.txt e T-45_publicar_carteira.txt.

[R] Pedido
Hoje o bucket tcg tem a silver e a gold de group_id=23651 como retrato de 05/12 (T-44, 40 objetos) e a carteira própria até 06/12 (T-45, um objeto). O raw continua crescendo com a coleta diária. A trava atual recusa destino existente, então não há como atualizar. Crie a substituição controlada, só dos objetos derivados da nossa coleção.
Decisões já tomadas (não as reinterprete):
- Nova flag --substituir-proprios, aceita por python -m src.pipeline rebuild (destino s3) e por python -m src.publicar_carteira publicar. Só vale junto com --gravar e --confirmar-escrita-s3; sozinha ou sem as duas, recusa antes de qualquer E/S.
- Escopo permitido para substituir: apenas chaves já existentes sob (a) silver/<tabela>/group_id=23651/ com <tabela> da lista fechada derivada do código, (b) gold/group_id=23651/<tabela>.parquet com as seis tabelas de gold.SCHEMAS e (c) a chave exata gold_turma/carteira/group_id=23651/carteira.parquet. Nunca raw/, nunca outro group_id, nunca gold_turma de outra coleção, nunca chave fora da lista fechada. Objeto novo (que ainda não existe) segue a regra atual de criação. Nunca delete_object.
- Antes de substituir qualquer objeto, o código lê (GetObject) a versão atual de cada chave que será substituída e a guarda em data_local/backup_bucket/<AAAAMMDD-HHMMSS>/<chave> (diretório ignorado pelo Git), e só então grava. Se o backup de qualquer objeto falhar, para sem gravar nada. Ordem: validar tudo, listar destino, fazer todos os backups, só então gravar.
- A simulação mostra, por tabela e para a carteira, quantos objetos seriam criados, substituídos e deixados como estão, sem imprimir valores. Padrão é simular.
- Guarda contra regressão da carteira: a nova carteira não pode ter data final anterior nem menos linhas do que a já publicada (confira lendo a existente do armazenamento); se tiver, para sem gravar. Pergunte no plano se vê motivo para outra regra.
- Fonte e destino: para atualizar a silver e a gold no bucket a fonte é o raw do bucket (--fonte s3 --destino s3), como já exige a T-44. A carteira continua gerada a partir da silver local reconstruída do raw do bucket (T-45).
- Esta mensagem NÃO autoriza escrita no bucket. Esta mensagem autoriza somente: ler e alterar o código e os testes listados abaixo, usar armazenamento falso e gerar arquivos em data_local/ e em diretório temporário. Nenhuma leitura do bucket por você: o aluno executa no terminal dele, depois do plano e da simulação, em mensagem própria de autorização. Não leia nem imprima .env.
- Arquivos que você pode alterar ou criar: src/pipeline.py, src/publicar_carteira.py, tests/test_pipeline_s3.py, tests/test_publicar_carteira.py, tests/test_substituicao_propria.py (novo) e docs/evidencias/T-46_substituicao_propria.txt (novo). Não altere src/silver.py, src/gold.py, src/carteiras_turma.py, src/collector.py, dashboard/, requirements, ADRs, AGENTS.md nem specs/tasks.md. Sem pip install. Se precisar de algo além, pare e pergunte.
- Privacidade: na evidência mostre só chaves, contagens, tipos, tabelas e datas; não imprima valores.
Mostre um plano em tópicos, sem editar nada e sem acessar o bucket, com:
1. Inventário, citando arquivo e linha: onde a recusa de colisão acontece no pipeline e na T-45; como as chaves de silver e gold são validadas e listadas; como obter o conteúdo atual de um objeto no armazenamento (interface do get_s3 e dos fakes dos testes). Conflitos e lacunas como perguntas abertas.
2. Desenho: assinatura das funções puras (planejar_substituicao, validar_escopo_substituicao, fazer_backup_local, aplicar), as guardas (escopo fechado, duas flags mais a nova, backup antes, nunca delete, regressão da carteira) e a ordem.
3. Testes primeiro, com armazenamento falso, sem rede e sem bucket, com a falha antes do código: (a) --substituir-proprios sem --gravar ou sem --confirmar-escrita-s3 recusa antes de qualquer E/S; (b) chave fora do escopo (raw, outro group_id, tabela fora da lista, gold_turma de outra coleção) é recusada antes de qualquer escrita, mesmo com a flag; (c) sem a flag, objeto existente continua recusado como hoje; (d) com a flag, objeto próprio existente é substituído e o novo é criado; (e) o backup é gravado localmente com o conteúdo anterior antes do primeiro put e, se o backup falhar, nenhum put ocorre; (f) delete_object nunca é chamado; (g) a simulação não chama put_object e informa criados, substituídos e inalterados; (h) carteira com data final anterior ou menos linhas que a publicada é recusada; (i) o raw nunca é gravado; (j) entradas não são alteradas e o plano é repetível. Use silver.rebuild e gold.build reais nos testes de layout (lição da T-44: fakes com chaves digitadas à mão esconderam um erro de layout).
4. Implemente o mínimo; depois, e somente depois da minha confirmação do plano, mostre a simulação local com armazenamento falso (criados, substituídos, inalterados por tabela). PARE aí: o aluno executa a simulação real e a gravação.
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) permitir chave de raw; (ii) permitir outro group_id; (iii) gravar antes do backup; (iv) aceitar a flag sem --confirmar-escrita-s3; (v) aceitar carteira com data final anterior; (vi) chamar delete_object. Se alguma não falhar, pare e mostre.
6. py_compile e a suíte completa de projeto_final (baseline atual: 461 testes; confirme).

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit, evidência em outro). Grave as saídas com 2>&1 | tee -a em arquivo novo. Para cada teste, explique na evidência que alteração do código o faria falhar. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, os arquivos alterados, a falha antes, os testes depois, a simulação com armazenamento falso, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (18h12): "Aprovo o plano. Respostas: (1) AGENTS.md:21: confirmo. Você implementa a capacidade controlada sem usá-la; não altere AGENTS.md (fora dos arquivos autorizados). Eu registro a exceção no AGENTS.md em tarefa própria depois. (2) Simulação e flag: aprovada a sua proposta. Sem --substituir-proprios a simulação apenas calcula e reporta a previsão de criados, substituídos e inalterados, sem put; --substituir-proprios sem --gravar e --confirmar-escrita-s3 falha antes de qualquer E/S; gravação com colisão sem a nova flag continua recusada como hoje. (3) Inalterados: aprovada a sua interpretação. Objeto existente que a reconstrução não produz (órfão, ADR-014) conta como inalterado e nunca é tocado; destino produzido que já existe conta como substituição mesmo com bytes iguais. (4) Regressão da carteira: sim, acrescente a cobertura diária. Além de data final e número de linhas, toda data já publicada tem de continuar presente na nova carteira; não exija igualdade de valores. Mostre só contagens de datas, nunca valores. Acrescente um teste e uma sétima mutação (aceitar nova carteira que perdeu uma data histórica compensada por linhas novas), com baseline do mesmo teste passando. Mantenha as seis mutações já definidas. Autorizo a criação e a alteração somente de src/pipeline.py, src/publicar_carteira.py, tests/test_pipeline_s3.py, tests/test_publicar_carteira.py, tests/test_substituicao_propria.py e docs/evidencias/T-46_substituicao_propria.txt. Sem acesso ao bucket, sem ler .env, sem pip install, sem git commit nem git push. Testes primeiro com a falha antes do código; mutações com baseline; py_compile e suíte completa (baseline 461). Pare depois da simulação local com armazenamento falso, sem gravar no bucket. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."
2. Correção da mutação (iii) (18h18): "Confirmo a correção da mutação (iii). Duas ações, nesta ordem. (A) Reescreva o mutante em cópia temporária fora do repositório para realmente inverter a ordem: mova as gravações (put) para ANTES da chamada que faz os backups locais (ou chame o backup depois dos puts), de modo que o fluxo grave primeiro e só depois salve o conteúdo anterior. Rode com o baseline do mesmo teste passando e mostre a saída real. (B) Se o mutante corrigido também passar, o teste é fraco: fortaleça tests/test_substituicao_propria.py com um registro único de eventos ordenados (log compartilhado entre o armazenamento falso e a função de backup, com eventos como "backup:<chave>" e "put:<chave>") e uma asserção de que TODOS os eventos de backup das chaves substituídas aparecem antes do PRIMEIRO put; mostre a falha do teste fortalecido contra o mutante corrigido e a aprovação contra o código real. Não enfraqueça nem remova nenhum teste existente e não altere o código de produção só para fazer a mutação morrer. Depois conclua o que faltou: as quatro mutações restantes (incluindo a sétima, de cobertura diária da carteira) cada uma com baseline passando, py_compile, a suíte completa (baseline 461 mais os novos) e a simulação local com armazenamento falso (criados, substituídos e inalterados por tabela, sem valores). Grave tudo com 2>&1 | tee -a em docs/evidencias/T-46_substituicao_propria.txt, sem apagar o que já está lá: registre também, na evidência, que a primeira tentativa da mutação (iii) sobreviveu e por quê. Mesmas autorizações e proibições da confirmação anterior: sem bucket, sem .env, sem commit nem push. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-07, prompt às 18h08, confirmação do plano às 18h12 e correção da mutação (iii) às 18h18 (Brasília)
- **Agente e modelo:** Copilot, GPT-6 Luna.
- **Arquivos alterados:** `src/pipeline.py`, `src/publicar_carteira.py`, `tests/test_pipeline_s3.py`, `tests/test_publicar_carteira.py`, `tests/test_substituicao_propria.py` (novo) e `docs/evidencias/T-46_substituicao_propria.txt` (novo), sem commit pelo agente.
- **Confirmação do plano:** o aluno aprovou a capacidade controlada sem uso pelo agente, manteve a simulação sem a nova flag como previsão, definiu órfãos como inalterados e acrescentou a cobertura diária da carteira com uma sétima mutação; depois mandou corrigir a mutação (iii), que havia sobrevivido.
- **Resultado:** a flag `--substituir-proprios` (exige `--gravar` e `--confirmar-escrita-s3`) substitui só silver, gold e a carteira da `23651`, com escopo fechado, backup local antes do primeiro put, nenhum delete e recusa de carteira com data final anterior, menos linhas ou perda de data já publicada. 20 testes novos, suíte com 481 passando, sete mutações mortas com baseline; a primeira tentativa da mutação (iii) sobreviveu porque não invertia a ordem e foi refeita. Depois o aluno executou no terminal a simulação e a gravação: 42 objetos (2 criados e 40 substituídos) na silver e na gold, 40 backups locais, nenhum em `raw/`, e a carteira não foi republicada porque o conteúdo já era idêntico. Commits 1bceda0, 2056d29 e o da execução real.
Prompt 65 (T-41): identidade visual e narrativa do dashboard, plano interrompido por limite de cota (Copilot, Fusion)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-41 (specs/tasks.md), identidade visual e narrativa do dashboard. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11, RF-12 e RF-13 (confira a linha da T-41 em specs/tasks.md e os ADRs 012 e 014). Regras do projeto que valem aqui: nenhuma regra de cálculo muda; nulo não é zero; texto de achado é gerado a partir dos dados calculados e nunca leva número escrito à mão; hipótese é marcada como hipótese, validação pendente; não crie requisito novo; credenciais nunca são lidas de .env por você nem impressas; esta tarefa não acessa o bucket. Código existente, só leitura salvo o que o plano confirmado autorizar: todo o diretório dashboard/ (inventarie), tests/ de tela (test_class_leaderboard.py, test_placar_real.py e os testes das telas T-21 a T-26), docs/evidencias/ das tarefas T-21 a T-26 e T-43, requirements.txt e a pasta .streamlit/ se existir.

[R] Pedido
O dashboard já tem as cinco perguntas, o painel das carteiras e o placar da turma, mas cada tela é um aplicativo separado, com aparência padrão do Streamlit, textos sem ordem de leitura e alguns detalhes ruins de apresentação. Aplique a identidade visual e a narrativa.
Decisões já tomadas (não as reinterprete):
- Origem da paleta (a declarar na evidência): Manual de Identidade Visual do Mackenzie, versão 3, entregue pelo aluno. Cor institucional: vermelho #EB0029 (RGB 235, 0, 41; PANTONE 185 C). Não invente nenhuma outra cor. Neutros (branco, preto e tons de cinza) e eventuais outras cores do manual só entram se o aluno os confirmar na resposta ao plano: proponha-os como pergunta aberta, com a função de cada um (fundo, texto, linhas de grade, séries dos gráficos). Não desenhe nem reproduza logotipo, brasão ou mascote; use só cor e tipografia.
- Tipografia: Roboto (decisão do aluno), com sans-serif como alternativa. Mostre no plano como carregar a fonte sem depender de rede em tempo de execução, se possível, e o que muda se não for possível; não adicione dependência nova sem eu aprovar.
- Tema: aplique pelo mecanismo de tema do Streamlit (por exemplo .streamlit/config.toml) e, só se necessário, CSS mínimo; nunca cor escrita à mão espalhada pelas telas: uma única fonte de verdade das cores num módulo do dashboard. Contraste mínimo de 4,5:1 para texto comum e 3:1 para texto grande e elementos gráficos, verificado por função pura testada.
- Ordem de leitura de cada tela (storytelling): pergunta, achado, gráfico, limite do dado. O achado é um texto gerado por função pura a partir dos números já calculados pela tela (nunca digitado); onde o dado for nulo, o texto diz que não há dado e por quê, e nunca mostra zero. O limite do dado cita cobertura, lacunas e a marca "hipótese, validação pendente" onde ela já existe.
- Apresentação: células vazias nunca mostram "None" nem "nan" (use "—" com o motivo, como no placar da T-43); eixos de data no formato dd/mm; valores em R$ e US$ no formato brasileiro; o seletor R$/US$ continua valendo para os gráficos que já o têm.
- Entrada única: uma página inicial com navegação entre as telas (cinco perguntas, painel das carteiras, placar da turma). As telas continuam funcionando como hoje se rodadas isoladas, se isso não custar complexidade; diga no plano o que você propõe e o custo.
- Esta mensagem NÃO autoriza a edição de nenhum arquivo até a minha confirmação do plano. Depois dela, a lista exata de arquivos a criar ou alterar será a que eu confirmar. Proponha-a no plano. Não altere src/, ADRs, AGENTS.md, specs/tasks.md nem requirements.txt sem pedir. Sem pip install. Se precisar de algo além, pare e pergunte.
- Privacidade: na evidência não imprima credenciais; mostre capturas e contagens, sem dados pessoais.
Mostre um plano em tópicos, sem editar nada, com:
1. Inventário, citando arquivo e linha: as telas e os arquivos de entrada de dashboard/, como cada uma formata datas, moeda e células vazias hoje, onde há cor escrita à mão, a versão do Streamlit instalada e se ela suporta a navegação entre páginas e AppTest dessa navegação, como as capturas da T-43 foram feitas (para repetir o método). Conflitos e lacunas como perguntas abertas.
2. Desenho: o módulo único de cores e tipografia, as funções puras de contraste e de texto de achado (assinaturas), a entrada única, e a lista exata de arquivos a criar ou alterar.
3. Testes primeiro, sem rede, com a falha antes do código: (a) contraste das combinações usadas (texto sobre fundo, séries dos gráficos); (b) funções de achado: valores calculados à mão, nulo não vira zero, nenhum número fixo no texto; (c) nenhuma célula exibe "None" ou "nan"; (d) eixos de data em dd/mm; (e) AppTest da entrada e de cada tela sem exceção; (f) a entrada contém as sete telas; (g) as funções de cálculo existentes não mudaram de resultado (compare as saídas das funções p_* de dados antes e depois com os mesmos dados).
4. Antes de editar qualquer arquivo e depois da minha confirmação: tire as capturas "antes" de cada tela, com o método da T-43 (grave-as em docs/evidencias/). Depois implemente o mínimo, tire as capturas "depois" e mostre a comparação. Se um teste de tela existente precisar mudar, mostre o diff e peça confirmação, como na T-43.
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) cor de texto com contraste abaixo do mínimo; (ii) achado com nulo virando zero; (iii) achado com número fixo no lugar do calculado; (iv) tela removida da navegação; (v) célula vazia exibindo "None". Se alguma não falhar, pare e mostre.
6. py_compile e a suíte completa de projeto_final (baseline atual: 481 testes; confirme).

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit; capturas e evidência em outro). Grave as saídas com 2>&1 | tee -a em docs/evidencias/T-41_identidade_visual.txt. Para cada teste, explique na evidência que alteração do código o faria falhar. Registre na evidência a origem da paleta e marque a apresentação como "hipótese de apresentação, validação pendente". Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, as capturas antes, os arquivos alterados, a falha antes, os testes depois, as capturas depois, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Copilot:
1. Confirmação do plano (quarta, 09/12, por volta das 16h, hora aproximada): "Aprovo o plano e a lista de arquivos. Respostas: (1) Cores e funções, com origem no Manual de Identidade Visual do Mackenzie v3: vermelho #EB0029 (p.94, PANTONE 185 C, RGB 235-0-41); branco #FFFFFF e preto #000000 (versões positiva e negativa, p.95); tons de cinza como preto a N% sobre branco, N de 10 a 100 em passos de 10 (p.96), com RGB calculado por round(255*(1-N/100)) e nomeados CINZA_10 a CINZA_100 no módulo. Funções: vermelho = destaque e série da carteira própria; branco = fundo; preto = título e texto principal; cinza de 60% a 100% = texto secundário e legendas (contraste mínimo 4,5:1); cinza de 10% a 30% = grades, bordas e fundos de cartões, nunca texto; séries dos gráficos usam vermelho, preto e cinzas que passem 3:1 contra o fundo e se distingam também por traço (contínuo, tracejado, marcador) e rótulo direto, nunca só por cor. Declare na evidência que os cinzas são derivados da tabela do manual. Não use nenhuma outra cor. (2) Aceito dashboard/visual.py como fonte única dos tokens. O .streamlit/config.toml pode ter valores literais exigidos pelo Streamlit, desde que um teste prove que cada valor do config.toml é igual ao token correspondente de visual.py. CSS só o mínimo e centralizado em visual.py. (3) Roboto: não fornecerei arquivo de fonte e não vou baixar nada. Use font-family "Roboto, sans-serif" com fallback, sem asset e sem dependência nova; registre na evidência que a Roboto só aparece onde estiver instalada (manual p.98: Roboto para internet) e marque como hipótese de apresentação, validação pendente. (4) P1 e P4: mantenha ranking e lista como visual principal, sem gráfico novo e sem requisito novo. (5) Capturas: verifique, sem instalar nada, se python -c "import playwright" e um Chromium local já existem; se existirem, use-os com os dados locais reais (dados públicos de mercado) para tirar as capturas antes e depois das sete telas, com os nomes T-41_antes_{p1,p2,p3,p4,p5,carteiras,placar}.png e T-41_depois_{...}.png em docs/evidencias/. Se não existirem, PARE depois do baseline e me entregue os comandos exatos para eu rodar o app e tirar as capturas à mão. (6) Autorizo python -m streamlit version, somente leitura. Baseline atual confirmado: 481 testes passando (T-46, commit 1bceda0); confirme rodando a suíte. (7) Lista exata aprovada: criar .streamlit/config.toml, dashboard/visual.py, dashboard/narrative.py, dashboard/app_home.py e tests/test_dashboard_visual.py (se preferir separar, também tests/test_dashboard_narrativa.py e tests/test_dashboard_entrada.py); alterar dashboard/app.py, app_p2.py, app_p3.py, app_p4.py, app_p5.py, app_carteiras.py, app_placar.py e graficos.py; criar docs/evidencias/T-41_identidade_visual.txt e as capturas. Teste de tela existente só muda depois de eu ver o diff e confirmar, como na T-43. Não altere p_*.py, src/, ADRs, specs, AGENTS.md nem requirements. Ordem: capturas antes, baseline, testes com falha antes, implementação, mutações com baseline, suíte, capturas depois. Sem bucket, sem .env, sem pip install, sem commit nem push."

**Data:** 2026-12-08, prompt às 12h25 (Brasília); confirmação do plano em 2026-12-09, por volta das 16h (hora aproximada)
- **Agente e modelo:** GitHub Copilot, Fusion (o modelo que o Copilot Fusion escolheu automaticamente; o aluno usava o gpt-6-luna na sessão anterior).
- **Arquivos alterados:** nenhum.
- **Confirmação do plano:** o aluno aprovou o plano, definiu a paleta a partir do manual (vermelho #EB0029, branco, preto e cinzas derivados da tabela de tons) e a lista exata de arquivos a criar e alterar, autorizou a leitura da versão instalada do Streamlit e definiu como tirar as capturas.
- **Resultado:** o plano foi feito (inventário com arquivo e linha, desenho, testes, capturas, mutações e suíte) e aprovado, mas a sessão parou com a mensagem "You have exceeded your monthly quota" logo depois da confirmação. Nenhum arquivo foi editado. A execução foi retomada em outro agente (Prompt 66), com as mesmas decisões.
Prompt 66 (T-41): identidade visual e narrativa do dashboard, execução retomada após o limite de cota do Copilot (opencode)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-41 (specs/tasks.md), identidade visual e narrativa do dashboard. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-11, RF-12 e RF-13 (confira a linha da T-41 em specs/tasks.md e os ADRs 012 e 014). Regras do projeto que valem aqui: nenhuma regra de cálculo muda; nulo não é zero; texto de achado é gerado a partir dos dados calculados e nunca leva número escrito à mão; hipótese é marcada como hipótese, validação pendente; não crie requisito novo; credenciais nunca são lidas de .env por você nem impressas; esta tarefa não acessa o bucket. Código existente, só leitura salvo o que o plano confirmado autorizar: todo o diretório dashboard/ (inventarie), tests/ de tela (test_class_leaderboard.py, test_placar_real.py e os testes das telas T-21 a T-26), docs/evidencias/ das tarefas T-21 a T-26 e T-43, requirements.txt e a pasta .streamlit/ se existir.
 
[R] Pedido
O dashboard já tem as cinco perguntas, o painel das carteiras e o placar da turma, mas cada tela é um aplicativo separado, com aparência padrão do Streamlit, textos sem ordem de leitura e alguns detalhes ruins de apresentação. Aplique a identidade visual e a narrativa.
Decisões já tomadas (não as reinterprete):
- Origem da paleta (a declarar na evidência): Manual de Identidade Visual do Mackenzie, versão 3, entregue pelo aluno. Cor institucional: vermelho #EB0029 (RGB 235, 0, 41; PANTONE 185 C). Não invente nenhuma outra cor. Neutros (branco, preto e tons de cinza) e eventuais outras cores do manual só entram se o aluno os confirmar na resposta ao plano: proponha-os como pergunta aberta, com a função de cada um (fundo, texto, linhas de grade, séries dos gráficos). Não desenhe nem reproduza logotipo, brasão ou mascote; use só cor e tipografia.
- Tipografia: Roboto (decisão do aluno), com sans-serif como alternativa. Mostre no plano como carregar a fonte sem depender de rede em tempo de execução, se possível, e o que muda se não for possível; não adicione dependência nova sem eu aprovar.
- Tema: aplique pelo mecanismo de tema do Streamlit (por exemplo .streamlit/config.toml) e, só se necessário, CSS mínimo; nunca cor escrita à mão espalhada pelas telas: uma única fonte de verdade das cores num módulo do dashboard. Contraste mínimo de 4,5:1 para texto comum e 3:1 para texto grande e elementos gráficos, verificado por função pura testada.
- Ordem de leitura de cada tela (storytelling): pergunta, achado, gráfico, limite do dado. O achado é um texto gerado por função pura a partir dos números já calculados pela tela (nunca digitado); onde o dado for nulo, o texto diz que não há dado e por quê, e nunca mostra zero. O limite do dado cita cobertura, lacunas e a marca "hipótese, validação pendente" onde ela já existe.
- Apresentação: células vazias nunca mostram "None" nem "nan" (use "—" com o motivo, como no placar da T-43); eixos de data no formato dd/mm; valores em R$ e US$ no formato brasileiro; o seletor R$/US$ continua valendo para os gráficos que já o têm.
- Entrada única: uma página inicial com navegação entre as telas (cinco perguntas, painel das carteiras, placar da turma). As telas continuam funcionando como hoje se rodadas isoladas, se isso não custar complexidade; diga no plano o que você propõe e o custo.
- Esta mensagem NÃO autoriza a edição de nenhum arquivo até a minha confirmação do plano. Depois dela, a lista exata de arquivos a criar ou alterar será a que eu confirmar. Proponha-a no plano. Não altere src/, ADRs, AGENTS.md, specs/tasks.md nem requirements.txt sem pedir. Sem pip install. Se precisar de algo além, pare e pergunte.
- Privacidade: na evidência não imprima credenciais; mostre capturas e contagens, sem dados pessoais.
Mostre um plano em tópicos, sem editar nada, com:
1. Inventário, citando arquivo e linha: as telas e os arquivos de entrada de dashboard/, como cada uma formata datas, moeda e células vazias hoje, onde há cor escrita à mão, a versão do Streamlit instalada e se ela suporta a navegação entre páginas e AppTest dessa navegação, como as capturas da T-43 foram feitas (para repetir o método). Conflitos e lacunas como perguntas abertas.
2. Desenho: o módulo único de cores e tipografia, as funções puras de contraste e de texto de achado (assinaturas), a entrada única, e a lista exata de arquivos a criar ou alterar.
3. Testes primeiro, sem rede, com a falha antes do código: (a) contraste das combinações usadas (texto sobre fundo, séries dos gráficos); (b) funções de achado: valores calculados à mão, nulo não vira zero, nenhum número fixo no texto; (c) nenhuma célula exibe "None" ou "nan"; (d) eixos de data em dd/mm; (e) AppTest da entrada e de cada tela sem exceção; (f) a entrada contém as sete telas; (g) as funções de cálculo existentes não mudaram de resultado (compare as saídas das funções p_* de dados antes e depois com os mesmos dados).
4. Antes de editar qualquer arquivo e depois da minha confirmação: tire as capturas "antes" de cada tela, com o método da T-43 (grave-as em docs/evidencias/). Depois implemente o mínimo, tire as capturas "depois" e mostre a comparação. Se um teste de tela existente precisar mudar, mostre o diff e peça confirmação, como na T-43.
5. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) cor de texto com contraste abaixo do mínimo; (ii) achado com nulo virando zero; (iii) achado com número fixo no lugar do calculado; (iv) tela removida da navegação; (v) célula vazia exibindo "None". Se alguma não falhar, pare e mostre.
6. py_compile e a suíte completa de projeto_final (baseline atual: 481 testes; confirme).
 
[D] Decisões já aprovadas
Um plano desta mesma tarefa foi feito e aprovado por outro agente, que foi interrompido por limite de cota antes de editar qualquer arquivo; você assume a execução. Não houve nenhuma edição no repositório. Faça agora um inventário resumido e verificável (arquivo e linha) para confirmar o plano anterior, que apontou: as sete telas em dashboard/app.py, app_p2.py a app_p5.py, app_carteiras.py e app_placar.py; datas em ISO e sem formato dd/mm em dashboard/graficos.py; "None" passado ao st.dataframe do placar; nenhum .streamlit/ nem cor ou fonte declarada; Streamlit 1.67.0 fixado em requirements-gold.txt (confirme a versão instalada com python -m streamlit version, somente leitura). Se o seu inventário coincidir com isso e com a lista de arquivos abaixo, siga direto para a execução, sem novo plano. Se divergir em qualquer ponto relevante, PARE e mostre a divergência. As decisões abaixo, copiadas literalmente da minha confirmação, valem integralmente:
"Aprovo o plano e a lista de arquivos. Respostas: (1) Cores e funções, com origem no Manual de Identidade Visual do Mackenzie v3: vermelho #EB0029 (p.94, PANTONE 185 C, RGB 235-0-41); branco #FFFFFF e preto #000000 (versões positiva e negativa, p.95); tons de cinza como preto a N% sobre branco, N de 10 a 100 em passos de 10 (p.96), com RGB calculado por round(255*(1-N/100)) e nomeados CINZA_10 a CINZA_100 no módulo. Funções: vermelho = destaque e série da carteira própria; branco = fundo; preto = título e texto principal; cinza de 60% a 100% = texto secundário e legendas (contraste mínimo 4,5:1); cinza de 10% a 30% = grades, bordas e fundos de cartões, nunca texto; séries dos gráficos usam vermelho, preto e cinzas que passem 3:1 contra o fundo e se distingam também por traço (contínuo, tracejado, marcador) e rótulo direto, nunca só por cor. Declare na evidência que os cinzas são derivados da tabela do manual. Não use nenhuma outra cor. (2) Aceito dashboard/visual.py como fonte única dos tokens. O .streamlit/config.toml pode ter valores literais exigidos pelo Streamlit, desde que um teste prove que cada valor do config.toml é igual ao token correspondente de visual.py. CSS só o mínimo e centralizado em visual.py. (3) Roboto: não fornecerei arquivo de fonte e não vou baixar nada. Use font-family "Roboto, sans-serif" com fallback, sem asset e sem dependência nova; registre na evidência que a Roboto só aparece onde estiver instalada (manual p.98: Roboto para internet) e marque como hipótese de apresentação, validação pendente. (4) P1 e P4: mantenha ranking e lista como visual principal, sem gráfico novo e sem requisito novo. (5) Capturas: verifique, sem instalar nada, se python -c "import playwright" e um Chromium local já existem; se existirem, use-os com os dados locais reais (dados públicos de mercado) para tirar as capturas antes e depois das sete telas, com os nomes T-41_antes_{p1,p2,p3,p4,p5,carteiras,placar}.png e T-41_depois_{...}.png em docs/evidencias/. Se não existirem, PARE depois do baseline e me entregue os comandos exatos para eu rodar o app e tirar as capturas à mão. (6) Autorizo python -m streamlit version, somente leitura. Baseline atual confirmado: 481 testes passando (T-46, commit 1bceda0); confirme rodando a suíte. (7) Lista exata aprovada: criar .streamlit/config.toml, dashboard/visual.py, dashboard/narrative.py, dashboard/app_home.py e tests/test_dashboard_visual.py (se preferir separar, também tests/test_dashboard_narrativa.py e tests/test_dashboard_entrada.py); alterar dashboard/app.py, app_p2.py, app_p3.py, app_p4.py, app_p5.py, app_carteiras.py, app_placar.py e graficos.py; criar docs/evidencias/T-41_identidade_visual.txt e as capturas. Teste de tela existente só muda depois de eu ver o diff e confirmar, como na T-43. Não altere p_*.py, src/, ADRs, specs, AGENTS.md nem requirements. Ordem: capturas antes, baseline, testes com falha antes, implementação, mutações com baseline, suíte, capturas depois. Sem bucket, sem .env, sem pip install, sem commit nem push."
 
[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit; capturas e evidência em outro). Grave as saídas com 2>&1 | tee -a em docs/evidencias/T-41_identidade_visual.txt. Para cada teste, explique na evidência que alteração do código o faria falhar. Registre na evidência a origem da paleta e marque a apresentação como "hipótese de apresentação, validação pendente". Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Siga a seção [D]: com o inventário coincidente você segue para a execução; com divergência você para e pergunta.
 
[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, as capturas antes, os arquivos alterados, a falha antes, os testes depois, as capturas depois, as mutações com baseline e a suíte completa.
 
[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao opencode (mensagens enviadas depois do prompt, na ordem):
1. Confirmação das capturas (16h25): "Confirmo as três. (1) Janela das capturas: 1440x900, a mesma nas duas rodadas, com zoom do navegador a 67%; vou capturar a área visível de cada tela. (2) Aviso "capturas antes prontas" quando terminar. (3) Se um teste de tela existente precisar de ajuste, pare e mostre o diff antes de editar."
2. Ajuste da configuração das capturas e aviso (16h43): "Ajuste na configuração das capturas: não consegui fixar 1440x900 exatos. As capturas "antes" e "depois" serão da janela do navegador maximizada, com zoom de 67%, a mesma configuração nas duas rodadas, sem garantia de tamanho exato em pixels. Registre isso na evidência (T-41_identidade_visual.txt) como limitação da comparação visual. Aguardo as capturas. capturas antes prontas"
3. Correção 1, achado do placar (17h18): "Correção na T-41, achado do placar (dashboard/narrative.py, achado_placar). A frase "A menor perda máxima observada entre as coleções foi X" compara coleções de períodos diferentes e pode mostrar 0,00% por falta de histórico: isso contradiz a regra do placar (T-43/ADR-014: sem ranking entre períodos diferentes). Troque por uma frase só sobre a carteira própria: a perda máxima da carteira "propria" na variante exibida, vinda de perdas_maximas da própria coleção (mesmo dado que a tela já mostra), com o período da própria coleção; se o valor for nulo, diga "sem perda máxima calculável" e o motivo que o dado já traz, nunca 0,00%. Se a perda for 0,00% por haver poucos dias, diga isso pelo motivo que o dado informa, sem inventar. Nenhuma comparação entre coleções nessa frase. Atualize o teste test_achado_placar_usa_indicadores_da_carteira_propria (é teste novo da T-41) com valores calculados à mão, acrescente um teste que prove que o texto nunca contém "entre as coleções" e rode a mutação (iii) de novo apenas para esse caso, com baseline. Depois rode a suíte completa (esperado 514 ou 515) e anexe tudo, em append, à evidência T-41_identidade_visual.txt, sem apagar o que existe, incluindo uma linha dizendo que esta correção veio da revisão do aluno. Mesmos limites: só os arquivos aprovados, sem p_*, sem src, sem commit, sem bucket."
4. Correção 2, eixo de datas, P3 e pendências (17h26): "Correção 2 da T-41, dentro dos arquivos já autorizados e sem alterar cálculo. (1) dashboard/graficos.py: o eixo temporal repete cada rótulo duas vezes (31/10 31/10 01/11 01/11...) nas telas P2, P3 e Carteiras porque as marcas são sub-diárias. Configure uma marca por dia (por exemplo tickCount com intervalo "day"; se ficar apertado, use um passo de 2 ou 3 dias), mantendo o formato %d/%m. Acrescente um teste que prove a configuração (sem marca sub-diária) e rode uma mutação com baseline: remover o tickCount deve fazer o teste falhar. (2) P3 (app_p3.py): a tabela "Preços carregados" mostra a data em ISO (2026-10-31); formate com visual.formatar_data (dd/mm/aaaa), sem mudar valores nem ordem. A coluna quantidade_carregados mostra 0 em todas as linhas: NÃO altere cálculo; confirme em qual função ela é produzida, diga se o 0 é do cálculo existente (pré-existente à T-41) e registre como pendência na evidência, com a função e a linha. (3) Registre na evidência, como limitações declaradas, sem alterar nada: os blocos JSON da decomposição na P1 (herdados das telas anteriores) e o 0,00% das perdas máximas de coleções com poucos dias no placar (drawdown com um dia, pendência de cálculo já registrada). Rode os testes de gráfico e de tela existentes e a suíte completa (esperado 515 ou mais), faça append na evidência T-41_identidade_visual.txt sem apagar nada, informando que a correção veio da revisão do aluno, e avise quando terminar. Mesmos limites: só os arquivos aprovados, sem p_*, sem src, sem commit, sem bucket."

**Data:** 2026-12-09, prompt às 16h17, confirmações às 16h25 e 16h43, correção 1 às 17h18 e correção 2 às 17h26 (Brasília)
- **Agente e modelo:** opencode, DeepSeek V4.1 Flash Free.
- **Arquivos alterados:** `.streamlit/config.toml`, `dashboard/visual.py`, `dashboard/narrative.py`, `dashboard/app_home.py`, `tests/test_dashboard_visual.py`, `tests/test_dashboard_narrativa.py`, `tests/test_dashboard_entrada.py`, `dashboard/app.py`, `app_p2.py`, `app_p3.py`, `app_p4.py`, `app_p5.py`, `app_carteiras.py`, `app_placar.py`, `dashboard/graficos.py` e `docs/evidencias/T-41_identidade_visual.txt` com as capturas "antes", sem commit pelo agente.
- **Confirmação do plano:** o prompt já trazia as decisões aprovadas do plano do Copilot (seção [D]); o agente conferiu o inventário e seguiu para a execução. Depois o aluno confirmou o método das capturas (janela do navegador maximizada, zoom 67%, sem tamanho exato em pixels, registrado como limitação) e mandou duas correções.
- **Resultado:** 32 testes novos falharam antes do código e passaram depois; os 119 testes de tela existentes passaram sem alteração; AppTest das sete telas sem exceção; cinco mutações reprovadas com baseline; suíte em 514 e, após a correção do placar (frase só sobre a carteira própria, sem comparar coleções), 515. A correção 2 (uma marca por dia no eixo com `tickCount` e data `dd/mm/aaaa` na P3 com `DateColumn`) foi aplicada, com teste e mutação, mas o agente parou com a mensagem de limite gratuito diário antes de terminar o registro e a conferência; a conclusão foi feita no Prompt 67.
Prompt 67 (T-41): conclusão da identidade visual e narrativa do dashboard, correção 2 e ajuste do teste legado (Codex)

[C] Personagem
Você é o engenheiro que assume a conclusão da tarefa T-41 (specs/tasks.md), identidade visual e narrativa do dashboard, que foi executada por outro agente até ele atingir o limite diário. Leia AGENTS.md antes de tudo e siga-o. Regras que valem aqui: nenhuma regra de cálculo muda; nulo não é zero; hipótese é marcada como hipótese, validação pendente; não crie requisito novo; credenciais nunca são lidas de .env por você nem impressas; sem bucket; sem pip install; sem git commit nem git push (o aluno comita).

[R] Pedido
O estado da T-41 no repositório (ainda sem commit): foram criados .streamlit/config.toml, dashboard/visual.py, dashboard/narrative.py, dashboard/app_home.py, tests/test_dashboard_visual.py, tests/test_dashboard_narrativa.py, tests/test_dashboard_entrada.py e docs/evidencias/T-41_identidade_visual.txt (com capturas T-41_antes_*.png e T-41_depois_*.png); foram alterados dashboard/app.py, app_p2.py, app_p3.py, app_p4.py, app_p5.py, app_carteiras.py, app_placar.py e graficos.py. O agente anterior fez uma correção no achado do placar (já concluída, suíte em 515 passando) e estava no meio de uma segunda correção quando atingiu o limite. NÃO sei quanto dela ficou aplicada. Primeiro verifique o estado real (git status, git diff --stat, e leia dashboard/graficos.py, dashboard/app_p3.py, dashboard/visual.py e o final de docs/evidencias/T-41_identidade_visual.txt), rode a suíte completa para ter o baseline atual e mostre o que já existe da correção 2. Depois conclua somente o que faltar:
Correção 2 (revisão do aluno):
(1) dashboard/graficos.py: o eixo temporal repete cada rótulo duas vezes (31/10 31/10 01/11 01/11...) em P2, P3 e Carteiras porque as marcas são sub-diárias. Configure uma marca por dia (por exemplo tickCount com intervalo "day"; se ficar apertado, passo de 2 ou 3 dias), mantendo o formato %d/%m. Teste novo que prove a configuração (sem marca sub-diária) e uma mutação em cópia temporária fora do repositório, com baseline do mesmo teste passando: remover o tickCount deve fazer o teste falhar.
(2) P3 (dashboard/app_p3.py), tabela "Preços carregados": a data aparece em ISO (2026-10-31). Decisão do aluno: mantenha o dado como date e use st.column_config.DateColumn(format="DD/MM/YYYY"); NÃO altere o teste existente tests/test_dashboard_q3.py (a asserção da linha 254 compara com um date). O formato deve vir de uma constante em dashboard/visual.py (por exemplo FORMATO_COLUNA_DATA = "DD/MM/YYYY"), não escrito direto na tela. Teste novo nos arquivos de teste da T-41 que prove que a tabela usa essa configuração de coluna; se o AppTest não conseguir inspecionar o column_config, diga isso e proponha um teste equivalente antes de implementar. Mutação com baseline: remover o column_config deve fazer o teste falhar.
(3) A coluna quantidade_carregados da mesma tabela mostra 0 em todas as linhas. NÃO altere cálculo. Descubra em qual função (arquivo e linha) ela é produzida e diga se o 0 já existia antes da T-41 (compare com git stash/git diff apenas para ler; não descarte nada do trabalho atual). Registre como pendência de cálculo na evidência, com função e linha.
(4) Registre na evidência, como limitações declaradas, sem alterar nada: os blocos JSON da decomposição na P1 (herdados das telas anteriores) e o 0,00% das perdas máximas de coleções com poucos dias no placar (drawdown com um dia, pendência de cálculo já registrada).
Arquivos que você pode alterar: dashboard/graficos.py, dashboard/app_p3.py, dashboard/visual.py, os três testes novos da T-41 (tests/test_dashboard_visual.py, test_dashboard_narrativa.py, test_dashboard_entrada.py) e docs/evidencias/T-41_identidade_visual.txt (somente em append, com tee -a, sem apagar nada). Não altere dashboard/p_*.py, src/, ADRs, specs, AGENTS.md, requirements nem testes existentes de T-20 a T-43.

[A] Ajustes
Mostre a verificação inicial e siga para a execução sem esperar nova confirmação, exceto se encontrar um conflito com um teste existente (nesse caso pare, mostre o diff proposto e a pergunta). Rode py_compile dos arquivos alterados, os testes de gráfico e de tela existentes (T-20 a T-26, T-40, T-43) e a suíte completa (esperado 515 ou mais). Faça append na evidência com: o estado encontrado, a falha antes (teste novo falhando), o teste passando depois, a mutação com baseline, a explicação da pendência do 0, as limitações do item (4) e uma linha dizendo que a correção veio da revisão do aluno. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Proponha mensagens de commit no formato tipo(T-xx): descrição [RF-yy], sem executar git commit.

[T] Tipo de saída
Estado encontrado; arquivos alterados; falha antes; testes depois; mutação com baseline; suíte completa; pendências.

[E] Extras
Ao terminar, liste perguntas abertas e pare.

Respostas do aluno ao Codex:
1. Mensagem sobre o conflito com o teste existente (17h41): "Não aplique o ajuste proposto no código de produção (getattr com column_config opcional): não quero lógica na tela para acomodar um objeto de teste. Faça o seguinte. (1) Mantenha dashboard/app_p3.py com a versão direta: st.dataframe(resultado["quantidade_carregados"], hide_index=True, column_config={"data": st.column_config.DateColumn("data", format=visual.FORMATO_COLUNA_DATA)}). (2) Autorizo alterar tests/test_dashboard_q3.py SOMENTE na classe/objeto FakeStreamlit usado por esse teste: acrescente um atributo column_config equivalente ao do Streamlit real, com um DateColumn mínimo (por exemplo um SimpleNamespace(DateColumn=...) que devolva um marcador ou dicionário), sem mexer em nenhuma asserção, nenhum valor esperado e nenhum outro teste. Mostre o diff exato aplicado. (3) Rode esse teste, os testes de gráfico e de tela existentes (T-20 a T-26, T-40, T-43) e a suíte completa dentro de projeto_final/ (esperado 517 ou mais, 0 falhas). Se outro teste existente falhar pelo mesmo motivo (fake sem column_config), pare e mostre o diff antes de editar. (4) Faça o append na evidência T-41_identidade_visual.txt (tee -a, sem apagar nada): o estado encontrado, o conflito e a solução escolhida (fake do teste atualizado, produção sem tolerância a teste), a pendência do 0 de quantidade_carregados com função e linha (src/comparacao_colecoes.py:218-248, pré-existente), as limitações do item (4) do prompt e uma linha dizendo que as correções vieram da revisão do aluno. (5) Para os commits, use o RF das tarefas: RF-11, RF-12 e RF-13. Mesmos limites: só os arquivos autorizados, sem p_*, sem src, sem commit, sem bucket. Ao terminar, mostre a saída real e pare."

**Data:** 2026-12-09, prompt às 17h38 e mensagem sobre o teste às 17h41 (Brasília)
- **Agente e modelo:** Codex, GPT-6 Luna (modelo padrão).
- **Arquivos alterados:** `tests/test_dashboard_q3.py` (só o `FakeStreamlit`, 5 linhas acrescentadas) e `docs/evidencias/T-41_identidade_visual.txt` (append); a correção 2 em `dashboard/graficos.py`, `dashboard/app_p3.py` e `dashboard/visual.py` já estava aplicada pelo agente anterior. Sem commit pelo agente.
- **Confirmação do plano:** não houve plano separado; o prompt mandava verificar o estado, mostrar o que já existia da correção 2 e concluir só o que faltasse, parando em caso de conflito com teste existente. O agente encontrou o conflito (o fake do teste da P3 não tinha `column_config`) e propôs tolerar a ausência no código de produção; o aluno recusou e mandou alterar somente o fake do teste, sem mexer em asserção.
- **Resultado:** correção 2 confirmada (eixo com `tickCount` por dia e mutação reprovada; `DateColumn` com `FORMATO_COLUNA_DATA`, mutação reprovada); 119 testes de tela e gráfico existentes e suíte completa com 517 passando e nenhuma falha; `quantidade_carregados` igual a 0 registrado como pendência de cálculo pré-existente (`src/comparacao_colecoes.py`, linhas 218 a 248); limitações da P1 e do drawdown de um dia registradas na evidência. Commits c5a7cec (código e testes) e 25c0466 (evidências, capturas e T-41 concluída).
Prompt 68 (T-47): troca do rótulo da taxa de venda de 15% nas telas e nos testes do dashboard (Codex)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-47 (specs/tasks.md), troca do rótulo da taxa de venda de 15% nas telas e nos testes do dashboard. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-13 e o Desafio da carteira do colecionador (confira a linha da T-47 em specs/tasks.md, o ADR-007 e o item 3.5 do ADR-014). Regras do projeto que valem aqui: nenhuma regra de cálculo muda; nulo não é zero; credenciais nunca são lidas de .env por você nem impressas; esta tarefa não acessa o bucket; não crie requisito novo. Código existente, só leitura salvo o que o plano confirmado autorizar: todo o diretório dashboard/ (inclusive visual.py e narrative.py), tests/ de tela (test_class_leaderboard.py, test_placar_real.py, test_portfolio_dashboard.py, test_dashboard_visual.py, test_dashboard_narrativa.py, test_dashboard_entrada.py e os demais que citem a taxa), docs/evidencias/ das tarefas T-25, T-26, T-41 e T-43.

[R] Pedido
O professor aceitou a origem da taxa de 15% na mentoria de 05/12/2026 (ADR-014, item 3.5). Por isso o rótulo "hipótese, validação pendente" ligado a essa taxa deve ser trocado, nas telas, por "origem: professor, mentoria de 05/12/2026". Só texto; nenhum número, cálculo ou regra muda.
Decisões já tomadas (não as reinterprete):
- Os outros usos de "hipótese, validação pendente" (regras do ADR-011, seleção das carteiras, apresentação visual, CDI, perda máxima, etc.) NÃO mudam. Só os que se referem à taxa de 15%.
- O texto novo vem de uma constante única em dashboard/visual.py (por exemplo ROTULO_ORIGEM_TAXA = "origem: professor, mentoria de 05/12/2026"); nenhuma tela digita esse texto à mão. Os rótulos compostos (por exemplo "Com taxa de 15% (...)" e o aviso do placar) são montados a partir dela.
- Ocorrências já conhecidas pelo aluno (confirme com um inventário e mostre outras, se houver): dashboard/app_placar.py (linhas 99 e 200), dashboard/app_carteiras.py (linhas 72, 133 e 182), tests/test_class_leaderboard.py (linhas 446 e 449). Cheque também dashboard/narrative.py, dashboard/p_*.py e qualquer teste que compare o texto.
- Os rótulos aparecem como chave de coluna e como opção de seletor; confirme se alguma lógica depende da string antiga e mostre isso no plano.
- Esta mensagem NÃO autoriza editar nenhum arquivo até a minha confirmação do plano. Não altere src/, dashboard/p_*.py, ADRs, specs, AGENTS.md, README nem requirements; os ADRs e o README serão atualizados por mim, fora desta tarefa. Sem bucket, sem .env, sem pip install, sem git commit nem git push. Se precisar de algo além, pare e pergunte.
Mostre um plano em tópicos, sem editar nada, com:
1. Inventário, citando arquivo e linha: toda ocorrência de "hipótese, validação pendente" em dashboard/ e tests/, separando as ligadas à taxa de 15% das demais (com a razão de cada classificação), e se alguma lógica ou teste depende da string antiga.
2. Desenho: a constante e os rótulos montados a partir dela, e a lista exata de arquivos a alterar ou criar.
3. Testes primeiro, sem rede, com a falha antes do código: (a) nenhuma tela exibe "hipótese, validação pendente" na mesma frase ou rótulo que "15%"; (b) as telas Carteiras e Placar usam a constante (o texto exibido contém ROTULO_ORIGEM_TAXA); (c) os outros rótulos de hipótese continuam presentes onde existiam; (d) AppTest das telas sem exceção; (e) os dados exibidos (valores, tabelas, ranking) são idênticos antes e depois com os mesmos dados.
4. Testes existentes: o único ajuste permitido neles é trocar a string literal do rótulo. Mostre o diff exato no plano e espere minha confirmação; nenhuma asserção de valor, ordem ou contagem pode mudar.
5. Antes de editar, depois da minha confirmação: baseline da suíte (esperado 517) e capturas "antes" das telas Carteiras e Placar, se o ambiente permitir; se não houver Playwright/Chromium, pare depois do baseline e me entregue os comandos para o aluno tirar as capturas à mão (janela maximizada, zoom 67%), como na T-41.
6. Mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) rótulo antigo de volta em uma tela; (ii) texto digitado à mão no lugar da constante; (iii) rótulo trocado e, junto, um valor de carteira alterado (o teste de dados idênticos deve falhar). Se alguma não falhar, pare e mostre.
7. py_compile e a suíte completa de projeto_final.

[A] Ajustes
Sem git commit nem git push; proponha mensagens no formato tipo(T-xx): descrição [RF-yy] (código e testes em um commit; evidência e capturas em outro). Grave as saídas com 2>&1 | tee -a em docs/evidencias/T-47_rotulo_taxa.txt (arquivo novo). Para cada teste, explique na evidência que alteração do código o faria falhar. Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, a falha antes, os testes depois, as mutações com baseline, a suíte completa e as capturas.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Codex (mensagens enviadas depois do prompt, na ordem):
1. Confirmação do plano (17h41): "Aprovo o plano e o diff do teste existente. Respostas e ajustes: (1) Arquivos autorizados: alterar dashboard/visual.py, dashboard/app_carteiras.py e dashboard/app_placar.py; alterar em tests/test_class_leaderboard.py somente os dois literais mostrados no diff (linhas 446 e 449), sem mexer em nenhuma asserção de valor, ordem ou contagem; criar tests/test_dashboard_rotulo_taxa.py e docs/evidencias/T-47_rotulo_taxa.txt (com tee -a). Se outro teste existente comparar a string antiga, pare e mostre o diff antes de editar. (2) As telas devem ler a constante em tempo de execução como visual.ROTULO_ORIGEM_TAXA (acesso pelo módulo, nunca "from dashboard.visual import ROTULO_ORIGEM_TAXA" nem cópia no momento da importação), para que o teste que injeta um marcador detecte texto digitado à mão. (3) Em app_carteiras.py, a opção do rádio (linha 72), a comparação que seleciona a variante (linha 75) e a chave da coluna (linha 133) devem ser montadas a partir da mesma expressão, definida uma vez, para não existir versão antiga de nenhuma delas. (4) Na legenda da linha 182, mantenha "hipótese, validação pendente" para a parte do ADR-006 e use a constante só para a origem da taxa (ADR-007). (5) Mantenha p_placar.py:320, app_placar.py:164 e todas as ocorrências da lista "manter" intactas; o teste (c) deve provar que elas continuam presentes. (6) Capturas: depois do baseline (esperado 517), verifique sem instalar nada se Playwright e Chromium existem. Se não existirem, PARE após o baseline e me entregue os comandos exatos para eu tirar as capturas "antes" de Carteiras e Placar à mão (janela maximizada, zoom 67%, mesmos nomes T-47_antes_carteiras.png e T-47_antes_placar.png em docs/evidencias/, e depois T-47_depois_*). Eu avisarei "capturas antes prontas" e você segue. (7) Ordem: baseline, capturas antes, testes novos com a falha antes, implementação, testes depois, mutações com baseline, py_compile, suíte, capturas depois. As três mutações do plano, cada uma com baseline do mesmo teste passando; se alguma não falhar, pare e mostre. (8) Commits propostos: use RF-13 nos dois; código e testes em um commit, evidência e capturas em outro. Sem bucket, sem .env, sem pip install, sem git commit nem git push, sem tocar em src/, dashboard/p_*.py, ADRs, README, specs ou AGENTS.md. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."
2. Falha da baseline e autorização do ajuste (17h45): "Sobre a falha da baseline (516 passaram, 1 falhou em tests/test_secrets_not_versioned.py::test_tracked_text_files_contain_no_credentials, apontando tests/test_dashboard_visual.py): é um defeito da T-41 que só apareceu agora porque o arquivo passou a ser versionado (o scanner lê apenas arquivos rastreados pelo git). Autorizo corrigir isso dentro da T-47, com estes limites. (1) Mostre a mensagem completa do teste que falhou e as linhas exatas de tests/test_dashboard_visual.py que o scanner acusou, sem imprimir nada que pareça valor secreto. (2) Proponha o ajuste mínimo, só renomeando o identificador ou o texto que casa com a regra do scanner (por exemplo um nome com "token"), sem alterar nenhuma asserção, valor esperado ou lógica do teste; mostre o diff exato e espere minha confirmação antes de editar. (3) Não altere tests/test_secrets_not_versioned.py, não enfraqueça nem exclua nenhuma regra dele. (4) Depois do ajuste confirmado, rode de novo a baseline completa (esperado 517 passando, 0 falhas) e registre na evidência, com tee -a, tanto a baseline 516/1 encontrada quanto a correção e a baseline 517 limpa; essa baseline limpa passa a ser a referência da tarefa. (5) Registre também na evidência que o defeito veio da T-41 (scanner só vê arquivos versionados). (6) Só depois disso eu tiro as capturas "antes"; aguarde meu "capturas antes prontas". Mesmos limites de antes: sem bucket, sem .env, sem commit nem push; arquivos autorizados acrescidos apenas de tests/test_dashboard_visual.py para este ajuste. Mostre a saída real e pare."
3. Confirmação do diff mínimo e varredura de todos os arquivos rastreados (17h48): "Confirmo o diff mínimo em tests/test_dashboard_visual.py (token -> cinza, nas linhas 27 e 28), sem outra mudança. Antes de editar, porém: o teste do scanner faz assert dentro de um laço e para no primeiro arquivo acusado, então pode haver outros arquivos rastreados com o mesmo problema escondidos atrás deste. Rode a função de detecção do scanner (importando _tracked_text_files e _contains_secret de tests/test_secrets_not_versioned.py, somente leitura, sem alterá-lo) sobre TODOS os arquivos rastreados e liste só os caminhos acusados e os números das linhas, sem imprimir o conteúdo. Se houver outros além de test_dashboard_visual.py, mostre o diff mínimo de cada um (apenas renomear identificador ou texto, sem mudar asserção ou lógica) e espere minha confirmação; se só houver este, aplique o diff confirmado. Depois rode py_compile, os testes do arquivo corrigido e a suíte completa (esperado 517 passando, 0 falhas) e registre em evidência com tee -a: a baseline 516/1 encontrada, a causa (identificador com marcador TOKEN em arquivo da T-41; o scanner só lê arquivos rastreados, por isso a suíte passou enquanto o arquivo estava fora do git), a correção e a baseline limpa. Sem bucket, sem .env, sem commit nem push. Depois aguarde meu "capturas antes prontas". Mostre a saída real e pare."
4. Aviso das capturas (17h56): "capturas antes prontas"

**Data:** 2026-12-10, prompt às 17h36, confirmação do plano às 17h41, mensagens às 17h45, 17h48 e 17h56 (Brasília)
- **Agente e modelo:** Codex, GPT-6 Luna (modelo padrão).
- **Arquivos alterados:** `dashboard/visual.py`, `dashboard/app_carteiras.py`, `dashboard/app_placar.py`, `tests/test_class_leaderboard.py` (só dois literais), `tests/test_dashboard_visual.py` (só um identificador), `tests/test_dashboard_rotulo_taxa.py` (novo) e `docs/evidencias/T-47_rotulo_taxa.txt` (novo) com as capturas, sem commit pelo agente.
- **Confirmação do plano:** o aluno aprovou o plano e o diff do teste existente, exigiu que as telas leiam a constante em tempo de execução, que a opção do seletor, a comparação e a chave da coluna de Carteiras venham da mesma expressão e que a parte da legenda ligada ao ADR-006 continue como hipótese. Na baseline apareceu uma falha do scanner de segredos (516 passando, 1 falhando) causada por um identificador `token` em `tests/test_dashboard_visual.py`, defeito da T-41 que só surgiu quando o arquivo foi versionado; o aluno autorizou o ajuste mínimo (`token` para `cinza`) e mandou varrer todos os arquivos rastreados.
- **Resultado:** o rótulo "origem: professor, mentoria de 05/12/2026" vem de `ROTULO_ORIGEM_TAXA` em `dashboard/visual.py` e aparece em Carteiras e no Placar; os demais usos de "hipótese, validação pendente" permanecem. Três dos quatro testes novos falharam antes do código e os quatro passam depois, três mutações reprovadas com baseline (rótulo antigo de volta, texto digitado no lugar da constante, rótulo trocado com valor alterado), 82 testes de telas afetadas e suíte completa com 521 passando, valores exibidos idênticos antes e depois nas capturas.
Prompt 69 (T-28): teste do README: comandos do pipeline, flags e lacunas de coleta (Codex)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-28 (specs/tasks.md), README com o comando do pipeline, o comando dos testes e os dias sem coleta. Leia AGENTS.md antes de tudo e siga-o. Requisitos: RF-04 e RF-15 (confira a linha da T-28 em specs/tasks.md e em specs/spec.md). Regras do projeto que valem aqui: nulo não é zero; dia sem coleta é lacuna declarada com data e motivo; credenciais nunca são lidas de .env por você nem impressas; esta tarefa não acessa o bucket; não crie requisito novo; hipótese é marcada como hipótese, validação pendente. Código e documentos existentes, só leitura salvo o que o plano confirmado autorizar: projeto_final/README.md (já atualizado pelo aluno em 10/12/2026), src/pipeline.py, src/publicar_carteira.py, src/collector.py, src/silver.py, src/gold.py, docs/evidencias/T-28_lacunas_coleta.txt, tests/test_secrets_not_versioned.py e os demais testes (para o padrão).

[R] Pedido
A verificação da T-28 exige um teste novo, tests/test_readme_pipeline_commands.py, que ainda não existe, e a execução real dos comandos. Crie o teste e registre a evidência. O README é do aluno: não o altere. Se o README não satisfizer um teste, pare e mostre a divergência e a correção proposta; o aluno decide.
Decisões já tomadas (não as reinterprete):
- O teste lê projeto_final/README.md e verifica, sem rede e sem bucket: (a) o README traz o comando do pipeline (python -m src.pipeline rebuild), o comando dos testes (python -m pytest), python -m src.publicar_carteira publicar e python -m streamlit run dashboard/app_home.py; (b) todo comando "python -m src.<modulo>" que aparece em blocos de código do README corresponde a um módulo existente em src/; (c) as flags documentadas para src.pipeline e src.publicar_carteira (por exemplo --fonte, --destino, --gravar, --confirmar-escrita-s3, --substituir-proprios, --raiz-local) existem de fato na ajuda do módulo (execute "python -m src.pipeline rebuild --help" e "python -m src.publicar_carteira publicar --help" por subprocess e confira); (d) a tabela de lacunas traz as datas 23, 24, 26, 27 e 30/11 com um motivo na mesma linha, e a data da PTAX recuperada (01/12/2026); (e) o texto do README não contém valor de credencial (reuse a função do scanner existente somente para leitura, sem alterá-lo; cuidado com a lição da T-41: evite nomes de variáveis com SECRET, PASSWORD ou TOKEN).
- Não altere tests/test_secrets_not_versioned.py nem qualquer teste existente. Arquivos que você pode criar: tests/test_readme_pipeline_commands.py e docs/evidencias/T-28_readme_pipeline.txt (com tee -a). Não altere src/, dashboard/, README, ADRs, specs, AGENTS.md nem requirements. Sem bucket, sem .env, sem pip install, sem git commit nem git push.
- Execução da verificação da tarefa, depois do teste: "python -m src.pipeline rebuild --fonte local --destino local" (simulação, sem --gravar) e "python -m pytest". Registre a saída real na evidência, sem valores de credenciais.
Mostre um plano em tópicos, curto, sem editar nada, com: 1. o que o README tem hoje para cada item (a) a (e), citando a linha; 2. as asserções do teste; 3. as mutações em cópia temporária fora do repositório, cada uma com baseline do mesmo teste passando: (i) remover o comando do pipeline da cópia do README; (ii) trocar um módulo por um nome inexistente; (iii) remover uma data de lacuna; (iv) acrescentar uma flag que a ajuda não tem; 4. pergunta aberta, se houver.

[A] Ajustes
Testes primeiro, com a falha antes (o teste não pode passar contra um README vazio). Depois da minha confirmação do plano: teste com a falha antes, implementação do teste, mutações com baseline, py_compile, a execução dos comandos e a suíte completa (baseline atual: 521; confirme). Grave as saídas com 2>&1 | tee -a em docs/evidencias/T-28_readme_pipeline.txt. Para cada asserção, explique na evidência que alteração do README ou do código faria o teste falhar. Proponha a mensagem de commit no formato tipo(T-xx): descrição [RF-yy] (teste em um commit; evidência em outro). Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos; depois da confirmação, a falha antes, o teste depois, as mutações com baseline, a saída dos comandos e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Codex (mensagens enviadas depois do prompt, na ordem):
1. Confirmação do plano (00h30): "Aprovo o plano. Respostas e ajustes: (1) Falha antes: execute primeiro o teste novo contra uma cópia temporária vazia do README (fora do repositório) e registre a falha real; só depois execute contra o README verdadeiro. Os itens (a) a (e) do plano, as quatro mutações com baseline e a ordem de execução ficam como você descreveu. (2) A contagem "517 testes" no README (linhas 17 e 123) é um texto do aluno, fora do escopo desta tarefa: não altere o README e não faça o teste depender de contagem de testes; registre na evidência a contagem real da suíte e a divergência com o README como observação, que eu corrijo depois. (3) No item (c), o teste deve conferir que TODA flag que o README documenta nos blocos de código dos comandos src.pipeline e src.publicar_carteira existe na ajuda real do módulo; não exija flags que o README não documenta (por exemplo --raiz-local). (4) No item (d), confira que as datas 23, 24, 26, 27 e 30/11 aparecem na mesma linha da tabela com uma palavra de motivo, e que 01/12/2026 aparece como data de recuperação da PTAX. (5) Baseline: confirme a contagem real da suíte antes de editar (esperado 521). Arquivos autorizados: tests/test_readme_pipeline_commands.py e docs/evidencias/T-28_readme_pipeline.txt (com tee -a). Evite nomes de variáveis com SECRET, PASSWORD ou TOKEN. Sem bucket, sem .env, sem pip install, sem git commit nem git push, sem tocar em README, src, dashboard, ADRs, specs, AGENTS.md ou testes existentes. Commits propostos: use RF-04 e RF-15, teste em um commit e evidência em outro. Ao terminar, mostre a saída real, liste as perguntas abertas e pare."

**Data:** 2026-12-11, prompt às 00h26, confirmação do plano às 00h30 (Brasília)
- **Agente e modelo:** Codex, GPT-6 Luna (modelo padrão).
- **Arquivos alterados:** `tests/test_readme_pipeline_commands.py` (novo) e `docs/evidencias/T-28_readme_pipeline.txt` (novo), sem commit pelo agente; README, `src/`, `dashboard/`, ADRs, specs e AGENTS.md não foram tocados.
- **Confirmação do plano:** o aluno aprovou o plano, exigiu que a falha viesse antes contra uma cópia vazia do README fora do repositório, que o teste não dependesse de contagem de testes, que conferisse toda flag documentada nos blocos de código contra a ajuda real do módulo (sem exigir flags não documentadas) e que as datas 23, 24, 26, 27 e 30/11 aparecessem na mesma linha com motivo e a PTAX recuperada em 01/12/2026; a contagem "517 testes" do README ficou como observação, corrigida depois pelo aluno.
- **Resultado:** cinco asserções (comandos obrigatórios, módulos `src.<módulo>` existentes, flags documentadas presentes na ajuda de `src.pipeline` e `src.publicar_carteira`, lacunas com motivo e recuperação da PTAX, ausência de credencial); falha mostrada contra README vazio, 5 passando contra o README real, quatro mutações detectadas, cada uma com baseline (a primeira tentativa da mutação de flag expôs um defeito do próprio teste, corrigido e registrado); baseline 521 e suíte final com 526 passando; simulação local do pipeline sem partições escritas; sem bucket, rede ou `.env`.

Prompt 70 (T-48): rastreabilidade dos requisitos e validação ATAM (Codex)

[C] Personagem
Você é o engenheiro que executa uma única tarefa do plano: T-48 (specs/tasks.md), rastreabilidade e validação ATAM. Leia AGENTS.md antes de tudo e siga-o, em especial o gate da etapa ATAM (docs/atam.md, docs/adr/ e docs/rastreabilidade.md: cenários de seis partes e uma linha por RF e RNF) e a frase da especificação que diz que o estado real de cada requisito é registrado na rastreabilidade. Regras do projeto que valem aqui: não invente número nem estado; hipótese é marcada como hipótese, validação pendente; credenciais nunca são lidas de .env por você nem impressas; esta tarefa não acessa o bucket; não crie requisito novo. Código e documentos existentes, só leitura: specs/spec.md, specs/plan.md, specs/tasks.md, docs/00_persona.md, docs/01_objetivos_negocio.md, docs/adr/ (ADR-001 a ADR-014), docs/evidencias/, src/, dashboard/, tests/ e o README.

[R] Pedido
O AGENTS.md define como última etapa a validação ATAM, mas docs/atam.md e docs/rastreabilidade.md não existem. Crie os dois documentos e um teste que os valide.
Decisões já tomadas (não as reinterprete):
- docs/rastreabilidade.md: uma linha para cada RF e cada RNF que existir em specs/spec.md (confira a lista real, inclusive RNF-06 se existir), com colunas: requisito, resumo em uma frase, tarefas do tasks.md que o atendem, código e teste principais (caminho), evidência (caminho em docs/evidencias/), ADR relacionado, estado real (somente "atendido", "parcial" ou "não atendido") e observação com a limitação declarada. O estado real vem de verificação: só marque "atendido" se existir teste ou evidência real que o comprove; na dúvida, "parcial" com o motivo. Não aceite a marca [X] de tasks.md como prova por si só. Cite, nas observações, as limitações já declaradas (por exemplo RF-09 e a verificação da semana de 09/10 a 13/10, a quantidade_carregados igual a 0 na P3, o drawdown de um dia, os dias sem preço de novembro, a taxa de 15% com origem do professor sem documento escrito).
- docs/atam.md: cenários de qualidade de seis partes (fonte do estímulo, estímulo, artefato, ambiente, resposta e medida da resposta) derivados dos RNF e dos riscos do plan.md, mais os pontos de sensibilidade e de compromisso (trade-offs) que o projeto realmente enfrenta (por exemplo imutabilidade do raw versus correção de dado, agenda do GitHub Actions versus lacunas de preço, reconstrução versus substituição controlada de derivados) e o ADR que registra cada decisão. Para cada cenário, diga como foi verificado (teste, evidência) e se ficou atendido, parcial ou pendente. Nada de medida inventada: se não houver medida, escreva "sem medida; validação pendente".
- Ao final de rastreabilidade.md, uma seção "Lacunas e pendências" com o que não ficou atendido e por quê.
- Teste novo, tests/test_rastreabilidade.py, sem rede e sem bucket: (a) cada RF e RNF de specs/spec.md aparece em exatamente uma linha de rastreabilidade.md e nenhum requisito inexistente aparece; (b) o estado real está em {atendido, parcial, não atendido}; (c) todo caminho citado como evidência, código, teste ou ADR existe no repositório; (d) toda tarefa citada existe em specs/tasks.md; (e) cada cenário de atam.md tem as seis partes não vazias e cita pelo menos um ADR existente; (f) nenhum valor de credencial nos dois arquivos (reuse o detector existente somente para leitura; evite nomes de variáveis com SECRET, PASSWORD ou TOKEN).
- Arquivos que você pode criar: docs/rastreabilidade.md, docs/atam.md, tests/test_rastreabilidade.py e docs/evidencias/T-48_rastreabilidade_atam.txt (com tee -a). Não altere src/, dashboard/, README, ADRs, specs, AGENTS.md, requirements nem testes existentes. Se a rastreabilidade exigir mudar algum deles, registre como pendência, não edite. Sem bucket, sem .env, sem pip install, sem git commit nem git push.
Mostre um plano em tópicos, sem editar nada, com: 1. o inventário dos requisitos reais de spec.md e o estado provisório de cada um, com a prova que você pretende citar (arquivo e linha ou nome do teste); 2. os cenários ATAM propostos; 3. os testes e as mutações em cópia temporária fora do repositório, cada uma com baseline passando: (i) remover uma linha de requisito; (ii) estado fora do conjunto permitido; (iii) caminho de evidência inexistente; (iv) cenário sem uma das seis partes; 4. perguntas abertas, listando cada requisito cujo estado depende de decisão do aluno.

[A] Ajustes
Testes primeiro, com a falha antes (não podem passar sem os documentos). Depois da minha confirmação do plano: falha antes, criação dos documentos, testes depois, mutações com baseline, py_compile e suíte completa (baseline atual: 521, mais os testes novos da T-28 se já existirem; confirme). Grave as saídas com 2>&1 | tee -a em docs/evidencias/T-48_rastreabilidade_atam.txt. Proponha mensagens de commit no formato tipo(T-xx): descrição [RF-yy] (documentos e teste em um commit; evidência em outro). Não afirme falha que você não mostrou; não declare sucesso sem a saída real. Mostre o plano e espere minha confirmação antes de editar qualquer arquivo.

[T] Tipo de saída
Plano em tópicos com arquivo e linha; depois da confirmação, a falha antes, os documentos, os testes depois, as mutações com baseline e a suíte completa.

[E] Extras
Ao terminar o plano, liste perguntas abertas e pare.

Respostas do aluno ao Codex (mensagens enviadas depois do prompt, na ordem):
1. Confirmação do plano (00h54): "Plano aprovado, com estes ajustes obrigatórios:
1) O documento final não pode conter "sujeito à revisão": cada requisito termina como atendido, parcial ou não atendido. Se a prova não bastar, é parcial, com a limitação escrita.
2) Antes de escrever, liste com ls todos os caminhos de testes e de evidências que serão citados; cite apenas caminhos que existem (por exemplo, a evidência da T-28 é docs/evidencias/T-28_readme_pipeline.txt, não T-28_lacunas_coleta.txt).
3) "atendido" exige ao menos um arquivo em tests/ ou docs/evidencias/ existente; ADR sozinho não prova. Adicione uma quinta mutação: linha "atendido" que cita só ADR deve ser rejeitada pelo teste.
4) Números nos cenários ATAM só se vierem de arquivo existente (cite o arquivo); caso contrário escreva "sem medida; validação pendente".
5) Adicione ao rastreabilidade.md uma seção "Limitações conhecidas" ligada ao requisito afetado, apenas com itens sustentados por arquivo: quantidade_carregados=0 na P3, drawdown de um dia em 0,00%, bloco JSON da P1 (ADR-012), rótulo do último eixo, capturas manuais, cinco dias de novembro sem preço, taxa de 15% sem documento escrito, enunciado da T-08 citando 41 testes contra 31 atuais.
Decisões do aluno sobre as perguntas abertas: RF-01/RF-03, RF-13 e RF-16 ficam PARCIAIS, com a pendência registrada. Não altere especificação, ADRs, código ou README.
Siga o fluxo: crie tests/test_rastreabilidade.py primeiro e mostre a falha antes dos documentos; depois crie os documentos; mutações em cópias temporárias fora do repositório, cada uma com baseline passando; py_compile; suíte completa (baseline 526); evidência com 2>&1 | tee -a. Sem bucket, sem .env, sem instalação, sem commit. Evite nomes de variável com SECRET, PASSWORD ou TOKEN."

**Data:** 2026-12-11, prompt às 00h47, confirmação do plano às 00h54 (Brasília)
- **Agente e modelo:** Codex, GPT-6 Luna (modelo padrão).
- **Arquivos alterados:** `docs/rastreabilidade.md`, `docs/atam.md`, `tests/test_rastreabilidade.py` e `docs/evidencias/T-48_rastreabilidade_atam.txt` (todos novos), sem commit pelo agente; README, `src/`, `dashboard/`, ADRs, specs e AGENTS.md não foram tocados.
- **Confirmação do plano:** o aluno aprovou o plano com cinco ajustes (nenhum "sujeito à revisão" no documento final, caminhos conferidos com `ls`, "atendido" exige teste ou evidência e não só ADR, números do ATAM só de arquivo existente, seção "Limitações conhecidas") e decidiu que RF-01/RF-03, RF-13 e RF-16 ficam parciais, com a pendência registrada.
- **Resultado:** 22 requisitos (16 RF e 6 RNF) em uma linha cada, estados verificados pelas provas citadas (parciais: RF-01, RF-03, RF-11, RF-13, RF-16 e RNF-04), seis cenários ATAM de seis partes com ADR, sensibilidades e compromissos, lacunas e limitações conhecidas; cinco testes falharam antes dos documentos e passaram depois, cinco mutações detectadas com baseline (linha removida, estado inválido, evidência inexistente, parte ATAM vazia, "atendido" só com ADR), `py_compile` com código zero e suíte final com 531 passando; sem bucket, rede ou `.env`.

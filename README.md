# dcs-2026-grupo-ProjetoDataViz

Data Collection and Storage, Grupo Projeto DataViz.

## Projeto final: Cartas Pokémon como Ativo de Coleção

Projeto individual (CaioBarthasar23). Coleção analisada: **SSP: SV08: Surging Sparks** (`group_id` 23651). Coleta diária de preços (TCGplayer, via TCGCSV), PTAX e CDI (Banco Central) para o bucket da turma; camadas raw, silver e gold; dashboard em Streamlit com cinco perguntas e o desafio das cinco carteiras de R$ 1.000.

**A documentação completa está em [`projeto_final/README.md`](projeto_final/README.md)**: arquitetura, comandos, regras de dados, carteiras, lacunas declaradas e limitações.

Resumo dos comandos, a partir de `projeto_final/`:

```bash
pip install -r requirements-gold.txt
python -m pytest                               # testes, sem rede e sem bucket
python -m streamlit run dashboard/app_home.py  # dashboard (lê data_local/)
```

Onde encontrar cada parte:

| O que | Onde |
|---|---|
| Código (coletor, silver, gold, pipeline, carteiras) | `projeto_final/src/` |
| Dashboard | `projeto_final/dashboard/` |
| Especificação, plano e tarefas | `projeto_final/specs/` |
| Decisões (ADRs), evidências por tarefa e registro de prompts | `projeto_final/docs/` |
| Coleta diária (GitHub Actions) | `.github/workflows/coleta-diaria.yml` |
| Regras para agentes de código | `projeto_final/AGENTS.md` |

As pastas de aula (`aula_*`) não fazem parte do projeto final.

============================= test session starts ==============================
platform linux -- Python 3.14.2, pytest-9.2.0, pluggy-1.7.0
rootdir: /workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final
plugins: platformdirs-4.14.0, anyio-4.15.1
collected 521 items

tests/test_carteiras_turma.py ....................................       [  6%]
tests/test_class_leaderboard.py ..................                       [ 10%]
tests/test_collection_comparison.py .............                        [ 12%]
tests/test_collector.py ....................                             [ 16%]
tests/test_dashboard_entrada.py .........                                [ 18%]
tests/test_dashboard_graficos.py ................                        [ 21%]
tests/test_dashboard_narrativa.py ....................                   [ 25%]
tests/test_dashboard_q1.py ..............                                [ 28%]
tests/test_dashboard_q2.py .........                                     [ 29%]
tests/test_dashboard_q3.py ..........                                    [ 31%]
tests/test_dashboard_q4.py ...........                                   [ 33%]
tests/test_dashboard_q5.py .................                             [ 37%]
tests/test_dashboard_rotulo_taxa.py ....                                 [ 37%]
tests/test_dashboard_visual.py .......                                   [ 39%]
tests/test_decomposition.py .........                                    [ 40%]
tests/test_fx_asof.py .....                                              [ 41%]
tests/test_gold_schema.py ........                                       [ 43%]
tests/test_pipeline.py ...........                                       [ 45%]
tests/test_pipeline_s3.py ................................               [ 51%]
tests/test_placar_real.py ...........                                    [ 53%]
tests/test_portfolio_dashboard.py .............                          [ 56%]
tests/test_portfolio_returns.py .................                        [ 59%]
tests/test_portfolio_selection.py .............................          [ 65%]
tests/test_prefix_isolation.py .......                                   [ 66%]
tests/test_ptax_backfill.py .......                                      [ 67%]
tests/test_publicar_carteira.py .......................                  [ 72%]
tests/test_rare_basket_stability.py ....                                 [ 72%]
tests/test_retroactive_load.py .......                                   [ 74%]
tests/test_return_risk_metrics.py ........................               [ 78%]
tests/test_s3_timeouts.py ..                                             [ 79%]
tests/test_sealed_vs_singles_metrics.py ...........                      [ 81%]
tests/test_secrets_not_versioned.py ..........                           [ 83%]
tests/test_silver.py ...............................                     [ 89%]
tests/test_silver_prefix.py ........                                     [ 90%]
tests/test_silver_retro_catalog.py .........                             [ 92%]
tests/test_substituicao_propria.py .................                     [ 95%]
tests/test_tcgcsv_limits.py .                                            [ 95%]
tests/test_value_concentration.py ..................                     [ 99%]
tests/test_workflow_schedule.py ...                                      [100%]

============================= 521 passed in 53.77s =============================

== T-28 — teste novo contra README temporário vazio (falha antes) ==
FF.F.                                                                    [100%]
=================================== FAILURES ===================================
___________________ test_readme_documents_required_commands ____________________

    def test_readme_documents_required_commands() -> None:
        text = _readme_text()
        for command in (
            "python -m src.pipeline rebuild",
            "python -m pytest",
            "python -m src.publicar_carteira publicar",
            "python -m streamlit run dashboard/app_home.py",
        ):
>           assert command in text, f"comando ausente no README: {command}"
E           AssertionError: comando ausente no README: python -m src.pipeline rebuild
E           assert 'python -m src.pipeline rebuild' in ''

tests/test_readme_pipeline_commands.py:40: AssertionError
_____________ test_readme_src_commands_reference_existing_modules ______________

    def test_readme_src_commands_reference_existing_modules() -> None:
        code = _code_blocks(_readme_text())
        modules = MODULE_COMMAND.findall(code)
>       assert modules, "nenhum comando python -m src.<módulo> em bloco de código"
E       AssertionError: nenhum comando python -m src.<módulo> em bloco de código
E       assert []

tests/test_readme_pipeline_commands.py:46: AssertionError
____________ test_readme_declares_collection_gaps_and_ptax_recovery ____________

    def test_readme_declares_collection_gaps_and_ptax_recovery() -> None:
        text = _readme_text()
        table_rows = [
            row.strip()
            for row in text.splitlines()
            if row.strip().startswith("|") and row.count("|") >= 3
        ]
        date_row = next(
            (
                row
                for row in table_rows
                if all(re.search(rf"\b{day}\b", row) for day in ("23", "24", "26", "27"))
                and re.search(r"\b30/11\b", row)
            ),
            None,
        )
>       assert date_row is not None, "tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha"
E       AssertionError: tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha
E       assert None is not None

tests/test_readme_pipeline_commands.py:107: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_documents_required_commands
FAILED tests/test_readme_pipeline_commands.py::test_readme_src_commands_reference_existing_modules
FAILED tests/test_readme_pipeline_commands.py::test_readme_declares_collection_gaps_and_ptax_recovery
3 failed, 2 passed in 0.37s

== T-28 — teste novo contra README do projeto ==
.....                                                                    [100%]
5 passed in 0.33s

== T-28 — mutações em cópias temporárias; cada baseline deve passar ==
Traceback (most recent call last):
  File "<string>", line 28, in <module>
    assert changed.returncode != 0, f"teste não detectou mutação: {label}"
           ^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: teste não detectou mutação: flag não suportada
-- Mutação 1: pipeline ausente | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.31s
-- Mutação 1: pipeline ausente | README mutado (esperado FAIL) --
F....                                                                    [100%]
=================================== FAILURES ===================================
___________________ test_readme_documents_required_commands ____________________

    def test_readme_documents_required_commands() -> None:
        text = _readme_text()
        for command in (
            "python -m src.pipeline rebuild",
            "python -m pytest",
            "python -m src.publicar_carteira publicar",
            "python -m streamlit run dashboard/app_home.py",
        ):
>           assert command in text, f"comando ausente no README: {command}"
E           AssertionError: comando ausente no README: python -m src.pipeline rebuild
E           assert 'python -m src.pipeline rebuild' in '# Cartas Pokémon como Ativo de Coleção\n\nProjeto individual de engenharia de dados e visualização (SDD, Spec-Driven ...ecificação (`spec.md`), o plano (`plan.md`) e as tarefas (`tasks.md`). Regras para agentes de código em `AGENTS.md`.\n'

tests/test_readme_pipeline_commands.py:40: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_documents_required_commands
1 failed, 4 passed in 0.34s
-- Mutação 2: módulo inexistente | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.33s
-- Mutação 2: módulo inexistente | README mutado (esperado FAIL) --
.F...                                                                    [100%]
=================================== FAILURES ===================================
_____________ test_readme_src_commands_reference_existing_modules ______________

    def test_readme_src_commands_reference_existing_modules() -> None:
        code = _code_blocks(_readme_text())
        modules = MODULE_COMMAND.findall(code)
        assert modules, "nenhum comando python -m src.<módulo> em bloco de código"
        for module in modules:
            relative = Path(*module.split("."))
>           assert (ROOT / relative.with_suffix(".py")).is_file() or (
                ROOT / relative / "__init__.py"
            ).is_file(), f"módulo documentado não existe: {module}"
E           AssertionError: módulo documentado não existe: src.inexistente
E           assert (False or False)
E            +  where False = is_file()
E            +    where is_file = (PosixPath('/workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final') / PosixPath('src/inexistente.py')).is_file
E            +      where PosixPath('src/inexistente.py') = with_suffix('.py')
E            +        where with_suffix = PosixPath('src/inexistente').with_suffix
E            +  and   False = is_file()
E            +    where is_file = ((PosixPath('/workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final') / PosixPath('src/inexistente')) / '__init__.py').is_file

tests/test_readme_pipeline_commands.py:49: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_src_commands_reference_existing_modules
1 failed, 4 passed in 0.36s
-- Mutação 3: data removida | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.31s
-- Mutação 3: data removida | README mutado (esperado FAIL) --
...F.                                                                    [100%]
=================================== FAILURES ===================================
____________ test_readme_declares_collection_gaps_and_ptax_recovery ____________

    def test_readme_declares_collection_gaps_and_ptax_recovery() -> None:
        text = _readme_text()
        table_rows = [
            row.strip()
            for row in text.splitlines()
            if row.strip().startswith("|") and row.count("|") >= 3
        ]
        date_row = next(
            (
                row
                for row in table_rows
                if all(re.search(rf"\b{day}\b", row) for day in ("23", "24", "26", "27"))
                and re.search(r"\b30/11\b", row)
            ),
            None,
        )
>       assert date_row is not None, "tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha"
E       AssertionError: tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha
E       assert None is not None

tests/test_readme_pipeline_commands.py:107: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_declares_collection_gaps_and_ptax_recovery
1 failed, 4 passed in 0.34s
-- Mutação 4: flag não suportada | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.39s
-- Mutação 4: flag não suportada | README mutado (esperado FAIL) --
.....                                                                    [100%]
5 passed in 0.33s

Nota de execução: a primeira rodada detectou as mutações 1–3, mas não a mutação 4 porque a extração inicial guardava apenas o nome do módulo. Corrigida a extração para reter o comando completo; rodada completa repetida abaixo, com baseline para cada mutação.
-- Mutação 1: pipeline ausente | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.44s
-- Mutação 1: pipeline ausente | README mutado (esperado FAIL) --
F....                                                                    [100%]
=================================== FAILURES ===================================
___________________ test_readme_documents_required_commands ____________________

    def test_readme_documents_required_commands() -> None:
        text = _readme_text()
        for command in (
            "python -m src.pipeline rebuild",
            "python -m pytest",
            "python -m src.publicar_carteira publicar",
            "python -m streamlit run dashboard/app_home.py",
        ):
>           assert command in text, f"comando ausente no README: {command}"
E           AssertionError: comando ausente no README: python -m src.pipeline rebuild
E           assert 'python -m src.pipeline rebuild' in '# Cartas Pokémon como Ativo de Coleção\n\nProjeto individual de engenharia de dados e visualização (SDD, Spec-Driven ...ecificação (`spec.md`), o plano (`plan.md`) e as tarefas (`tasks.md`). Regras para agentes de código em `AGENTS.md`.\n'

tests/test_readme_pipeline_commands.py:40: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_documents_required_commands
1 failed, 4 passed in 0.37s
-- Mutação 2: módulo inexistente | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.33s
-- Mutação 2: módulo inexistente | README mutado (esperado FAIL) --
.F...                                                                    [100%]
=================================== FAILURES ===================================
_____________ test_readme_src_commands_reference_existing_modules ______________

    def test_readme_src_commands_reference_existing_modules() -> None:
        code = _code_blocks(_readme_text())
        modules = MODULE_COMMAND.findall(code)
        assert modules, "nenhum comando python -m src.<módulo> em bloco de código"
        for module in modules:
            relative = Path(*module.split("."))
>           assert (ROOT / relative.with_suffix(".py")).is_file() or (
                ROOT / relative / "__init__.py"
            ).is_file(), f"módulo documentado não existe: {module}"
E           AssertionError: módulo documentado não existe: src.inexistente
E           assert (False or False)
E            +  where False = is_file()
E            +    where is_file = (PosixPath('/workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final') / PosixPath('src/inexistente.py')).is_file
E            +      where PosixPath('src/inexistente.py') = with_suffix('.py')
E            +        where with_suffix = PosixPath('src/inexistente').with_suffix
E            +  and   False = is_file()
E            +    where is_file = ((PosixPath('/workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final') / PosixPath('src/inexistente')) / '__init__.py').is_file

tests/test_readme_pipeline_commands.py:49: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_src_commands_reference_existing_modules
1 failed, 4 passed in 0.39s
-- Mutação 3: data removida | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.31s
-- Mutação 3: data removida | README mutado (esperado FAIL) --
...F.                                                                    [100%]
=================================== FAILURES ===================================
____________ test_readme_declares_collection_gaps_and_ptax_recovery ____________

    def test_readme_declares_collection_gaps_and_ptax_recovery() -> None:
        text = _readme_text()
        table_rows = [
            row.strip()
            for row in text.splitlines()
            if row.strip().startswith("|") and row.count("|") >= 3
        ]
        date_row = next(
            (
                row
                for row in table_rows
                if all(re.search(rf"\b{day}\b", row) for day in ("23", "24", "26", "27"))
                and re.search(r"\b30/11\b", row)
            ),
            None,
        )
>       assert date_row is not None, "tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha"
E       AssertionError: tabela de lacunas deve listar 23, 24, 26, 27 e 30/11 na mesma linha
E       assert None is not None

tests/test_readme_pipeline_commands.py:107: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_readme_declares_collection_gaps_and_ptax_recovery
1 failed, 4 passed in 0.35s
-- Mutação 4: flag não suportada | baseline intacto (esperado PASS) --
.....                                                                    [100%]
5 passed in 0.34s
-- Mutação 4: flag não suportada | README mutado (esperado FAIL) --
..F..                                                                    [100%]
=================================== FAILURES ===================================
______ test_documented_pipeline_and_publisher_flags_exist_in_module_help _______

    def test_documented_pipeline_and_publisher_flags_exist_in_module_help() -> None:
        code = _code_blocks(_readme_text())
        commands = [match.group(0) for match in SRC_COMMAND.finditer(code)]
        documented = {
            "src.pipeline": set(),
            "src.publicar_carteira": set(),
        }
        for command in commands:
            module = "src.pipeline" if "src.pipeline" in command else "src.publicar_carteira"
            documented[module].update(OPTION.findall(command))
    
        for module, subcommand in (
            ("src.pipeline", "rebuild"),
            ("src.publicar_carteira", "publicar"),
        ):
            help_text = _module_help(module, subcommand)
            available = set(OPTION.findall(help_text))
            missing = documented[module] - available
>           assert not missing, (
                f"flags documentadas sem suporte em {module}: {', '.join(sorted(missing))}"
            )
E           AssertionError: flags documentadas sem suporte em src.pipeline: --flag-inventada
E           assert not {'--flag-inventada'}

tests/test_readme_pipeline_commands.py:86: AssertionError
=========================== short test summary info ============================
FAILED tests/test_readme_pipeline_commands.py::test_documented_pipeline_and_publisher_flags_exist_in_module_help
1 failed, 4 passed in 0.13s
4/4 mutações detectadas; todos os 4 baselines passaram.

== Relação entre as asserções e regressões que as fazem falhar ==
1. Comandos obrigatórios: remover qualquer um dos quatro comandos do README faz test_readme_documents_required_commands falhar.
2. Módulos documentados: citar python -m src.<módulo> inexistente em bloco de código faz test_readme_src_commands_reference_existing_modules falhar.
3. Flags: incluir nos blocos uma flag não listada pela ajuda real do pipeline ou do publicador faz test_documented_pipeline_and_publisher_flags_exist_in_module_help falhar.
4. Lacunas: remover uma das cinco datas da linha da tabela, deixar o motivo vazio ou remover a referência da recuperação PTAX em 01/12/2026 faz test_readme_declares_collection_gaps_and_ptax_recovery falhar.
5. Credenciais: acrescentar ao README valor reconhecível pelo scanner existente faz test_readme_contains_no_credential_value falhar.
O teste executa as ajudas locais por subprocesso; não faz acesso de rede ou ao bucket.

Observação sobre o README: ele ainda informa 517 testes nas linhas 17 e 123; a suíte anterior à edição coletou e passou 521. O texto é mantido sem alteração, conforme instrução do aluno.

== Compilação do teste novo ==

== Reconstrução simulada local, sem --gravar ==
$ python -m src.pipeline rebuild --fonte local --destino local
{
  "contagens": {
    "gold": {
      "dim_acabamento": 3,
      "dim_colecao": 1,
      "dim_data": 14,
      "dim_produto": 289,
      "fato_cambio_diario": 1,
      "fato_preco_diario": 6339
    },
    "silver": {
      "cambio_diario": {
        "lidos": 1,
        "quarentena": 0,
        "validos": 1
      },
      "cdi_diario": {
        "lidos": 7,
        "quarentena": 0,
        "validos": 7
      },
      "colecao": {
        "lidos": 1,
        "quarentena": 0,
        "validos": 1
      },
      "preco_diario": {
        "lidos": 6339,
        "quarentena": 0,
        "validos": 6339
      },
      "produto": {
        "lidos": 289,
        "quarentena": 0,
        "validos": 289
      }
    }
  },
  "etapas_executadas": [
    "silver.rebuild",
    "gold.build"
  ],
  "etapas_puladas": [
    {
      "etapa": "coleta",
      "motivo": "T-27 reconstrói as camadas a partir do raw existente; não coleta."
    },
    {
      "etapa": "gravação",
      "motivo": "modo seguro de simulação; use --gravar para gravar."
    }
  ],
  "falha": null,
  "janela_lacunas": "hipótese, validação pendente: lacunas entre a primeira e a última data com prices.json no raw",
  "lacunas": [],
  "modo": "simulação",
  "particoes_gravadas": [],
  "particoes_lidas": [
    "raw/bcb_cdi/group_id=23651/data=2026-11-12/cdi.json",
    "raw/bcb_ptax/group_id=23651/data=2026-11-12/cotacao.json",
    "raw/tcgplayer/group_id=23651/data=2026-10-31/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-01/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-02/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-03/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-04/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-05/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-06/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-07/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-08/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-09/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-10/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-11/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-12/prices.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-12/products.json",
    "raw/tcgplayer/group_id=23651/data=2026-11-13/prices.json",
    "silver/cambio_diario/group_id=23651/cambio.parquet",
    "silver/colecao/group_id=23651/colecao.parquet",
    "silver/preco_diario/group_id=23651/data=2026-10-31/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-01/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-02/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-03/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-04/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-05/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-06/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-07/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-08/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-09/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-10/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-11/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-12/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-13/preco.parquet",
    "silver/produto/group_id=23651/produto.parquet"
  ],
  "particoes_orfas": [
    "silver/preco_diario/group_id=23651/data=2026-11-14/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-15/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-16/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-17/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-18/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-19/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-20/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-21/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-22/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-25/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-28/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-29/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-01/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-02/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-03/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-04/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-05/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-12-06/preco.parquet"
  ],
  "particoes_previstas": [
    "gold/group_id=23651/dim_acabamento.parquet",
    "gold/group_id=23651/dim_colecao.parquet",
    "gold/group_id=23651/dim_data.parquet",
    "gold/group_id=23651/dim_produto.parquet",
    "gold/group_id=23651/fato_cambio_diario.parquet",
    "gold/group_id=23651/fato_preco_diario.parquet",
    "silver/cambio_diario/group_id=23651/cambio.parquet",
    "silver/cdi_diario/group_id=23651/cdi.parquet",
    "silver/colecao/group_id=23651/colecao.parquet",
    "silver/preco_diario/group_id=23651/data=2026-10-31/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-01/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-02/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-03/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-04/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-05/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-06/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-07/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-08/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-09/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-10/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-11/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-12/preco.parquet",
    "silver/preco_diario/group_id=23651/data=2026-11-13/preco.parquet",
    "silver/produto/group_id=23651/produto.parquet"
  ]
}

== Suíte completa após T-28 ==
$ python -m pytest
============================= test session starts ==============================
platform linux -- Python 3.14.2, pytest-9.2.0, pluggy-1.7.0
rootdir: /workspaces/dcs-2026-grupo-ProjetoDataViz/projeto_final
plugins: platformdirs-4.14.0, anyio-4.15.1
collected 526 items

tests/test_carteiras_turma.py ....................................       [  6%]
tests/test_class_leaderboard.py ..................                       [ 10%]
tests/test_collection_comparison.py .............                        [ 12%]
tests/test_collector.py ....................                             [ 16%]
tests/test_dashboard_entrada.py .........                                [ 18%]
tests/test_dashboard_graficos.py ................                        [ 21%]
tests/test_dashboard_narrativa.py ....................                   [ 25%]
tests/test_dashboard_q1.py ..............                                [ 27%]
tests/test_dashboard_q2.py .........                                     [ 29%]
tests/test_dashboard_q3.py ..........                                    [ 31%]
tests/test_dashboard_q4.py ...........                                   [ 33%]
tests/test_dashboard_q5.py .................                             [ 36%]
tests/test_dashboard_rotulo_taxa.py ....                                 [ 37%]
tests/test_dashboard_visual.py .......                                   [ 38%]
tests/test_decomposition.py .........                                    [ 40%]
tests/test_fx_asof.py .....                                              [ 41%]
tests/test_gold_schema.py ........                                       [ 42%]
tests/test_pipeline.py ...........                                       [ 45%]
tests/test_pipeline_s3.py ................................               [ 51%]
tests/test_placar_real.py ...........                                    [ 53%]
tests/test_portfolio_dashboard.py .............                          [ 55%]
tests/test_portfolio_returns.py .................                        [ 58%]
tests/test_portfolio_selection.py .............................          [ 64%]
tests/test_prefix_isolation.py .......                                   [ 65%]
tests/test_ptax_backfill.py .......                                      [ 67%]
tests/test_publicar_carteira.py .......................                  [ 71%]
tests/test_rare_basket_stability.py ....                                 [ 72%]
tests/test_readme_pipeline_commands.py .....                             [ 73%]
tests/test_retroactive_load.py .......                                   [ 74%]
tests/test_return_risk_metrics.py ........................               [ 79%]
tests/test_s3_timeouts.py ..                                             [ 79%]
tests/test_sealed_vs_singles_metrics.py ...........                      [ 81%]
tests/test_secrets_not_versioned.py ..........                           [ 83%]
tests/test_silver.py ...............................                     [ 89%]
tests/test_silver_prefix.py ........                                     [ 90%]
tests/test_silver_retro_catalog.py .........                             [ 92%]
tests/test_substituicao_propria.py .................                     [ 95%]
tests/test_tcgcsv_limits.py .                                            [ 96%]
tests/test_value_concentration.py ..................                     [ 99%]
tests/test_workflow_schedule.py ...                                      [100%]

============================= 526 passed in 20.01s =============================

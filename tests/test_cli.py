import pytest

from metaheuristic_lab.cli import main


def test_running_with_no_command_prints_help(capsys):
    assert main([]) == 0
    assert "Metaheuristic Lab" in capsys.readouterr().out


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "mhlab" in capsys.readouterr().out


def test_run_prints_the_spread_not_just_one_number(capsys):
    exit_code = main(
        ["run", "--problem", "sphere", "--dimension", "2", "--runs", "5", "--budget", "200"]
    )
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "hill_climbing on sphere (d=2)" in output
    for field in ("best", "median", "IQR", "worst", "acceptance_rate"):
        assert field in output


def test_run_rejects_a_benchmark_that_does_not_exist():
    with pytest.raises(SystemExit) as exc:
        main(["run", "--problem", "ackley"])
    assert exc.value.code == 2

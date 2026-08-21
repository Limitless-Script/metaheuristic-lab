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

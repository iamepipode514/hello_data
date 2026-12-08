from hello_data import __version__
from hello_data.config import PROJECT_ROOT


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_project_root_has_pyproject() -> None:
    assert (PROJECT_ROOT / "pyproject.toml").exists()

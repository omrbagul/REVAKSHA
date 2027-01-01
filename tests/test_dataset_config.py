from pathlib import Path


def test_project_readme_describes_yathrix() -> None:
    readme = Path("README.md").read_text(encoding="utf-8")
    assert "# Yathrix" in readme
    assert "Intelligence Beyond Appearances" in readme
    assert "fake" in readme.lower()
    assert "not proof" in readme.lower()


def test_app_has_no_external_api_dependency() -> None:
    app = Path("app.py").read_text(encoding="utf-8")
    assert "streamlit" in app
    assert "requests" not in app.lower()
    assert "Yathrix" in app

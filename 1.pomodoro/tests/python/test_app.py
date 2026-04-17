from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


app_path = Path(__file__).resolve().parents[2] / "app.py"
spec = spec_from_file_location("pomodoro_app", app_path)
if spec is None or spec.loader is None:
    raise RuntimeError("Failed to load 1.pomodoro/app.py")

pomodoro_app = module_from_spec(spec)
spec.loader.exec_module(pomodoro_app)


def test_index_returns_ok() -> None:
    app = pomodoro_app.create_app()
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Pomodoro Timer" in response.data

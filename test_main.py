from streamlit.testing.v1 import AppTest


def test_app():
    app = AppTest.from_file("main.py").run()
    assert not app.exception
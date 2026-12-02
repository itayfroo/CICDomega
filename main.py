import streamlit as st
st.title("CI/CD learning")
st.text("By using a simple streamlit script im trying to understand the behaviour of\nA simple "
        "action ci/cd")
st.link_button("Go to repo",r"https://github.com/itayfroo/CICDomega.git")
st.code("""
name: Python CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v6

      - name: Set up Python
        uses: actions/setup-python@v6
        with:
          python-version: '3.14'
          cache: pip
          cache-dependency-path: |
            requirements.txt
            requirements-dev.txt

      - name: Install dependencies
        run: |
          python -m pip install -r requirements.txt
          python -m pip install -r requirements-dev.txt

      - name: Check syntax
        run: python -m compileall .

      - name: Run tests
        run: python -m pytest -v

      - name: Test Streamlit startup
        run: |
          streamlit run main.py > streamlit.log 2>&1 &
          sleep 10
          curl -f http://localhost:8501/_stcore/health

""")
st.image("pending.png")
st.image("sucsess.png")
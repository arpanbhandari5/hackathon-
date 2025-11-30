@echo off
call .venv_new\Scripts\activate
set PYTHONPATH=%CD%\.venv_new\Lib\site-packages
python app.py

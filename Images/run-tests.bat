@echo off
REM Lance les tests pytest dans l'environnement virtuel si présent
if exist .venv\Scripts\activate.bat (
  call .venv\Scripts\activate.bat
)
python -m pytest -q
pause

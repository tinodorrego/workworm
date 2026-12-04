$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
Remove-Item -LiteralPath '.\data\apagado' -ErrorAction SilentlyContinue  # lo vuelve a prender si se apago desde el tablero
& '.\.venv\Scripts\python.exe' -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --browser.gatherUsageStats false

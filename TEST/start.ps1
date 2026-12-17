param(
    [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

if (-not (Test-Path "$Root\.venv\Scripts\python.exe")) {
    Write-Host "Creating Python virtual environment..."
    python -m venv --system-site-packages "$Root\.venv"
    & "$Root\.venv\Scripts\pip.exe" install fastapi "uvicorn[standard]" pydantic reportlab httpx pytest pypdf
}

if (-not (Test-Path "$Root\frontend\dist\index.html")) {
    Write-Host "Building frontend bundle..."
    Push-Location "$Root\frontend"
    if (-not (Test-Path "node_modules")) {
        npm install
    }
    npm run build
    Pop-Location
}

Write-Host "Starting Tram Luyen Thi on http://127.0.0.1:$Port"
& "$Root\.venv\Scripts\uvicorn.exe" backend.main:app --host 127.0.0.1 --port $Port

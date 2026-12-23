$ErrorActionPreference = 'Stop'

if (Test-Path '.env') {
    Get-Content '.env' | ForEach-Object {
        if ($_ -match '^\s*([^#=]+)=(.*)$') {
            $envName = $matches[1].Trim()
            $envValue = $matches[2].Trim()
            if ($envValue -ne '') {
                [Environment]::SetEnvironmentVariable($envName, $envValue, 'Process')
            }
        }
    }
}

python -c "import fastapi, sqlalchemy, psycopg, pypdf; from groq import Groq" 2>$null
if ($LASTEXITCODE -ne 0) {
	Write-Host 'Project dependencies are missing. Install them with: python -m pip install -r requirements.txt' -ForegroundColor Yellow
	exit 1
}

if (-not $env:GROQ_API_KEY) {
    Write-Host 'GROQ_API_KEY is not set. The app will start, but AI generation will remain disabled.' -ForegroundColor Yellow
}

python -m uvicorn server:app --host 127.0.0.1 --port 8765

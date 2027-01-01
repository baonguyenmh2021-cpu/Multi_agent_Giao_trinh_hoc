$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    if (Test-Path ".venv") { throw "Existing .venv has no Windows interpreter. Move it aside manually; no deletion performed." }
    py -3.12 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "Install Python 3.12 with py launcher first." }
}
$p = ".\.venv\Scripts\python.exe"
& $p -c "import sys; assert sys.version_info[:2] == (3,12), sys.version"
if ($LASTEXITCODE -ne 0) { throw "Python 3.12 required." }
& $p -m pip install -r requirements-core.txt
if ($LASTEXITCODE -ne 0) { throw "Dependency install failed." }
& $p scripts/check_environment.py --test
exit $LASTEXITCODE

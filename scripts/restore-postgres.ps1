param(
    [Parameter(Mandatory = $true)]
    [string]$BackupFile
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $BackupFile)) { throw "Backup file not found." }
if (-not $env:PGDATABASE) { throw "PGDATABASE is required." }
if (-not $env:PGUSER) { throw "PGUSER is required." }

Write-Output "This operation restores data into the configured PostgreSQL database."
$confirmation = Read-Host "Type RESTORE to continue"
if ($confirmation -ne "RESTORE") { throw "Restore cancelled." }

pg_restore --clean --if-exists --dbname=$env:PGDATABASE $BackupFile

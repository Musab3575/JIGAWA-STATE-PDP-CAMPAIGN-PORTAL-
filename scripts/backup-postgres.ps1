$ErrorActionPreference = "Stop"

if (-not $env:PGDATABASE) { throw "PGDATABASE is required." }
if (-not $env:PGUSER) { throw "PGUSER is required." }

$backupDir = if ($env:BACKUP_DIR) { $env:BACKUP_DIR } else { Join-Path $PSScriptRoot "..\backups" }
New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$output = Join-Path $backupDir "jigawa_pdp_campaign_db-$stamp.dump"

pg_dump --format=custom --file=$output $env:PGDATABASE
Write-Output "Backup created: $output"

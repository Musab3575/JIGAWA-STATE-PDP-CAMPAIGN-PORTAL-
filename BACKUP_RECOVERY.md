# PostgreSQL Backup and Recovery

Set environment variables locally:

```powershell
$env:PGHOST = "localhost"
$env:PGPORT = "5432"
$env:PGDATABASE = "jigawa_pdp_campaign_db"
$env:PGUSER = "campaign"
$env:BACKUP_DIR = "C:\CampaignBackups"
```

Do not place the password in a command or script. Use `PGPASSWORD` through secure local tooling or a credential provider.

Create a timestamped custom-format backup:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\backup-postgres.ps1
```

Restore explicitly and with confirmation:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\restore-postgres.ps1 -BackupFile "C:\CampaignBackups\jigawa_pdp_campaign_db-20261220-120000.dump"
```

Restoration is not automatic and must never be used against the wrong database.

param(
    [ValidateSet("backup", "restore", "verify")]
    [string]$Action = "verify",
    [string]$HostName = "127.0.0.1",
    [int]$Port = 5433,
    [string]$DbUser = "english_mastery",
    [string]$DbName = "english_mastery",
    [string]$BackupFile = "$PSScriptRoot\..\backups\english_mastery.dump",
    [string]$TargetDbName = "english_mastery_restore_verify"
)

$ErrorActionPreference = "Stop"

function Resolve-PgBin {
    $cmd = Get-Command pg_dump -ErrorAction SilentlyContinue
    if ($cmd) { return Split-Path $cmd.Source -Parent }
    if (Test-Path "E:\EDP\bin\pg_dump.exe") { return "E:\EDP\bin" }
    throw "PostgreSQL binaries (pg_dump/pg_restore/psql) not found."
}

$PgBin = Resolve-PgBin
$PgDump = Join-Path $PgBin "pg_dump.exe"
$PgRestore = Join-Path $PgBin "pg_restore.exe"
$Psql = Join-Path $PgBin "psql.exe"

$BackupDir = Split-Path $BackupFile -Parent
if (!(Test-Path $BackupDir)) {
    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
}

switch ($Action) {
    "backup" {
        & $PgDump -h $HostName -p $Port -U $DbUser -Fc -f $BackupFile $DbName
        Write-Output "Backup created at $BackupFile"
    }
    "restore" {
        & $Psql -h $HostName -p $Port -U $DbUser -d postgres -c "DROP DATABASE IF EXISTS $TargetDbName;" | Out-Null
        & $Psql -h $HostName -p $Port -U $DbUser -d postgres -c "CREATE DATABASE $TargetDbName OWNER $DbUser;" | Out-Null
        & $PgRestore -h $HostName -p $Port -U $DbUser -d $TargetDbName --no-owner $BackupFile
        Write-Output "Restored $BackupFile into $TargetDbName"
    }
    "verify" {
        & $PSCommandPath -Action backup -HostName $HostName -Port $Port -DbUser $DbUser -DbName $DbName -BackupFile $BackupFile
        & $PSCommandPath -Action restore -HostName $HostName -Port $Port -DbUser $DbUser -BackupFile $BackupFile -TargetDbName $TargetDbName
        $origTopics = (& $Psql -h $HostName -p $Port -U $DbUser -d $DbName -tAc "SELECT COUNT(*) FROM curriculum_topic;").Trim()
        $restTopics = (& $Psql -h $HostName -p $Port -U $DbUser -d $TargetDbName -tAc "SELECT COUNT(*) FROM curriculum_topic;").Trim()
        $origLessons = (& $Psql -h $HostName -p $Port -U $DbUser -d $DbName -tAc "SELECT COUNT(*) FROM curriculum_lesson;").Trim()
        $restLessons = (& $Psql -h $HostName -p $Port -U $DbUser -d $TargetDbName -tAc "SELECT COUNT(*) FROM curriculum_lesson;").Trim()
        # Clean up verification database
        & $Psql -h $HostName -p $Port -U $DbUser -d postgres -c "DROP DATABASE IF EXISTS $TargetDbName;" | Out-Null
        if ($origTopics -ne $restTopics -or $origLessons -ne $restLessons) {
            throw "Restore verification mismatch! Topics ($origTopics vs $restTopics), Lessons ($origLessons vs $restLessons)."
        }
        Write-Output "Backup/Restore VERIFIED: topics=$restTopics, lessons=$restLessons matched cleanly in fresh PostgreSQL database."
    }
}

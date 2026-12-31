param(
    [ValidateSet("init", "start", "stop", "status", "reset")]
    [string]$Action = "status",
    [int]$Port = 5433,
    [string]$DataDir = "$PSScriptRoot\..\.local_pg\data",
    [string]$LogFile = "$PSScriptRoot\..\.local_pg\postgres.log",
    [string]$DbUser = "english_mastery",
    [string]$DbName = "english_mastery",
    [string]$DbPassword = "localdev_change_me"
)

$ErrorActionPreference = "Stop"

function Resolve-PgBin {
    $cmd = Get-Command initdb -ErrorAction SilentlyContinue
    if ($cmd) { return Split-Path $cmd.Source -Parent }
    if (Test-Path "E:\EDP\bin\initdb.exe") { return "E:\EDP\bin" }
    throw "PostgreSQL binaries (initdb/pg_ctl) not found in PATH or E:\EDP\bin."
}

$PgBin = Resolve-PgBin
$InitDb = Join-Path $PgBin "initdb.exe"
$PgCtl = Join-Path $PgBin "pg_ctl.exe"
$Psql = Join-Path $PgBin "psql.exe"
$PgIsReady = Join-Path $PgBin "pg_isready.exe"

$ResolvedRoot = Split-Path $DataDir -Parent
if (!(Test-Path $ResolvedRoot)) {
    New-Item -ItemType Directory -Path $ResolvedRoot -Force | Out-Null
}

switch ($Action) {
    "init" {
        if (!(Test-Path (Join-Path $DataDir "PG_VERSION"))) {
            New-Item -ItemType Directory -Path $DataDir -Force | Out-Null
            & $InitDb -D $DataDir -U $DbUser --auth=trust --encoding=UTF8 --locale=C | Out-Null
            Add-Content -Path (Join-Path $DataDir "postgresql.conf") -Value "`nport = $Port`nlisten_addresses = '127.0.0.1'`n"
        }
        & $PgCtl -D $DataDir -l $LogFile -o "-p $Port -h 127.0.0.1" start
        Start-Sleep -Seconds 2
        & $Psql -h 127.0.0.1 -p $Port -U $DbUser -d postgres -c "ALTER USER $DbUser WITH PASSWORD '$DbPassword' CREATEDB;" | Out-Null
        $exists = & $Psql -h 127.0.0.1 -p $Port -U $DbUser -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname='$DbName';"
        if (("$exists").Trim() -ne "1") {
            & $Psql -h 127.0.0.1 -p $Port -U $DbUser -d postgres -c "CREATE DATABASE $DbName OWNER $DbUser;" | Out-Null
        }
        Write-Output "Local PostgreSQL initialized and running on 127.0.0.1:$Port (db=$DbName, user=$DbUser)"
    }
    "start" {
        if (!(Test-Path (Join-Path $DataDir "PG_VERSION"))) {
            & $PSCommandPath -Action init -Port $Port
        } else {
            & $PgCtl -D $DataDir -l $LogFile -o "-p $Port -h 127.0.0.1" start
            Write-Output "Local PostgreSQL started on 127.0.0.1:$Port"
        }
    }
    "stop" {
        if (Test-Path (Join-Path $DataDir "postmaster.pid")) {
            & $PgCtl -D $DataDir stop -m fast
        }
    }
    "status" {
        & $PgIsReady -h 127.0.0.1 -p $Port
    }
    "reset" {
        if (Test-Path (Join-Path $DataDir "postmaster.pid")) {
            & $PgCtl -D $DataDir stop -m immediate
        }
        if (Test-Path $DataDir) {
            Remove-Item -Recurse -Force $DataDir
        }
        & $PSCommandPath -Action init -Port $Port
    }
}

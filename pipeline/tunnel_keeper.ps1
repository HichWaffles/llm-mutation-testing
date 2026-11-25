# Keeps an SSH tunnel from this laptop to the desktop, where the pipeline runs since 2026-11-25.
# Forwards http://localhost:8780 here to the desktop's web interface (desktop Windows localhost:8780 reaches its
# WSL). Tries Tailscale first (works at home and away), then the home network.
# Start it outside any session, through WMI (a Start-Process child dies with the session):
#   Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{CommandLine='powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File <this file>'}
# 2026-11-26: a tunnel can stay up as a process while nothing gets through (stuck relay), so it is judged by
# whether the page loads; and the "can I reach the desktop" check has a time limit (it once hung for minutes).
$log = Join-Path $PSScriptRoot "..\results\logs\tunnel.log"
$hosts = @("100.98.173.36", "192.168.1.253")
$opts = "-o BatchMode=yes -o ConnectTimeout=8 -o ServerAliveInterval=5 -o ServerAliveCountMax=2"
$fails = 0
function Write-Log($msg) { Add-Content $log "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $msg" }
function Test-Page {
    try { (Invoke-WebRequest "http://127.0.0.1:8780/" -UseBasicParsing -TimeoutSec 15).StatusCode -eq 200 } catch { $false }
}
function Test-Host($h) {
    $p = Start-Process ssh.exe -ArgumentList "$opts Hich@$h `"echo ok`"" -WindowStyle Hidden -PassThru
    if (-not $p.WaitForExit(20000)) { $p.Kill(); return $false }
    return $p.ExitCode -eq 0
}
while ($true) {
    $tunnels = @(Get-CimInstance Win32_Process -Filter "Name = 'ssh.exe'" | Where-Object { $_.CommandLine -like '*8780:127.0.0.1:8780*' })
    if ($tunnels.Count -gt 0) {
        if (Test-Page) { $fails = 0 } else { $fails++ }
        if ($fails -ge 2) {                       # up as a process, but nothing gets through for a minute
            $tunnels | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
            Write-Log "tunnel was up but the page didn't load; stopped it"
            $tunnels = @(); $fails = 0
        }
    }
    if ($tunnels.Count -eq 0) {
        foreach ($h in $hosts) {
            if (Test-Host $h) {
                Start-Process -FilePath "ssh.exe" -WindowStyle Hidden -ArgumentList (
                    "-o BatchMode=yes -o ExitOnForwardFailure=yes -o ServerAliveInterval=15 -o ServerAliveCountMax=3 -N " +
                    "-L 127.0.0.1:8780:127.0.0.1:8780 Hich@$h")
                Write-Log "tunnel to the desktop web interface (re)started via $h"
                break
            }
        }
    }
    Start-Sleep 30
}

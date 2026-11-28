param([string]$Titulo = "Estado Docker")
[Console]::Title = $Titulo
Write-Host "=== $Titulo ===" -ForegroundColor Cyan
Write-Host "Equipo: $env:COMPUTERNAME   Fecha: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host "`n--- docker images (imagen del examen) ---"
docker images portal-analisis-cng2403 --format "table {{.Repository}}:{{.Tag}}`t{{.ID}}`t{{.Size}}"
Write-Host "`n--- docker ps -a (contenedores) ---"
docker ps -a --format "table {{.Names}}`t{{.Status}}`t{{.Ports}}"
Write-Host "`n--- fin de la consulta ---" -ForegroundColor DarkGray
Start-Sleep -Seconds 90

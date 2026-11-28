param(
  [string]$Titulo = "Repositorio desechable",
  [string]$Ruta = "C:\Users\Adan GL\Downloads\examen-borrado-227O00989"
)
[Console]::Title = $Titulo
Write-Host "=== $Titulo ===" -ForegroundColor Cyan
Write-Host "Ruta local: $Ruta"
Write-Host "Existe README.md local: $(Test-Path -LiteralPath (Join-Path $Ruta 'README.md'))"
Write-Host "`n--- contenido local ---"
Get-Content -LiteralPath (Join-Path $Ruta 'README.md')
Write-Host "`n--- git log local ---"
git -C $Ruta log --oneline --decorate -n 5
Write-Host "`n--- fin de la consulta ---" -ForegroundColor DarkGray
Start-Sleep -Seconds 90

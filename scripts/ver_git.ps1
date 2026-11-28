param([string]$Titulo = "Estado Git")
[Console]::Title = $Titulo
Write-Host "=== $Titulo ===" -ForegroundColor Cyan
Write-Host "Repositorio: $(Get-Location)"
Write-Host "`n--- git status ---"
git status --short --branch
Write-Host "`n--- git remote -v ---"
git remote -v
Write-Host "`n--- git branch -v ---"
git branch -v
Write-Host "`n--- git log ---"
git log --oneline --decorate --graph --all -n 12
Write-Host "`n--- fin de la consulta ---" -ForegroundColor DarkGray
Start-Sleep -Seconds 90

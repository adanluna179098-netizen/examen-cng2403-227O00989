param(
  [Parameter(Mandatory=$true)][string]$Titulo,
  [Parameter(Mandatory=$true)][string]$Ruta,
  [Parameter(Mandatory=$true)][string]$Salida
)
$script = Join-Path $PSScriptRoot 'ver_borrado.ps1'
$argLine = "-NoExit -ExecutionPolicy Bypass -File `"$script`" -Titulo `"$Titulo`" -Ruta `"$Ruta`""
$p = Start-Process powershell.exe -ArgumentList $argLine -PassThru -WindowStyle Normal
Start-Sleep -Seconds 5
"Ventana: $($p.MainWindowTitle)"
$wsh = New-Object -ComObject WScript.Shell
$wsh.AppActivate($p.Id) | Out-Null
& (Join-Path $PSScriptRoot 'capturar_pantalla.ps1') -Ruta $Salida -ProcessId $p.Id
Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue

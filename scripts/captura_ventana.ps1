param(
  [Parameter(Mandatory=$true)][string]$Script,
  [string]$Titulo = "Estado Docker",
  [Parameter(Mandatory=$true)][string]$Salida
)
$argLine = "-NoExit -ExecutionPolicy Bypass -File `"$Script`" -Titulo `"$Titulo`""
$p = Start-Process powershell.exe -ArgumentList $argLine -PassThru -WindowStyle Normal
Start-Sleep -Seconds 5
$p.Refresh()
"Ventana: $($p.MainWindowTitle)"
$wsh = New-Object -ComObject WScript.Shell
$wsh.AppActivate($p.Id) | Out-Null
& (Join-Path $PSScriptRoot 'capturar_pantalla.ps1') -Ruta $Salida -ProcessId $p.Id
Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue

param(
  [Parameter(Mandatory=$true)][string]$Url,
  [Parameter(Mandatory=$true)][string]$Salida,
  [int]$Espera = 7
)
$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$perfil = Join-Path $env:TEMP ("edge_cng_" + [guid]::NewGuid().ToString("N"))
$argLine = "--user-data-dir=`"$perfil`" --no-first-run --no-default-browser-check --new-window `"$Url`""
$p = Start-Process -FilePath $edge -ArgumentList $argLine -PassThru
Start-Sleep -Seconds $Espera
$p.Refresh()
"Ventana: $($p.MainWindowTitle)"
$wsh = New-Object -ComObject WScript.Shell
$wsh.AppActivate($p.Id) | Out-Null
& (Join-Path $PSScriptRoot 'capturar_pantalla.ps1') -Ruta $Salida -ProcessId $p.Id
Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue

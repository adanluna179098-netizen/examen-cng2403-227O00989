param(
  [Parameter(Mandatory=$true)][int]$ProcessId,
  [Parameter(Mandatory=$true)][string]$Ruta
)
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win32Max {
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
}
"@
$p = Get-Process -Id $ProcessId -ErrorAction Stop
$h = $p.MainWindowHandle
[Win32Max]::ShowWindow($h, 3) | Out-Null
[Win32Max]::SetForegroundWindow($h) | Out-Null
Start-Sleep -Seconds 2
$wsh = New-Object -ComObject WScript.Shell
$wsh.AppActivate($ProcessId) | Out-Null
& (Join-Path $PSScriptRoot 'capturar_pantalla.ps1') -Ruta $Ruta -ProcessId $ProcessId

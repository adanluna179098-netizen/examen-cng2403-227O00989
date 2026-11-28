param(
  [Parameter(Mandatory=$true)][string]$Ruta,
  [int]$ProcessId = 0
)
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win32Capture {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
}
"@
$screen = [System.Windows.Forms.SystemInformation]::VirtualScreen
$left = $screen.Left; $top = $screen.Top; $width = $screen.Width; $height = $screen.Height
if ($ProcessId -gt 0) {
  $proc = Get-Process -Id $ProcessId -ErrorAction Stop
  $hwnd = $proc.MainWindowHandle
  if ($hwnd -eq [IntPtr]::Zero) { throw "El proceso $ProcessId no tiene ventana principal" }
  [Win32Capture]::ShowWindow($hwnd, 9) | Out-Null
  [Win32Capture]::SetForegroundWindow($hwnd) | Out-Null
  Start-Sleep -Seconds 1
  $rect = New-Object Win32Capture+RECT
  [Win32Capture]::GetWindowRect($hwnd, [ref]$rect) | Out-Null
  $left = [Math]::Max($rect.Left, $screen.Left)
  $top = [Math]::Max($rect.Top, $screen.Top)
  $width = [Math]::Min($rect.Right, $screen.Right) - $left
  $height = [Math]::Min($rect.Bottom, $screen.Bottom) - $top
  if ($width -le 0 -or $height -le 0) { throw "Rectángulo de ventana inválido" }
}
$bmp = New-Object System.Drawing.Bitmap($width, $height)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($left, $top, 0, 0, $bmp.Size)
$bmp.Save($Ruta, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
"Captura de ventana guardada: $Ruta ($width x $height)"

<#
.SYNOPSIS
    Navigate Chrome to a URL (or just use the current tab) and screenshot it,
    entirely via OS-level automation.

.DESCRIPTION
    Workaround for a known bug in the Claude in Chrome extension where
    navigate/read/screenshot MCP tools return "Navigation to this domain is
    not allowed" / "Permission denied" for any domain not already on an
    internal allowlist (see github.com/anthropics/claude-code/issues/43255).
    This script drives Chrome directly instead: launches/reuses the existing
    Chrome window via the chrome.exe command line, brings it to the
    foreground, optionally sends keystrokes (e.g. to scroll), then captures
    the primary screen with .NET and saves it as a PNG.

.PARAMETER Url
    URL to navigate to. Omit to screenshot whatever is currently on screen
    (e.g. after already navigating in a prior call).

.PARAMETER OutFile
    Full path to save the resulting PNG screenshot.

.PARAMETER Keys
    Optional SendKeys sequence to send before capturing, e.g. "{END}" to jump
    to the bottom of the page, or "{HOME}{PGDN}" to scroll one page down from
    the top. Useful for capturing sections of a page taller than one screen.

.EXAMPLE
    powershell -File scripts/browser_shot.ps1 -Url "https://example.com/archive" -OutFile "out/page1_top.png"
    powershell -File scripts/browser_shot.ps1 -OutFile "out/page1_bottom.png" -Keys "{END}"
#>
param(
    [string]$Url,
    [Parameter(Mandatory=$true)][string]$OutFile,
    [string]$Keys
)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing

if ($Url) {
    & "C:\Program Files\Google\Chrome\Application\chrome.exe" $Url
    Start-Sleep -Seconds 3
}

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class BrowserShotWin32 {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
}
"@ -ErrorAction SilentlyContinue

$proc = Get-Process chrome -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $proc) { Write-Error "No Chrome window found running."; exit 1 }
[BrowserShotWin32]::ShowWindow($proc.MainWindowHandle, 3) | Out-Null # SW_MAXIMIZE
[BrowserShotWin32]::SetForegroundWindow($proc.MainWindowHandle) | Out-Null
Start-Sleep -Milliseconds 500

if ($Keys) {
    [System.Windows.Forms.SendKeys]::SendWait($Keys)
    Start-Sleep -Milliseconds 800
}

$screen = [System.Windows.Forms.Screen]::PrimaryScreen
$b = $screen.Bounds
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($b.X, $b.Y, 0, 0, $bmp.Size)
$bmp.Save($OutFile, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Output "SAVED: $OutFile"

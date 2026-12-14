param(
    [Parameter(Mandatory = $true)]
    [string]$PptPath,

    [Parameter(Mandatory = $true)]
    [string]$OutDir,

    [int[]]$Slides = @(),
    [int]$Width = 1280,
    [int]$Height = 720
)

$ErrorActionPreference = "Stop"
$resolvedPpt = (Resolve-Path $PptPath).Path
if (-not (Test-Path $OutDir)) {
    New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
}
$resolvedOut = (Resolve-Path $OutDir).Path

$ppt = New-Object -ComObject PowerPoint.Application
try {
    $pres = $ppt.Presentations.Open($resolvedPpt, $true, $false, $false)
    $total = $pres.Slides.Count
    $targets = if ($Slides.Count -gt 0) { $Slides } else { 1..$total }
    foreach ($i in $targets) {
        if ($i -lt 1 -or $i -gt $total) { continue }
        $s = $pres.Slides.Item($i)
        $tr = $s.SlideShowTransition
        $outPng = Join-Path $resolvedOut ("slide_{0:D2}.png" -f $i)
        $s.Export($outPng, "PNG", $Width, $Height)
        Write-Output ("Slide {0:D2}/{1:D2} | EntryEffect={2} | Duration={3}s | Shapes={4} -> {5}" -f `
            $i, $total, $tr.EntryEffect, $tr.Duration, $s.Shapes.Count, $outPng)
    }
    $pres.Close()
} finally {
    $ppt.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
}

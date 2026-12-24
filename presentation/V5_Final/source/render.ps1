$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $PSScriptRoot
$name = 'Data_Lakehouse_Bao_Ve_V5_Final_25Slides'
python (Join-Path $PSScriptRoot 'build.py')
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
$folder = Join-Path $base 'renders'
[void](New-Item -ItemType Directory -Force -Path $folder)
$app = New-Object -ComObject PowerPoint.Application
$deck = $app.Presentations.Open((Join-Path $base ($name+'.pptx')), -1, 0, 0)
try {
    if ($deck.Slides.Count -ne 25) { throw 'Wrong number of slides' }
    $deck.SaveAs((Join-Path $base ($name+'.pdf')), 32)
    foreach ($slide in $deck.Slides) {
        $slide.Export((Join-Path $folder ('slide_{0:D2}.png' -f $slide.SlideIndex)), 'PNG', 1920, 1080)
    }
} finally { $deck.Close() }
python (Join-Path $PSScriptRoot 'verify.py')
if ($LASTEXITCODE -ne 0) { throw 'Verification failed' }

$dir = Split-Path -Parent $MyInvocation.MyCommand.Path

# ==== INDEX.HTML ====
$path = Join-Path $dir 'index.html'
$content = Get-Content $path -Raw -Encoding UTF8
$content = $content -replace '>6\+ Years of Impact<', '>A New Dawn<'
$content = $content -replace '>100K\+ Youth to Be Trained<', '>100K+ Youth to Target<'
$content = $content -replace '>6\+ Years of Transformation<', '>A Vision for Transformation<'
$content = $content -replace '2020 Est. Monrovia', 'Founded in Monrovia'
$content = $content -replace 'Since our founding, we have focused', 'Since our founding, we have been focused'
$content | Set-Content $path -Encoding UTF8
Write-Host "Updated index.html"

# ==== IMPACT.HTML ====
$path = Join-Path $dir 'impact.html'
$content = Get-Content $path -Raw -Encoding UTF8
$content = $content -replace '>Five Years of Expanding Reach<', '>Our Vision for Expanding Reach<'
$content = $content -replace 'Since our founding, the Joshua Legacy Foundation has been committed', 'As a newly established foundation, the Joshua Legacy Foundation is committed'
$content = $content -replace 'Our impact extends across Liberia, reaching at-risk youth', 'Our mission is to extend across Liberia, reaching at-risk youth'
$content = $content -replace 'Over the past half-decade', 'Looking forward'
$content = $content -replace 'our programs have expanded', 'our programs will expand'
$content = $content -replace '>6\+<', '>A New Dawn<'
$content = $content -replace '>Years of Impact<', '>Our Shared Vision<'
$content | Set-Content $path -Encoding UTF8
Write-Host "Updated impact.html"

# ==== ABOUT.HTML ====
$path = Join-Path $dir 'about.html'
$content = Get-Content $path -Raw -Encoding UTF8
$content = $content -replace 'Incorporated and registered in Liberia in 2020', 'Newly incorporated and registered in Liberia'
$content = $content -replace 'Since its inception, TJLF has been laying', 'TJLF is laying'
$content | Set-Content $path -Encoding UTF8
Write-Host "Updated about.html"

# ==== ADDITION.HTML ====
$path = Join-Path $dir 'addition.html'
$content = Get-Content $path -Raw -Encoding UTF8
$content = $content -replace 'Long-term tracking shows continued positive outcomes years after program participation.', 'Our programs are designed to create lasting transformation, with frameworks built to ensure positive outcomes long after program participation.'
$content | Set-Content $path -Encoding UTF8
Write-Host "Updated addition.html"

Write-Host "=== NGO Context Updates Done ==="

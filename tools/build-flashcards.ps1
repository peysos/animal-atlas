# Rebuilds flashcards-data.js from full-animal-tree.html.
# Cards = every extinct genus, every extinct order with no family children, and every extinct family with no genus children.
# Existing bios are kept. A new card with no bio gets its chart subtitle as a placeholder and is listed so a proper bio can be written.
# Optional: -BiosJson path\to\bios.json ({"Name": "bio", ...}) adds or replaces bios.
param([string]$BiosJson = '')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$html = [IO.File]::ReadAllText("$root\full-animal-tree.html", [Text.Encoding]::UTF8)
$rows = [regex]::Match($html, 'const S=`([^`]*)`').Groups[1].Value.Split(';') | Where-Object { $_ }
$nodes = [ordered]@{}; $kids = @{}
foreach ($r in $rows) { $f = $r.Split('|'); $nodes[$f[0]] = @{ id = $f[0]; parent = $f[1]; title = $f[2]; sub = $f[3]; kind = $f[4]; ext = ($f[5] -eq 'a-ext') }; if (-not $kids.ContainsKey($f[1])) { $kids[$f[1]] = @() }; $kids[$f[1]] += $f[0] }

$bios = @{}
$dataPath = "$root\flashcards-data.js"
if (Test-Path $dataPath) {
  $m = [regex]::Match([IO.File]::ReadAllText($dataPath, [Text.Encoding]::UTF8), 'window\.ANIMAL_ATLAS_FLASHCARDS = (\[.*\]);')
  if ($m.Success) { foreach ($c in ($m.Groups[1].Value | ConvertFrom-Json)) { if ($c.b -and $c.b -ne $c.s) { $bios[$c.n] = $c.b } } }
}
if ($BiosJson) { $extra = Get-Content $BiosJson -Raw -Encoding UTF8 | ConvertFrom-Json; foreach ($p in $extra.PSObject.Properties) { $bios[$p.Name] = $p.Value } }

$rankOrder = @{ order = 0; family = 1; genus = 2 }
$cards = @(); $placeholders = @()
foreach ($n in $nodes.Values) {
  if (-not $n.ext) { continue }
  $ch = @(); if ($kids.ContainsKey($n.id)) { $ch = $kids[$n.id] | ForEach-Object { $nodes[$_].kind } }
  $take = ($n.kind -eq 'genus') -or ($n.kind -eq 'order' -and -not ($ch -contains 'family')) -or ($n.kind -eq 'family' -and -not ($ch -contains 'genus'))
  if (-not $take) { continue }
  $bio = $bios[$n.title]
  if (-not $bio) { $bio = $n.sub; $placeholders += $n.title }
  $cards += [ordered]@{ n = $n.title; r = $n.kind; p = $nodes[$n.parent].title; s = $n.sub; b = $bio }
}
$cards = $cards | Sort-Object @{ e = { $rankOrder[$_.r] } }, @{ e = { $_.n } }
$json = ($cards | ConvertTo-Json -Depth 3 -Compress)
$js = "// Extinct-animal flashcards: every extinct order without families, family without genera, and genus on the chart.`n// Generated from full-animal-tree.html plus hand-written bios. n = name, r = rank, p = parent group, s = chart subtitle, b = bio.`nwindow.ANIMAL_ATLAS_FLASHCARDS = $json;`n"
[IO.File]::WriteAllText($dataPath, $js, (New-Object System.Text.UTF8Encoding($false)))
$counts = @{ order = 0; family = 0; genus = 0 }; foreach ($c in $cards) { $counts[$c.r]++ }
"Flashcards: $($cards.Count) (orders $($counts.order), families $($counts.family), genera $($counts.genus))"
if ($placeholders.Count) { "Needs a written bio (subtitle used for now): $($placeholders -join ', ')" } else { 'Every card has a written bio.' }

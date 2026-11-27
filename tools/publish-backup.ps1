# Publishes an entry-editor backup (Download backup) to the site.
# Each image is written as its own file in entry-images\ and entry-content.js lists the entries with paths to those files,
# so the chart pages stay small and a picture only downloads when its entry or flashcard is opened.
# Entries in the backup replace the published entry of the same name; other published entries are kept.
# Usage: powershell -ExecutionPolicy Bypass -File tools\publish-backup.ps1 -Backup "$env:USERPROFILE\Downloads\animal-atlas-backup-YYYY-MM-DD.json"
param([Parameter(Mandatory)][string]$Backup)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Web.Extensions
$root = Split-Path -Parent $PSScriptRoot
$ser = New-Object System.Web.Script.Serialization.JavaScriptSerializer
$ser.MaxJsonLength = [int]::MaxValue

$data = $ser.DeserializeObject([IO.File]::ReadAllText((Resolve-Path $Backup), [Text.Encoding]::UTF8))
if ($data['format'] -ne 'animal-atlas-entry-backup' -or $data['schemaVersion'] -ne 1) { throw 'Not an Animal Atlas entry backup file.' }

# Read what is already published.
$contentPath = "$root\entry-content.js"
$m = [regex]::Match([IO.File]::ReadAllText($contentPath, [Text.Encoding]::UTF8), 'window\.ANIMAL_ATLAS_CONTENT = (\{[\s\S]*\});')
if (-not $m.Success) { throw 'Could not read entry-content.js.' }
$js = $m.Groups[1].Value -replace '(?m)^\s*(schemaVersion|editingEnabled|entries):', '"$1":'
$content = $ser.DeserializeObject($js)
$entries = [ordered]@{}
foreach ($k in ($content['entries'].Keys | Sort-Object)) { $entries[$k] = $content['entries'][$k] }

$imgDir = "$root\entry-images"
New-Item -ItemType Directory -Force $imgDir | Out-Null
$dataUrl = '^data:image/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)$'
$written = 0
foreach ($e in $data['entries']) {
  $name = [string]$e['name']
  if (-not $name.Trim() -or $name.Length -gt 200) { throw "Invalid entry name: '$name'" }
  $slug = ($name -replace '[^A-Za-z0-9]+', '-').Trim('-')
  # Remove this entry's previously published image files before writing the new set.
  Get-ChildItem $imgDir -Filter "$slug-*.*" | Where-Object { $_.BaseName -match "^$([regex]::Escape($slug))-\d+$" } | Remove-Item
  $images = @(); $i = 0
  foreach ($img in @($e['images'])) {
    $i++
    $mm = [regex]::Match([string]$img['data'], $dataUrl)
    if (-not $mm.Success) { throw "$name image $i is not a JPEG, PNG or WebP picture." }
    $ext = @{ jpeg = 'jpg'; png = 'png'; webp = 'webp' }[$mm.Groups[1].Value]
    $file = "$slug-$i.$ext"
    [IO.File]::WriteAllBytes("$imgDir\$file", [Convert]::FromBase64String($mm.Groups[2].Value))
    $images += [ordered]@{ data = "entry-images/$file"; caption = [string]$img['caption'] }
    $written++
  }
  $rec = [ordered]@{ text = [string]$e['text']; images = $images }
  if ($e['updatedAt']) { $rec['updatedAt'] = [string]$e['updatedAt'] }
  $entries[$name] = $rec
}

$editing = if ($content['editingEnabled'] -eq $false) { 'false' } else { 'true' }
$body = ($entries.Keys | Sort-Object | ForEach-Object { '    ' + $ser.Serialize($_) + ': ' + $ser.Serialize($entries[$_]) }) -join ",`n"
$out = "// The same content and editing switch are used by both chart views and the flashcards.`n// Published entries come from tools\publish-backup.ps1; their images are files in entry-images\.`nwindow.ANIMAL_ATLAS_CONTENT = {`n  schemaVersion: 1,`n  editingEnabled: $editing,`n  entries: {`n$body`n  }`n};`n"
[IO.File]::WriteAllText($contentPath, $out, (New-Object System.Text.UTF8Encoding($false)))
$withImages = @($entries.Values | Where-Object { @($_['images']).Count }).Count
"Published $($data['entries'].Count) entries from the backup ($written image files written)."
"entry-content.js now holds $($entries.Count) entries, $withImages with images."

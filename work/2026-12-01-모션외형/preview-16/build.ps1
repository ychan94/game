$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$base = Join-Path $PSScriptRoot '..'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../../..')).Path
$out = Join-Path $root 'assets/sprites/fx'
Add-Type -Path (Join-Path $PSScriptRoot 'Art16.cs') -ReferencedAssemblies System.Drawing,System.Core
$manifest = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'generation-manifest-final.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$sourceDir = Join-Path $PSScriptRoot 'sources'
New-Item -ItemType Directory -Path $sourceDir -Force | Out-Null
$checks = @()
foreach ($property in $manifest.PSObject.Properties) {
 $name = $property.Name
 $source = Join-Path $sourceDir ($name+'.png')
 if (-not (Test-Path -LiteralPath $source)) {
  Copy-Item -LiteralPath $property.Value -Destination $source
 }
 $target = Join-Path $out ($name+'.png')
 if ($name.StartsWith('cutin_')) {
  [Art16]::Cutin($source,$target)
 } else {
  [Art16]::AlphaThreshold = 228
  if ($name -eq 'combo_volley') {
   $splashes = Join-Path $PSScriptRoot 'volley-splashes.png'
   $arrows = Join-Path $PSScriptRoot 'volley-alpha128.png'
   [Art16]::Effect((Join-Path $sourceDir 'combo_volley-splash-original.png'),$splashes,$name)
   [Art16]::AlphaThreshold = 128
   [Art16]::Effect($source,$arrows,$name)
   [Art16]::CombineVolley($arrows,$splashes,$target)
   [Art16]::AlphaThreshold = 228
  } else {
   [Art16]::Effect($source,$target,$name)
  }
  [Art16]::Gif($target,(Join-Path $PSScriptRoot ($name+'.gif')))
 }
 $checks += [Art16]::Inspect($target) | ConvertFrom-Json
 Write-Output ($name + ' -> saved')
}
$checks | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'asset-checks.json') -Encoding UTF8
[Art16]::Contact($out,(Join-Path $base 'sheet-16.png'),(Join-Path $PSScriptRoot 'all-frames.png'))


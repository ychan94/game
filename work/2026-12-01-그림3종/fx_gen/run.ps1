param([switch]$ReferencesOnly)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -Path (Join-Path $PSScriptRoot 'FxGen.cs') -ReferencedAssemblies System.Drawing
$repoRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
if ($ReferencesOnly) { [KilnFx]::References($repoRoot, $PSScriptRoot) }
else { [KilnFx]::Run($repoRoot, $PSScriptRoot) }

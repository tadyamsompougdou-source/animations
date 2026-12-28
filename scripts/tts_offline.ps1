param(
    [Parameter(Mandatory=$true)][string]$Text,
    [string]$OutputPath = "$env:USERPROFILE\AnimationStudio\assets\voix.wav",
    [string]$VoiceName = "",
    [ValidateRange(-10,10)][int]$Rate = 0,
    [ValidateRange(0,100)][int]$Volume = 100
)
$ErrorActionPreference = "Stop"
$synth = $null
try {
    Add-Type -AssemblyName System.Speech
    $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
    if ($VoiceName) {
        $matches = $synth.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Name -like "*$VoiceName*" }
        if (-not $matches) {
            $available = ($synth.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name }) -join ", "
            throw "Voice not found: $VoiceName. Available: $available"
        }
        $synth.SelectVoice($matches[0].VoiceInfo.Name)
    }
    $folder = Split-Path -Parent $OutputPath
    if ($folder) { New-Item -ItemType Directory -Force -Path $folder | Out-Null }
    $synth.Rate = $Rate
    $synth.Volume = $Volume
    $synth.SetOutputToWaveFile($OutputPath)
    $synth.Speak($Text)
    $synth.SetOutputToNull()
    Write-Host "Offline voice saved: $OutputPath" -ForegroundColor Green
    Write-Host "Voice used: $($synth.Voice.Name)"
}
finally {
    if ($synth) { $synth.Dispose() }
}

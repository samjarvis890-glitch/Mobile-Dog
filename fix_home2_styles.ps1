$content = Get-Content -Path "home2.html" -Raw -Encoding UTF8

$startMarker = "<!-- ==================================================`n    <!-- SECTION 1"
$endMarker = "<!-- Global Slate-Green Footer -->"

$startIdx = $content.IndexOf("<!-- SECTION 1 — VIDEO HERO")
$endIdx = $content.IndexOf($endMarker)

if ($startIdx -eq -1 -or $endIdx -eq -1) {
    Write-Output "Markers not found"
    exit
}

$before = $content.Substring(0, $startIdx)
$sections = $content.Substring($startIdx, $endIdx - $startIdx)
$after = $content.Substring($endIdx)

$sections = $sections -replace "bg-\[\#FEFAE0\]", "bg-bg dark:bg-neutral-900"
$sections = $sections -replace "text-\[\#6B705C\]/(\d+)", "text-dark/`$1 dark:text-white/`$1"
$sections = $sections -replace "text-\[\#6B705C\]", "text-dark dark:text-white"
$sections = $sections -replace "bg-\[\#6B705C\]/(\d+)", "bg-dark/`$1 dark:bg-white/20"
$sections = $sections -replace "bg-\[\#6B705C\]", "bg-dark dark:bg-white/10"
$sections = $sections -replace "text-\[\#D4A373\]", "text-primary"
$sections = $sections -replace "bg-\[\#D4A373\]/(\d+)", "bg-primary/`$1"
$sections = $sections -replace "bg-\[\#D4A373\]", "bg-primary"
$sections = $sections -replace "border-\[\#D4A373\]", "border-primary"
$sections = $sections -replace "text-\[\#CCD5AE\]", "text-accent"
$sections = $sections -replace "bg-\[\#CCD5AE\]/(\d+)", "bg-accent/`$1"
$sections = $sections -replace "bg-\[\#CCD5AE\]", "bg-accent"
$sections = $sections -replace "text-\[\#FAEDCD\]", "text-secondary"
$sections = $sections -replace "bg-\[\#FAEDCD\]/(\d+)", "bg-secondary/`$1 dark:bg-neutral-800/`$1"
$sections = $sections -replace "bg-\[\#FAEDCD\]", "bg-secondary/40 dark:bg-neutral-800"
$sections = $sections -replace "border-\[\#FAEDCD\]", "border-secondary dark:border-white/10"
$sections = $sections -replace "bg-white/80", "bg-white/80 dark:bg-neutral-800/80"
$sections = $sections -replace "bg-white/60", "bg-white/60 dark:bg-neutral-800/60"
$sections = $sections -replace "bg-white/30", "bg-white/30 dark:bg-neutral-800/30"
$sections = $sections -replace "bg-white/20", "bg-white/20 dark:bg-white/10"
$sections = [regex]::Replace($sections, "\bbg-white\b(?!\/)", "bg-white dark:bg-neutral-800")
$sections = $sections -replace "font-poppins", "font-serif"
$sections = $sections -replace "glass-premium", "glass-card dark:glass-card"
$sections = $sections -replace "text-white/80 text-sm", "text-white/80 dark:text-white/80 text-sm"
$sections = $sections -replace "bg-black/20 backdrop-blur-md rounded-2xl", "bg-black/20 dark:bg-white/10 backdrop-blur-md rounded-2xl border border-white/10"
$sections = $sections -replace "bg-black/40", "bg-black/40 dark:bg-black/60"
$sections = $sections -replace "bg-gradient-to-t from-black/70 to-transparent", "bg-gradient-to-t from-black/70 dark:from-black/90 to-transparent"
$sections = $sections -replace "bg-white/80 backdrop-blur-lg rounded-2xl", "glass-card dark:glass-card rounded-2xl"

$newContent = $before + $sections + $after
Set-Content -Path "home2.html" -Value $newContent -Encoding UTF8
Write-Output "Successfully updated home2.html via PS"

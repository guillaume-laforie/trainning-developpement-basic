$Repertoire = "C:\Travail\repos\trainning-developpement-basic"

# Recherche récursive des fichiers
$Fichiers = Get-ChildItem -Path $Repertoire -File -Recurse

# Tri par taille décroissante
$FichiersTries = $Fichiers | Sort-Object Length -Descending

# Les 10 plus gros fichiers
$Top10 = $FichiersTries | Select-Object -First 10

# Affichage
foreach ($Fichier in $Top10)
{
    $TailleMo = [Math]::Round($Fichier.Length / 1MB, 2)

    if ($Fichier.Extension -eq ".jpg")
    {
        Write-Host "[IMG] $TailleMo Mo - $($Fichier.Name)"
    }
    else
    {
        Write-Host "      $TailleMo Mo - $($Fichier.Name)"
    }
}
"""
test.py
========
Script de test autonome pour valider le système :

- Téléchargement GitHub (petit ZIP)
- Téléchargement Google Drive (petit ZIP)
- Extraction dans /client
- Nettoyage automatique des ZIP
- Déplacement d'un fichier simple (.conf)
"""

import os
from downloads import download_github_release_files, download_gdrive_files
from decompile import extract_zips, move_files

# =========================
# TEST GITHUB
# =========================
# Repo public de test avec un petit ZIP
GITHUB_OWNER = "KangerTechx"
GITHUB_REPO = "wow-5.4.8"
GITHUB_RELEASE_TAG = "client-mop-5.4.8"

GITHUB_FILES = [
    "wow-5.4.8.zip",
    "Config.wtf"
]

# =========================
# TEST GOOGLE DRIVE
# =========================
# Google Drive public avec un petit ZIP
GDRIVE_FILES = [
    ("model.zip", "https://drive.google.com/uc?id=1M9s-UhdYS1AIwP3LD_QkBZiDHsErApb6&export=download"),
]

# =========================
# EXTRACTION
# =========================
EXTRACT_STRUCTURE = {
    "wow-5.4.8.zip": ".",
    "model.zip": "wow-5.4.8/Data"
}

# =========================
# DEPLACEMENT FICHIER SIMPLE
# =========================
MOVE_FILES = {
    "Config.wtf": "wow-5.4.8/WTF"
}


def main():
    os.makedirs("client", exist_ok=True)

    print("🧪 TEST - Téléchargement GitHub")
    download_github_release_files(
        owner=GITHUB_OWNER,
        repo=GITHUB_REPO,
        release_tag=GITHUB_RELEASE_TAG,
        files_list=GITHUB_FILES
    )

    print("\n🧪 TEST - Téléchargement Google Drive")
    download_gdrive_files(GDRIVE_FILES)

    print("\n🧪 TEST - Extraction")
    extract_zips(EXTRACT_STRUCTURE, cleanup=True)

    print("\n🧪 TEST - Déplacement fichier simple")
    move_files(MOVE_FILES)

    print("\n✅ TEST TERMINÉ")
    print("Vérifiez le dossier ./client :")


if __name__ == "__main__":
    main()

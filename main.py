"""
main.py
========
Script principal.

Rôle :
- Lancer le téléchargement des fichiers (GitHub + Google Drive)
- Lancer ensuite l'extraction des ZIP dans le dossier /client

À exécuter avec :
    python main.py
"""

from downloads import (
    download_github_release_files,
    download_s3_files
)
from decompile import extract_zips, move_files
import os

# =========================
# CONFIGURATION GITHUB
# =========================

GITHUB_OWNER = "KangerTechx"
GITHUB_REPO = "wow-5.4.8"
GITHUB_RELEASE_TAG = "client-mop-5.4.8"

# Fichiers précis à récupérer dans la release
GITHUB_FILES = [
    "wow-5.4.8.zip",
    "Wow.zip",
    "Wow-64.zip",
    "_Wow.zip",
    "_Wow-64.zip",
    "Interface.zip",
    "Data-Cache.zip",
    "Data-Interface.zip",
    "enUS.zip",
    "frFR.zip",
    "Data-1.zip",
    "Data-2.zip",
    "Data-3.zip",
    "expansion1.zip",
    "expansion3.zip",
    "expansion4.zip",
    "model.zip",
    "Config.wtf"
]

# =========================
# CONFIGURATION AWS S3 (FICHIERS PUBLICS)
# =========================

# Format d'URL : https://{bucket}.s3.{region}.amazonaws.com/{nom_fichier}
# Exemple : https://mon-bucket.s3.eu-west-1.amazonaws.com/expansion2.zip

S3_BASE_URL = "https://s3.eu-north-1.amazonaws.com/wow-5.4.8" 

# (nom_local, url_s3_publique)
S3_FILES = [
    ("expansion2.zip", f"{S3_BASE_URL}/expansion2.zip"),
    ("sound.zip", f"{S3_BASE_URL}/sound.zip"),
    ("texture.zip", f"{S3_BASE_URL}/texture.zip"),
    ("world.zip", f"{S3_BASE_URL}/world.zip")
]


# =========================
# CONFIGURATION EXTRACTION
# =========================

# Où chaque ZIP doit être extrait DANS /client
EXTRACT_STRUCTURE = {
    "wow-5.4.8.zip": ".",     # client/
    "Wow.zip": "wow-5.4.8",    # client/wow-5.4.8/
    "Wow-64.zip": "wow-5.4.8",    # client/wow-5.4.8/
    "_Wow.zip": "wow-5.4.8",    # client/wow-5.4.8/
    "_Wow-64.zip": "wow-5.4.8",    # client/wow-5.4.8/
    "Interface.zip": "wow-5.4.8",    # client/wow-5.4.8/
    "Data-Cache.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "Data-Interface.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "enUS.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "frFR.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "Data-1.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "Data-2.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "Data-3.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "expansion1.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "expansion2.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "expansion3.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "expansion4.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "model.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "sound.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "texture.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
    "world.zip": "wow-5.4.8/Data",    # client/wow-5.4.8/Data
}

# =========================
# FICHIERS SIMPLES À DÉPLACER
# =========================

MOVE_FILES = {
    "Config.wtf": "wow-5.4.8/WTF"
}


# =========================
# MAIN
# =========================
def main():
    os.makedirs("client", exist_ok=True)

    # -------------------------
    # Téléchargement GitHub
    # -------------------------
    print("🚀 Téléchargement depuis GitHub...")
    download_github_release_files(
        owner=GITHUB_OWNER,
        repo=GITHUB_REPO,
        release_tag=GITHUB_RELEASE_TAG,
        files_list=GITHUB_FILES
    )

    # -------------------------
    # Téléchargement AWS S3
    # -------------------------
    print("\n🚀 Téléchargement depuis AWS S3...")
    valid_s3_files = [(name, url) for name, url in S3_FILES if url]
    if not valid_s3_files:
        print("⚠️ Aucun fichier S3 valide, téléchargement ignoré.")
    else:
        download_s3_files(valid_s3_files)

    # -------------------------
    # Extraction
    # -------------------------
    print("\n📦 Extraction des fichiers...")
    extract_zips(EXTRACT_STRUCTURE, cleanup=True)

    # -------------------------
    # Déplacement fichiers simples
    # -------------------------
    print("\n📁 Déplacement des fichiers de configuration...")
    move_files(MOVE_FILES)

    print("\n✅ Installation terminée avec succès.")
    print("Vérifiez le dossier ./client")


if __name__ == "__main__":
    main()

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
    download_gdrive_files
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
    "expansion3.zip",
    "Config.wtf"
]

# =========================
# CONFIGURATION GOOGLE DRIVE
# =========================

# (nom_local, lien_partage_google_drive)
GDRIVE_FILES = [
    ("expansion1.zip", "https://drive.google.com/uc?id=1YhqqJZkTN15J7RGll-6_N01EyZhmxjCX&export=download"),
    ("expansion2.zip", "https://drive.google.com/uc?id=1izfVUEHkniBb276C9LhsMCLAHafgr5jQ&export=download"),
    ("expansion4.zip", "https://drive.google.com/uc?id=1jaMgOaTFKx0xqdp04efa68kqDOl2rmfh&export=download"),
    ("model.zip", "https://drive.google.com/uc?id=1M9s-UhdYS1AIwP3LD_QkBZiDHsErApb6&export=download"),
    ("sound.zip", "https://drive.google.com/uc?id=1mNH9LYM79t_cq_pQLRs531MrXwbf0zcZ&export=download"),
    ("texture.zip", "https://drive.google.com/uc?id=1Z19VWMxvpDSgPZp8ll7FHDvp7MiEsBoh&export=download"),
    ("world.zip", "https://drive.google.com/uc?id=1hxBAkIU-sBSgGIxL5XuTKrA5Oi3f-VHq&export=download")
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
    # Téléchargement Google Drive
    # -------------------------
    print("\n🚀 Téléchargement depuis Google Drive...")
    valid_gdrive_files = [(name, url) for name, url in GDRIVE_FILES if url]
    if not valid_gdrive_files:
        print("⚠️ Aucun lien Google Drive valide, téléchargement ignoré.")
    else:
        download_gdrive_files(valid_gdrive_files)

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

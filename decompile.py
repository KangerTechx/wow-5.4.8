"""
decompile.py
=============
Extraction des ZIP depuis /downloads vers /client
avec suppression automatique des ZIP après extraction.
"""

import os
import zipfile
import shutil
from tqdm import tqdm


BASE_DIR = os.path.dirname(__file__)
DOWNLOADS_DIR = os.path.join(BASE_DIR, "downloads")
CLIENT_DIR = os.path.join(BASE_DIR, "client")

os.makedirs(CLIENT_DIR, exist_ok=True)


def extract_zips(structure: dict, cleanup: bool = True):
    """
    Extrait les ZIP selon la structure fournie.

    cleanup=True -> supprime les ZIP après extraction
    """
    for zip_name, target_subdir in structure.items():
        zip_path = os.path.join(DOWNLOADS_DIR, zip_name)

        if not os.path.exists(zip_path):
            print(f"❌ {zip_name} introuvable")
            continue

        target_dir = os.path.join(CLIENT_DIR, target_subdir)
        os.makedirs(target_dir, exist_ok=True)

        print(f"📦 Extraction de {zip_name}")

        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            members = zip_ref.namelist()
            for member in tqdm(members, desc="Extraction", unit="fichier"):
                zip_ref.extract(member, target_dir)

        if cleanup:
            os.remove(zip_path)
            print(f"🧹 {zip_name} supprimé")



def move_files(files_map: dict):
    """
    Déplace des fichiers simples (ex: .wtf) depuis /downloads vers /client
    files_map = {
        "Config.wtf": "WTF"
    }
    """
    for filename, target_subdir in files_map.items():
        src = os.path.join(DOWNLOADS_DIR, filename)

        if not os.path.exists(src):
            print(f"⚠️ {filename} introuvable")
            continue

        dest_dir = os.path.join(CLIENT_DIR, target_subdir)
        os.makedirs(dest_dir, exist_ok=True)

        dest = os.path.join(dest_dir, filename)
        shutil.move(src, dest)

        print(f"📄 {filename} déplacé vers client/{target_subdir}")
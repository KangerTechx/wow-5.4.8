"""
downloads.py
==============
Gestion des téléchargements GitHub & Google Drive
avec barre de progression.
"""

import os
import requests
from urllib.parse import urlparse, parse_qs
from tqdm import tqdm
import gdown

# =========================
# DOSSIER DOWNLOADS
# =========================
BASE_DIR = os.path.dirname(__file__)
DOWNLOADS_DIR = os.path.join(BASE_DIR, "downloads")
os.makedirs(DOWNLOADS_DIR, exist_ok=True)


# =========================
# FONCTION GÉNÉRIQUE DE TÉLÉCHARGEMENT (URL)
# =========================
def _download_file(url: str, destination: str):
    """
    Télécharge un fichier avec barre de progression.
    (Utilisé pour GitHub uniquement)
    """
    response = requests.get(url, stream=True)
    response.raise_for_status()

    total = int(response.headers.get("content-length", 0))

    with open(destination, "wb") as file, tqdm(
        desc=os.path.basename(destination),
        total=total,
        unit="B",
        unit_scale=True,
        unit_divisor=1024,
    ) as bar:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                file.write(chunk)
                bar.update(len(chunk))


# =========================
# GITHUB
# =========================
def download_github_release_files(owner, repo, release_tag, files_list):
    """
    Télécharge les fichiers d'une release GitHub
    """
    api_url = f"https://api.github.com/repos/{owner}/{repo}/releases/"
    api_url += "latest" if release_tag == "latest" else f"tags/{release_tag}"

    response = requests.get(api_url, headers={"Accept": "application/vnd.github+json"})
    response.raise_for_status()

    assets = response.json().get("assets", [])

    for file_name in files_list:
        asset = next((a for a in assets if a["name"] == file_name), None)
        if not asset:
            print(f"⚠️  {file_name} introuvable sur GitHub")
            continue

        print(f"⬇️ Téléchargement GitHub : {file_name}")
        dest = os.path.join(DOWNLOADS_DIR, file_name)
        _download_file(asset["browser_download_url"], dest)


# =========================
# GOOGLE DRIVE (FIABLE)
# =========================
def download_gdrive_files(files):
    """
    Téléchargement Google Drive sécurisé via gdown
    (aucun fichier HTML, aucun zip corrompu)
    """
    for local_name, link_or_id in files:
        if not link_or_id:
            continue

        dest = os.path.join(DOWNLOADS_DIR, local_name)
        print(f"⬇️ Téléchargement Google Drive : {local_name}")

        try:
            gdown.download(
                url=link_or_id,
                output=dest,
                quiet=False,
                fuzzy=True
            )
        except Exception as e:
            raise RuntimeError(
                f"❌ Échec téléchargement Google Drive pour {local_name}\n{e}"
            )

        if not os.path.exists(dest) or os.path.getsize(dest) < 1024:
            raise RuntimeError(
                f"❌ Fichier Google Drive invalide ou incomplet : {local_name}"
            )

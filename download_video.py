#!/usr/bin/env python3
"""
Script de téléchargement de vidéos YouTube en MP4 ou MP3 (haute qualité)
Supporte le téléchargement en lot (plusieurs URLs)
Compatible Windows, macOS et Linux

Usage:
    python3 download_video.py URL                      # MP4 par défaut
    python3 download_video.py -f mp3 URL               # MP3
    python3 download_video.py -f mp4 URL1 URL2 URL3    # Plusieurs vidéos
    python3 download_video.py --format mp3 URL1 URL2   # Plusieurs MP3
"""

import sys
import os
import subprocess
import re
import argparse
import platform

# Détection de l'OS
SYSTEM = platform.system()  # 'Windows', 'Darwin' (macOS), 'Linux'

# Dossier de destination (dossier où se trouve le script)
DOWNLOAD_FOLDER = os.path.dirname(os.path.abspath(__file__))

# Chemin vers ffmpeg (local ou système)
def get_ffmpeg_path():
    """Trouve le chemin de ffmpeg selon l'OS"""
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Nom selon l'OS
    if SYSTEM == 'Windows':
        local_ffmpeg = os.path.join(script_dir, "ffmpeg.exe")
    else:
        local_ffmpeg = os.path.join(script_dir, "ffmpeg")

    # Vérifier ffmpeg local
    if os.path.exists(local_ffmpeg):
        return local_ffmpeg

    # Vérifier ffmpeg système
    import shutil
    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg

    return None

FFMPEG_PATH = get_ffmpeg_path()


def sanitize_filename(title):
    """Nettoie le titre pour en faire un nom de fichier valide"""
    # Caractères interdits sur Windows
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    title = title.replace('|', '-')
    # Supprimer les espaces multiples
    title = re.sub(r'\s+', ' ', title).strip()
    return title[:200]


def download_video(url, output_format="mp4"):
    """Télécharge une vidéo YouTube en MP4 ou MP3"""

    print(f"\n{'='*60}")
    print(f"URL: {url}")
    print(f"Format: {output_format.upper()}")
    print(f"Destination: {DOWNLOAD_FOLDER}")
    print('='*60 + "\n")

    try:
        from pytubefix import YouTube
        from pytubefix.cli import on_progress

        print("Connexion à YouTube...")
        yt = YouTube(url, on_progress_callback=on_progress)

        title = sanitize_filename(yt.title)
        print(f"Titre: {yt.title}")
        print(f"Durée: {yt.length // 60}:{yt.length % 60:02d}")
        print(f"Auteur: {yt.author}\n")

        # Vérifier si ffmpeg est disponible
        ffmpeg_available = FFMPEG_PATH is not None

        if output_format == "mp3":
            return download_audio(yt, title, ffmpeg_available)
        else:
            if ffmpeg_available:
                print("Mode haute qualité activé (ffmpeg détecté)\n")
                return download_high_quality_video(yt, title)
            else:
                print("Mode qualité standard (ffmpeg non disponible)\n")
                return download_standard_video(yt, title)

    except Exception as e:
        print(f"\nErreur: {e}")
        import traceback
        traceback.print_exc()
        return False


def download_audio(yt, title, ffmpeg_available):
    """Télécharge uniquement l'audio en MP3"""

    print("Téléchargement audio uniquement...\n")

    # Obtenir le meilleur flux audio
    audio_stream = yt.streams.filter(
        only_audio=True
    ).order_by('abr').desc().first()

    if not audio_stream:
        print("Aucun flux audio disponible")
        return False

    print(f"Qualité audio: {audio_stream.abr}")
    print(f"Taille: {audio_stream.filesize // (1024*1024)} MB\n")

    # Télécharger l'audio
    print("Téléchargement en cours...")
    temp_file = os.path.join(DOWNLOAD_FOLDER, f"{title}_temp.mp4")
    output_file = os.path.join(DOWNLOAD_FOLDER, f"{title}.mp3")

    audio_stream.download(output_path=DOWNLOAD_FOLDER, filename=f"{title}_temp.mp4")

    if ffmpeg_available:
        # Convertir en MP3 avec ffmpeg
        print("\nConversion en MP3...")
        cmd = [
            FFMPEG_PATH,
            '-i', temp_file,
            '-vn',
            '-acodec', 'libmp3lame',
            '-ab', '320k',
            '-y',
            output_file
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"Erreur ffmpeg: {result.stderr}")
            # Garder le fichier audio original si la conversion échoue
            m4a_file = output_file.replace('.mp3', '.m4a')
            os.rename(temp_file, m4a_file)
            print(f"Fichier sauvegardé en M4A: {m4a_file}")
            return True

        # Supprimer le fichier temporaire
        os.remove(temp_file)
    else:
        # Sans ffmpeg, renommer en m4a
        output_file = os.path.join(DOWNLOAD_FOLDER, f"{title}.m4a")
        os.rename(temp_file, output_file)
        print("Note: ffmpeg non disponible, fichier sauvegardé en M4A")

    print(f"\nTéléchargement terminé!")
    print(f"Fichier: {output_file}")
    return True


def download_high_quality_video(yt, title):
    """Télécharge en haute qualité vidéo (vidéo + audio séparés puis fusion)"""

    # Obtenir le meilleur flux vidéo (sans audio)
    video_stream = yt.streams.filter(
        adaptive=True,
        file_extension='mp4',
        only_video=True
    ).order_by('resolution').desc().first()

    # Obtenir le meilleur flux audio
    audio_stream = yt.streams.filter(
        adaptive=True,
        only_audio=True
    ).order_by('abr').desc().first()

    if not video_stream or not audio_stream:
        print("Impossible de trouver les streams haute qualité")
        return download_standard_video(yt, title)

    print(f"Vidéo: {video_stream.resolution} ({video_stream.filesize // (1024*1024)} MB)")
    print(f"Audio: {audio_stream.abr} ({audio_stream.filesize // (1024*1024)} MB)\n")

    # Fichiers temporaires
    video_file = os.path.join(DOWNLOAD_FOLDER, f"{title}_video.mp4")
    audio_file = os.path.join(DOWNLOAD_FOLDER, f"{title}_audio.mp4")
    output_file = os.path.join(DOWNLOAD_FOLDER, f"{title}.mp4")

    try:
        # Télécharger la vidéo
        print("Téléchargement de la vidéo...")
        video_stream.download(output_path=DOWNLOAD_FOLDER, filename=f"{title}_video.mp4")

        # Télécharger l'audio
        print("\nTéléchargement de l'audio...")
        audio_stream.download(output_path=DOWNLOAD_FOLDER, filename=f"{title}_audio.mp4")

        # Fusionner avec ffmpeg
        print("\nFusion vidéo + audio...")
        cmd = [
            FFMPEG_PATH,
            '-i', video_file,
            '-i', audio_file,
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-y',
            output_file
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"Erreur ffmpeg: {result.stderr}")
            return False

        # Nettoyer les fichiers temporaires
        os.remove(video_file)
        os.remove(audio_file)

        print(f"\nTéléchargement terminé!")
        print(f"Fichier: {output_file}")
        return True

    except Exception as e:
        # Nettoyer en cas d'erreur
        for f in [video_file, audio_file]:
            if os.path.exists(f):
                os.remove(f)
        raise e


def download_standard_video(yt, title):
    """Télécharge en qualité standard (stream progressif)"""

    stream = yt.streams.filter(
        progressive=True,
        file_extension='mp4'
    ).order_by('resolution').desc().first()

    if not stream:
        print("Aucun stream MP4 disponible")
        return False

    print(f"Qualité: {stream.resolution}")
    print(f"Taille: {stream.filesize // (1024*1024)} MB\n")

    print("Téléchargement en cours...")
    output_path = stream.download(
        output_path=DOWNLOAD_FOLDER,
        filename=f"{title}.mp4"
    )

    print(f"\nTéléchargement terminé!")
    print(f"Fichier: {output_path}")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Télécharger des vidéos YouTube en MP4 ou MP3",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python3 download_video.py URL                       # Télécharge en MP4
  python3 download_video.py -f mp3 URL                # Télécharge en MP3
  python3 download_video.py -f mp4 URL1 URL2 URL3     # Plusieurs vidéos MP4
  python3 download_video.py --format mp3 URL1 URL2    # Plusieurs MP3
        """
    )

    parser.add_argument(
        'urls',
        nargs='+',
        help='URL(s) YouTube à télécharger'
    )

    parser.add_argument(
        '-f', '--format',
        choices=['mp4', 'mp3'],
        default='mp4',
        help='Format de sortie: mp4 (défaut) ou mp3'
    )

    args = parser.parse_args()

    # Statistiques
    total = len(args.urls)
    success = 0
    failed = 0

    print(f"\n{'#'*60}")
    print(f"# Téléchargement de {total} fichier(s) en {args.format.upper()}")
    print(f"{'#'*60}")

    for i, url in enumerate(args.urls, 1):
        print(f"\n[{i}/{total}] Traitement...")

        if download_video(url, args.format):
            success += 1
        else:
            failed += 1

    # Résumé
    print(f"\n{'='*60}")
    print(f"RÉSUMÉ")
    print(f"{'='*60}")
    print(f"Total: {total}")
    print(f"Réussis: {success}")
    print(f"Échecs: {failed}")
    print(f"Dossier: {DOWNLOAD_FOLDER}")
    print(f"{'='*60}\n")

    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()

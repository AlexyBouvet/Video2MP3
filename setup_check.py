#!/usr/bin/env python3
"""
Script de vérification de l'environnement
Vérifie que toutes les dépendances sont installées et guide l'utilisateur
Compatible Windows, macOS et Linux
"""

import subprocess
import sys
import os
import shutil
import platform

# Détection de l'OS
SYSTEM = platform.system()  # 'Windows', 'Darwin' (macOS), 'Linux'

# Couleurs pour le terminal (désactivées sur Windows CMD)
class Colors:
    if SYSTEM == 'Windows' and not os.environ.get('WT_SESSION'):
        # Windows CMD sans Windows Terminal
        GREEN = ''
        RED = ''
        YELLOW = ''
        BLUE = ''
        BOLD = ''
        END = ''
    else:
        GREEN = '\033[92m'
        RED = '\033[91m'
        YELLOW = '\033[93m'
        BLUE = '\033[94m'
        BOLD = '\033[1m'
        END = '\033[0m'

def get_script_dir():
    """Retourne le dossier du script"""
    return os.path.dirname(os.path.abspath(__file__))

def get_os_name():
    """Retourne le nom de l'OS en français"""
    if SYSTEM == 'Windows':
        return 'Windows'
    elif SYSTEM == 'Darwin':
        return 'macOS'
    else:
        return 'Linux'

def print_header():
    print(f"""
{Colors.BLUE}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║         VIDEO2MP3 - Vérification de l'environnement        ║
╚══════════════════════════════════════════════════════════╝{Colors.END}

Système détecté: {Colors.BOLD}{get_os_name()}{Colors.END}
""")

def print_status(name, status, message=""):
    if status:
        icon = f"{Colors.GREEN}✓{Colors.END}"
        status_text = f"{Colors.GREEN}OK{Colors.END}"
    else:
        icon = f"{Colors.RED}✗{Colors.END}"
        status_text = f"{Colors.RED}MANQUANT{Colors.END}"

    print(f"  {icon} {name:<20} [{status_text}] {message}")

def check_python():
    """Vérifie la version de Python"""
    version = sys.version_info
    ok = version.major >= 3 and version.minor >= 8
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    return ok, version_str

def check_pip():
    """Vérifie si pip est disponible"""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0, ""
    except:
        return False, ""

def check_pytubefix():
    """Vérifie si pytubefix est installé"""
    try:
        import pytubefix
        return True, pytubefix.__version__
    except ImportError:
        return False, ""

def check_ffmpeg():
    """Vérifie si ffmpeg est disponible"""
    script_dir = get_script_dir()

    # Nom de l'exécutable selon l'OS
    if SYSTEM == 'Windows':
        ffmpeg_name = "ffmpeg.exe"
    else:
        ffmpeg_name = "ffmpeg"

    local_ffmpeg = os.path.join(script_dir, ffmpeg_name)

    # Vérifier ffmpeg local
    if os.path.exists(local_ffmpeg):
        if SYSTEM != 'Windows' and not os.access(local_ffmpeg, os.X_OK):
            pass  # Pas exécutable
        else:
            try:
                result = subprocess.run([local_ffmpeg, "-version"], capture_output=True, text=True)
                if result.returncode == 0:
                    version = result.stdout.split('\n')[0].split(' ')[2] if result.stdout else "inconnu"
                    return True, f"local ({version})"
            except:
                pass

    # Vérifier ffmpeg système
    ffmpeg_path = shutil.which("ffmpeg")
    if ffmpeg_path:
        try:
            result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
            if result.returncode == 0:
                version = result.stdout.split('\n')[0].split(' ')[2] if result.stdout else "inconnu"
                return True, f"système ({version})"
        except:
            pass

    return False, ""

def check_download_script():
    """Vérifie si le script principal existe"""
    script_dir = get_script_dir()
    script_path = os.path.join(script_dir, "download_video.py")
    return os.path.exists(script_path), ""

def get_install_instructions(results):
    """Génère les instructions d'installation personnalisées selon l'OS"""
    instructions = []

    if not results['python'][0]:
        if SYSTEM == 'Windows':
            instructions.append({
                'title': 'Installer Python 3.9+',
                'steps': [
                    'Allez sur https://www.python.org/downloads/',
                    'Cliquez sur "Download Python 3.x.x"',
                    'Lancez l\'installateur',
                    'IMPORTANT: Cochez "Add Python to PATH" en bas de la fenêtre',
                    'Cliquez sur "Install Now"',
                    'Redémarrez votre terminal après l\'installation'
                ]
            })
        elif SYSTEM == 'Darwin':
            instructions.append({
                'title': 'Installer Python 3.9+',
                'steps': [
                    'Allez sur https://www.python.org/downloads/',
                    'Téléchargez Python 3.11 ou plus récent',
                    'Lancez l\'installateur et suivez les instructions'
                ]
            })
        else:  # Linux
            instructions.append({
                'title': 'Installer Python 3.9+',
                'steps': [
                    'Ouvrez le Terminal',
                    'Ubuntu/Debian:',
                    '    sudo apt update && sudo apt install python3 python3-pip',
                    '',
                    'Fedora:',
                    '    sudo dnf install python3 python3-pip',
                    '',
                    'Arch Linux:',
                    '    sudo pacman -S python python-pip'
                ]
            })

    if not results['pip'][0]:
        if SYSTEM == 'Windows':
            instructions.append({
                'title': 'Installer pip',
                'steps': [
                    'Ouvrez l\'Invite de commandes (cmd)',
                    'Tapez: python -m ensurepip --upgrade',
                    'Appuyez sur Entrée'
                ]
            })
        else:
            instructions.append({
                'title': 'Installer pip',
                'steps': [
                    'Ouvrez le Terminal',
                    'Tapez: python3 -m ensurepip --upgrade',
                    'Appuyez sur Entrée'
                ]
            })

    if not results['pytubefix'][0]:
        if SYSTEM == 'Windows':
            instructions.append({
                'title': 'Installer pytubefix',
                'steps': [
                    'Ouvrez l\'Invite de commandes (cmd) ou PowerShell',
                    'Copiez-collez cette commande:',
                    '',
                    '    pip install pytubefix',
                    '',
                    'Appuyez sur Entrée',
                    'Attendez que l\'installation se termine'
                ]
            })
        else:
            instructions.append({
                'title': 'Installer pytubefix',
                'steps': [
                    'Ouvrez le Terminal',
                    'Copiez-collez cette commande:',
                    '',
                    '    pip3 install pytubefix',
                    '',
                    'Appuyez sur Entrée',
                    'Attendez que l\'installation se termine'
                ]
            })

    if not results['ffmpeg'][0]:
        script_dir = get_script_dir()
        if SYSTEM == 'Windows':
            instructions.append({
                'title': 'Installer ffmpeg',
                'steps': [
                    'Option 1 - Téléchargement manuel:',
                    '  1. Allez sur https://www.gyan.dev/ffmpeg/builds/',
                    '  2. Téléchargez "ffmpeg-release-essentials.zip"',
                    '  3. Extrayez le fichier ZIP',
                    '  4. Copiez ffmpeg.exe dans le dossier Video2MP3',
                    '',
                    'Option 2 - Avec winget (Windows 11):',
                    '    winget install ffmpeg',
                    '',
                    'Option 3 - Avec Chocolatey:',
                    '    choco install ffmpeg'
                ]
            })
        elif SYSTEM == 'Darwin':
            instructions.append({
                'title': 'Installer ffmpeg',
                'steps': [
                    'Option 1 - Téléchargement direct:',
                    'Copiez-collez ces commandes dans le Terminal:',
                    '',
                    f'    curl -L "https://evermeet.cx/ffmpeg/getrelease/ffmpeg/zip" -o /tmp/ffmpeg.zip',
                    '',
                    f'    unzip -o /tmp/ffmpeg.zip -d "{script_dir}/"',
                    '',
                    f'    chmod +x "{script_dir}/ffmpeg"',
                    '',
                    'Option 2 - Avec Homebrew:',
                    '    brew install ffmpeg'
                ]
            })
        else:  # Linux
            instructions.append({
                'title': 'Installer ffmpeg',
                'steps': [
                    'Ubuntu/Debian:',
                    '    sudo apt update && sudo apt install ffmpeg',
                    '',
                    'Fedora:',
                    '    sudo dnf install ffmpeg',
                    '',
                    'Arch Linux:',
                    '    sudo pacman -S ffmpeg'
                ]
            })

    return instructions

def print_terminal_instructions():
    """Affiche comment ouvrir le terminal selon l'OS"""
    print(f"{Colors.BLUE}Comment ouvrir le terminal:{Colors.END}")

    if SYSTEM == 'Windows':
        print("  Option 1 - Invite de commandes:")
        print("    1. Appuyez sur Windows + R")
        print("    2. Tapez 'cmd'")
        print("    3. Appuyez sur Entrée")
        print("")
        print("  Option 2 - PowerShell:")
        print("    1. Appuyez sur Windows + X")
        print("    2. Cliquez sur 'Windows PowerShell'")
    elif SYSTEM == 'Darwin':
        print("  1. Appuyez sur Cmd + Espace (ouvre Spotlight)")
        print("  2. Tapez 'Terminal'")
        print("  3. Appuyez sur Entrée")
    else:  # Linux
        print("  1. Appuyez sur Ctrl + Alt + T")
        print("  Ou cherchez 'Terminal' dans vos applications")
    print("")

def print_instructions(instructions):
    """Affiche les instructions d'installation"""
    if not instructions:
        return

    print(f"\n{Colors.YELLOW}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗")
    print(f"║            GUIDE D'INSTALLATION ÉTAPE PAR ÉTAPE          ║")
    print(f"╚══════════════════════════════════════════════════════════╝{Colors.END}\n")

    print_terminal_instructions()

    for i, instruction in enumerate(instructions, 1):
        print(f"{Colors.BOLD}{'─'*60}{Colors.END}")
        print(f"{Colors.YELLOW}{Colors.BOLD}ÉTAPE {i}: {instruction['title']}{Colors.END}")
        print(f"{'─'*60}")
        for step in instruction['steps']:
            if step.startswith('    '):
                # C'est une commande
                print(f"{Colors.GREEN}{step}{Colors.END}")
            else:
                print(f"  {step}")
        print("")

def get_command_prefix():
    """Retourne le préfixe de commande selon l'OS"""
    if SYSTEM == 'Windows':
        return 'python'
    else:
        return 'python3'

def get_script_path():
    """Retourne le chemin du script selon l'OS"""
    script_dir = get_script_dir()
    if SYSTEM == 'Windows':
        return f'"{script_dir}\\download_video.py"'
    else:
        return f'"{script_dir}/download_video.py"'

def print_success_message():
    """Affiche le message de succès"""
    cmd = get_command_prefix()
    script = get_script_path()

    print(f"""
{Colors.GREEN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║                      TOUT EST PRÊT !                       ║
╚══════════════════════════════════════════════════════════╝{Colors.END}

{Colors.BOLD}Comment utiliser Video2MP3:{Colors.END}

  1. Ouvrez le Terminal{"" if SYSTEM != "Windows" else " (cmd ou PowerShell)"}

  2. Pour télécharger une vidéo en {Colors.BLUE}MP4{Colors.END}:
     {Colors.GREEN}{cmd} {script} "URL_YOUTUBE"{Colors.END}

  3. Pour télécharger en {Colors.BLUE}MP3{Colors.END}:
     {Colors.GREEN}{cmd} {script} -f mp3 "URL_YOUTUBE"{Colors.END}

  4. Pour télécharger {Colors.BLUE}plusieurs vidéos{Colors.END}:
     {Colors.GREEN}{cmd} {script} "URL1" "URL2" "URL3"{Colors.END}

{Colors.BOLD}Exemple concret:{Colors.END}
  {Colors.GREEN}{cmd} {script} -f mp3 "https://www.youtube.com/watch?v=xxxxx"{Colors.END}

Les fichiers seront téléchargés dans: {Colors.BLUE}{get_script_dir()}{Colors.END}
""")

def main():
    print_header()

    print(f"{Colors.BOLD}Vérification des composants...{Colors.END}\n")

    # Effectuer les vérifications
    results = {
        'python': check_python(),
        'pip': check_pip(),
        'pytubefix': check_pytubefix(),
        'ffmpeg': check_ffmpeg(),
        'script': check_download_script()
    }

    # Afficher les résultats
    print_status("Python 3.8+", results['python'][0], results['python'][1])
    print_status("pip", results['pip'][0])
    print_status("pytubefix", results['pytubefix'][0], results['pytubefix'][1])
    print_status("ffmpeg", results['ffmpeg'][0], results['ffmpeg'][1])
    print_status("download_video.py", results['script'][0])

    # Vérifier si tout est OK
    all_ok = all([
        results['python'][0],
        results['pip'][0],
        results['pytubefix'][0],
        results['ffmpeg'][0],
        results['script'][0]
    ])

    if all_ok:
        print_success_message()
    else:
        # Générer et afficher les instructions
        instructions = get_install_instructions(results)
        print_instructions(instructions)

        cmd = get_command_prefix()
        script_dir = get_script_dir()

        print(f"{Colors.YELLOW}Après avoir suivi ces étapes, relancez ce script pour vérifier:{Colors.END}")
        if SYSTEM == 'Windows':
            print(f'{Colors.GREEN}    {cmd} "{script_dir}\\setup_check.py"{Colors.END}\n')
        else:
            print(f'{Colors.GREEN}    {cmd} "{script_dir}/setup_check.py"{Colors.END}\n')

    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())

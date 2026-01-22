# Video2MP3 - YouTube Downloader

Script Python pour télécharger des vidéos YouTube en **MP4** (haute qualité 1080p) ou **MP3** (320kbps).

**Compatible avec : Windows, macOS et Linux**

---

## Pour les débutants : Guide pas à pas

### Qu'est-ce que le Terminal / Invite de commandes ?

C'est une application qui permet d'exécuter des commandes textuelles. Ne vous inquiétez pas, c'est très simple !

### Comment ouvrir le terminal

#### Windows
**Option 1 - Invite de commandes :**
1. Appuyez sur `Windows + R`
2. Tapez `cmd`
3. Appuyez sur Entrée

**Option 2 - PowerShell :**
1. Appuyez sur `Windows + X`
2. Cliquez sur "Windows PowerShell"

#### macOS
1. Appuyez sur `Cmd + Espace` (ouvre Spotlight)
2. Tapez `Terminal`
3. Appuyez sur Entrée

#### Linux
1. Appuyez sur `Ctrl + Alt + T`
2. Ou cherchez "Terminal" dans vos applications

---

## Première étape : Vérifier que tout est installé

Avant d'utiliser Video2MP3, exécutez le script de vérification qui vous guidera.

### Comment faire :

1. **Ouvrez le terminal** (voir ci-dessus)

2. **Copiez la commande correspondant à votre système :**

   **Windows :**
   ```
   python chemin\vers\Video2MP3\setup_check.py
   ```

   **macOS / Linux :**
   ```
   python3 chemin/vers/Video2MP3/setup_check.py
   ```

   > Remplacez `chemin/vers/Video2MP3` par l'emplacement réel du dossier

3. **Collez-la dans le terminal** et appuyez sur Entrée

Le script va vérifier votre ordinateur et vous dire :
- ✓ Ce qui est déjà installé
- ✗ Ce qui manque
- Les instructions exactes pour installer ce qui manque

---

## Installation des dépendances

### 1. Python 3.8 ou plus récent

#### Windows
1. Allez sur https://www.python.org/downloads/
2. Cliquez sur "Download Python 3.x.x"
3. Lancez l'installateur
4. **IMPORTANT : Cochez "Add Python to PATH"** en bas de la fenêtre
5. Cliquez sur "Install Now"

#### macOS
1. Allez sur https://www.python.org/downloads/
2. Téléchargez Python 3.11 ou plus récent
3. Lancez l'installateur et suivez les instructions

#### Linux
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install python3 python3-pip

# Fedora
sudo dnf install python3 python3-pip

# Arch Linux
sudo pacman -S python python-pip
```

### 2. pytubefix

#### Windows
```
pip install pytubefix
```

#### macOS / Linux
```bash
pip3 install pytubefix
```

### 3. ffmpeg

#### Windows

**Option 1 - Téléchargement manuel :**
1. Allez sur https://www.gyan.dev/ffmpeg/builds/
2. Téléchargez "ffmpeg-release-essentials.zip"
3. Extrayez le fichier ZIP
4. Copiez `ffmpeg.exe` dans le dossier Video2MP3

**Option 2 - Avec winget (Windows 11) :**
```
winget install ffmpeg
```

**Option 3 - Avec Chocolatey :**
```
choco install ffmpeg
```

#### macOS

**Option 1 - Téléchargement direct :**
```bash
curl -L "https://evermeet.cx/ffmpeg/getrelease/ffmpeg/zip" -o /tmp/ffmpeg.zip
unzip -o /tmp/ffmpeg.zip -d ~/Desktop/Video2MP3/
chmod +x ~/Desktop/Video2MP3/ffmpeg
```

**Option 2 - Avec Homebrew :**
```bash
brew install ffmpeg
```

#### Linux
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install ffmpeg

# Fedora
sudo dnf install ffmpeg

# Arch Linux
sudo pacman -S ffmpeg
```

---

## Comment utiliser Video2MP3

> **Note :** Sur Windows, utilisez `python` au lieu de `python3`

### Télécharger une vidéo en MP4

1. Allez sur YouTube et copiez l'URL de la vidéo
2. Ouvrez le terminal
3. Tapez cette commande (remplacez les chemins et URL) :

**Windows :**
```
python "C:\chemin\vers\Video2MP3\download_video.py" "URL_YOUTUBE"
```

**macOS / Linux :**
```bash
python3 "/chemin/vers/Video2MP3/download_video.py" "URL_YOUTUBE"
```

### Télécharger en MP3 (audio seulement)

Ajoutez `-f mp3` avant l'URL :

**Windows :**
```
python "C:\chemin\vers\Video2MP3\download_video.py" -f mp3 "URL_YOUTUBE"
```

**macOS / Linux :**
```bash
python3 "/chemin/vers/Video2MP3/download_video.py" -f mp3 "URL_YOUTUBE"
```

### Télécharger plusieurs vidéos d'un coup

Mettez plusieurs URLs entre guillemets, séparées par des espaces :

**Windows :**
```
python "C:\chemin\vers\Video2MP3\download_video.py" "URL1" "URL2" "URL3"
```

**macOS / Linux :**
```bash
python3 "/chemin/vers/Video2MP3/download_video.py" "URL1" "URL2" "URL3"
```

---

## Aide-mémoire des commandes

### Windows

| Action | Commande |
|--------|----------|
| Vérifier l'installation | `python "chemin\Video2MP3\setup_check.py"` |
| Télécharger en MP4 | `python "chemin\Video2MP3\download_video.py" "URL"` |
| Télécharger en MP3 | `python "chemin\Video2MP3\download_video.py" -f mp3 "URL"` |
| Plusieurs vidéos | `python "chemin\Video2MP3\download_video.py" "URL1" "URL2"` |
| Voir l'aide | `python "chemin\Video2MP3\download_video.py" --help` |

### macOS / Linux

| Action | Commande |
|--------|----------|
| Vérifier l'installation | `python3 "chemin/Video2MP3/setup_check.py"` |
| Télécharger en MP4 | `python3 "chemin/Video2MP3/download_video.py" "URL"` |
| Télécharger en MP3 | `python3 "chemin/Video2MP3/download_video.py" -f mp3 "URL"` |
| Plusieurs vidéos | `python3 "chemin/Video2MP3/download_video.py" "URL1" "URL2"` |
| Voir l'aide | `python3 "chemin/Video2MP3/download_video.py" --help` |

---

## Où sont mes fichiers téléchargés ?

Tous les fichiers sont sauvegardés dans le dossier **Video2MP3** (là où se trouve le script).

---

## Options disponibles

| Option | Description |
|--------|-------------|
| `-f mp4` ou `--format mp4` | Télécharge en vidéo MP4 1080p (par défaut) |
| `-f mp3` ou `--format mp3` | Télécharge en audio MP3 320kbps |
| `-h` ou `--help` | Affiche l'aide |

---

## Structure du dossier

```
Video2MP3/
├── download_video.py   # Script principal de téléchargement
├── setup_check.py      # Script de vérification de l'environnement
├── ffmpeg (ou ffmpeg.exe sur Windows)  # Outil de conversion
└── README.md           # Ce fichier d'aide
```

---

## Dépendances requises

| Composant | Description | Windows | macOS/Linux |
|-----------|-------------|---------|-------------|
| Python 3.8+ | Langage de programmation | python.org | Pré-installé ou python.org |
| pytubefix | Téléchargeur YouTube | `pip install pytubefix` | `pip3 install pytubefix` |
| ffmpeg | Conversion audio/vidéo | Téléchargement manuel ou winget | Téléchargement ou gestionnaire de paquets |

---

## Dépannage

### "python/python3 not found" ou "command not found"
Python n'est pas installé ou pas dans le PATH.
- **Windows :** Réinstallez Python en cochant "Add Python to PATH"
- **macOS/Linux :** Installez Python via le gestionnaire de paquets

### "No module named 'pytubefix'"
Installez pytubefix :
- **Windows :** `pip install pytubefix`
- **macOS/Linux :** `pip3 install pytubefix`

### Le téléchargement échoue
YouTube peut parfois bloquer les téléchargements. Attendez quelques minutes et réessayez.

### Le fichier est en M4A au lieu de MP3
ffmpeg n'est pas installé. Lancez `setup_check.py` pour obtenir les instructions.

### "Permission denied" (macOS/Linux)
Exécutez cette commande pour donner les permissions :
```bash
chmod +x /chemin/vers/Video2MP3/ffmpeg
chmod +x /chemin/vers/Video2MP3/download_video.py
```

### Caractères bizarres dans le terminal Windows
Utilisez Windows Terminal ou PowerShell au lieu de l'ancien cmd.exe pour un meilleur affichage.

---

## Exemples concrets

### Télécharger une vidéo musicale en MP3

**macOS :**
```bash
python3 ~/Desktop/Video2MP3/download_video.py -f mp3 "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

**Windows :**
```
python "C:\Users\MonNom\Desktop\Video2MP3\download_video.py" -f mp3 "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

### Télécharger 3 vidéos en MP4

**macOS :**
```bash
python3 ~/Desktop/Video2MP3/download_video.py "URL1" "URL2" "URL3"
```

**Windows :**
```
python "C:\Users\MonNom\Desktop\Video2MP3\download_video.py" "URL1" "URL2" "URL3"
```

---

## Licence

Usage personnel uniquement. Respectez les droits d'auteur des contenus téléchargés.

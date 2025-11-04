# 🚀 Quick Start Guide

## Installation Rapide

### Option 1 : Sans Sons (Plus Simple)
```bash
cd ColinceMethodToTextFast
python3 typing_game.py
```

### Option 2 : Avec Sons (Recommandé)
```bash
cd ColinceMethodToTextFast
pip install pygame numpy
python3 typing_game.py
```

### Option 3 : Utiliser les Scripts de Lancement
```bash
# Sur Mac/Linux
./run.sh

# Sur Windows
run.bat
```

## 🎮 Premier Lancement

1. **Fenêtre du jeu s'ouvre**
   - Taille : 900x700 pixels
   - Thème par défaut : Dark Mode

2. **Configurer (optionnel)**
   - Difficulty : Medium (par défaut)
   - Language : English (par défaut)
   - Theme : Dark (par défaut)
   - Mode : Practice (par défaut)

3. **Commencer**
   - Cliquez sur "Start Game"
   - Une phrase apparaît en haut
   - Tapez-la dans le champ en bas
   - Le texte devient vert si correct, rouge si incorrect

4. **Voir vos résultats**
   - En mode Practice : résultats après chaque phrase
   - Cliquez sur "Leaderboard" pour voir l'historique

## 📊 Comprendre vos Scores

### WPM (Words Per Minute)
- **0-20 WPM** : Débutant 🐢
- **20-40 WPM** : Moyen 🚶
- **40-60 WPM** : Bon 🏃
- **60-80 WPM** : Excellent 🚀
- **80+ WPM** : Expert 🏆

### Précision (Accuracy)
- **95-100%** : Excellent ✨
- **90-95%** : Très bien 👍
- **80-90%** : Bien 👌
- **<80%** : À améliorer 💪

## 🎯 Modes de Jeu

### Mode Practice
- **Idéal pour** : S'entraîner et s'améliorer
- **Caractéristiques** :
  - Une phrase à la fois
  - Pas de limite de temps
  - Résultats détaillés
  - Recommandé pour les débutants

### Mode Challenge
- **Idéal pour** : Tester ses limites
- **Caractéristiques** :
  - 60 secondes chrono
  - Maximum de phrases à taper
  - Score cumulatif
  - Pour les joueurs avancés

## 🌍 Changement de Langue

### Anglais
```
Difficulty: Easy, Medium, Hard
Phrases disponibles dans toutes les difficultés
```

### Français
```
Difficulty: Easy (facile), Medium (moyen)
Phrases spécialement adaptées en français
```

## 🎨 Thèmes Disponibles

### Dark Mode 🌙
- Fond : Noir/Gris foncé
- Texte : Blanc/Bleu clair
- Idéal pour : Utilisation prolongée, soirée

### Light Mode ☀️
- Fond : Blanc/Gris clair
- Texte : Noir/Bleu foncé
- Idéal pour : Journée, environnement lumineux

### Neon Mode 💚
- Fond : Noir profond
- Texte : Vert/Rose néon
- Idéal pour : Style cyberpunk, fun

### Retro Mode 🟤
- Fond : Brun foncé
- Texte : Beige/Orange
- Idéal pour : Ambiance vintage

## 🔊 Configuration Audio

### Avec pygame (Recommandé)
```bash
pip install pygame numpy
```
Sons générés dynamiquement :
- ✅ Son de succès (800 Hz)
- ❌ Son d'erreur (300 Hz)
- ⌨️ Son de touches (600 Hz)

### Sans pygame
Sons système basiques (beep)

## 📱 Raccourcis Clavier

- **Tab** : Naviguer entre les menus
- **Enter** : Pas de fonction spéciale (éviter pendant la frappe)
- **Echap** : Fermer les fenêtres popup

## 🔧 Dépannage Express

### Le jeu ne démarre pas
```bash
# Vérifier Python
python3 --version
# Doit afficher Python 3.7 ou supérieur

# Vérifier tkinter
python3 -c "import tkinter"
# Ne doit pas afficher d'erreur
```

### Erreur "phrases.json not found"
```bash
# Assurez-vous d'être dans le bon dossier
cd ColinceMethodToTextFast
ls -l phrases.json  # Sur Mac/Linux
dir phrases.json    # Sur Windows
```

### Pas de sons
```bash
# Installer pygame
pip install pygame numpy

# Vérifier l'installation
python3 -c "import pygame; print('pygame OK')"
```

## 🎯 Premier Objectif

1. **Jour 1-3** : S'habituer à l'interface
   - Mode Practice
   - Difficulty Easy
   - Objectif : 30 WPM, 90% précision

2. **Jour 4-7** : Augmenter la difficulté
   - Mode Practice
   - Difficulty Medium
   - Objectif : 40 WPM, 92% précision

3. **Semaine 2** : Essayer le Challenge
   - Mode Challenge
   - Objectif : 5+ phrases en 60 secondes

## 📈 Progression Typique

```
Débutant complet : 15-25 WPM
Après 1 semaine : 30-40 WPM
Après 1 mois : 45-60 WPM
Après 3 mois : 60-80 WPM
Expert : 80+ WPM
```

## 🆘 Besoin d'Aide ?

1. **Lisez le README.md** complet
2. **Vérifiez les prérequis** système
3. **Testez avec** : `python3 typing_game.py`

## 🎊 Bon jeu !

N'oubliez pas :
- La précision avant la vitesse
- Pratiquer régulièrement (10-15 min/jour)
- S'amuser ! 🎮

---

**Prêt ? Tapez : `python3 typing_game.py`** ⚡

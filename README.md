# 🔧 Network Toolkit CLI

A simple yet powerful command-line toolkit for network administration and security tasks, built with Python.

---

## 🇫🇷 Description (Français)

Un outil en ligne de commande modulaire pour l'administration réseau et la sécurité, développé en Python.
Projet réalisé dans le cadre d'une montée en compétences en systèmes et réseaux.

---

## Features / Fonctionnalités

| Outil | Description (EN) | Description (FR) |
|-------|-----------------|-----------------|
| `password` | Secure password generator | Générateur de mots de passe sécurisé |
| `ping` | Check if a host is reachable | Vérifie si un hôte est joignable |
| `portscan` | Scan open TCP ports on a host | Scanne les ports TCP ouverts d'un hôte |

---

## Usage / Utilisation

```bash
# Password generator / Générateur de mot de passe
python3 main.py --tool password
python3 main.py --tool password --length 32

# Ping
python3 main.py --tool ping --host google.com

# Port Scanner
python3 main.py --tool portscan --host scanme.nmap.org
```

---

## Requirements / Prérequis

- Python 3.x
- No external libraries required / Aucune librairie externe requise

---

## Project Structure / Structure du projet
---

## Author / Auteur

Made by **PAS2SELEM** — Systems & Networks student 🇫🇷
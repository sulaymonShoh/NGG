## Number Guessing Game

[Changelog](CHANGELOG.md)

NGG is a simple, user-friendly and fun game that runs right on your terminal.

---
### Installation
**This game requires Python to run**, so you need to install Python first.

### 1. Python
On Windows, you need to go [Official Python website](python.org/downloads) and download installer.

However, on Linux-based systems, you can do it with a few lines of code in terminal:
```
# Ubuntu
sudo apt update
sudo apt install python3 python3-pip

# Fedora
sudo dnf update
sudo dnf install python3 python3-pip

# Arch
sudo pacman -Syu
sudo pacman -S python python-pip
```

### 2. NGG
After installing Python, **download or clone** this repository.

Then, create **virtual enviroment**. Open `Terminal / Command Prompt`, go to project directory (1).
Then, run these commands to *create (2) and activate (3)* virtual environment for this project.
```
# Linux (Ubuntu)
cd path/to/ngg  # 1

python3 -m venv .nggenv  # 2
source .nggenv/bin/activate  # 3


# Windows
cd path/to/ngg  # 1

python -m venv .nggenv  # 2
.nggenv/bin/activate.bat  # 3
```

Once you completed the steps above, **install required packages**
```
pip install -r requirements.txt
```

And then, **You are ready to play game**.
```
python3 main.py
```

---

You can let me know the issues and ideas related to this project on **Issues** section or by any of following methods:

[Email](ms13061312@gmail.com) | [Instagram](https://instagram.com/abdumutalliboff/) | [Telegram](https://instagram.com/abdumutalliboff/)
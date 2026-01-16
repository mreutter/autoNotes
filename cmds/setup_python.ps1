# Download Code from github
git clone https://github.com/mreutter/autoNotes.git

cd autoNotes

# Setup .venv
python -m venv ./.venv
PowerShell.exe -File ./.venv/Scripts/activate.ps1

# Download requirements
python -m pip install -r requirements.txt
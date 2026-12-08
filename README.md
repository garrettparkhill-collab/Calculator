## 1RM Calculator

![alt text](f88f14e4-b50d-418f-8d06-99179dca1f0f.png)

Epley formula, rounding to 2.5 kg

## How to Run

#### Option 1: Download the app (Windows)
1. Go to [Releases] (https://github.com/garrettparkhill-collab/reponame/releases) page.
2. Download `1RM Calculator.exe`.
Double click to open. If Windows shows a warning, click **More Info**, then **Run anyway**.

### Option 2: Run from source
Requires Python 3.10 or newer.

```
git clone https://github.com/garrettparkhill-collab/reponame.git
cd YOUR-REPO
python -m pip install -r requirements.txt
python one_rm_app.py
```

### How to Use
- Enter the weight lifted (kg) and reps completed.
- Press **Enter** or click **Calculate**.
- Press **Esc** to clear, and **Ctrl+Z** to undo a clear.

## Building the .exe yourself
```
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --collect-all customtkinter --name "1RM Calculator" one_rm_app.py
```
The app will be in the `dist` folder.

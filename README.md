# LaserCounter - Hebrew Letter Counter

A simple and stable Hebrew letter counter application with a graphical interface using PySide6.

## Features

- **Main Counter**: Displays the number of letters (Hebrew by default) in large, clear text
- **Detailed Statistics**: Total characters, words, lines, punctuation, and more
- **Customizable Settings**: Choose which characters to include in the main counter (Hebrew, English, numbers, special characters)
- **Dark/Light Mode**: Switch between themes
- **Save & Share**: Copy to clipboard or save results to Markdown file
- **RTL Support**: Full Hebrew language support

## Requirements

- Python 3.8+ (for development/running)
- PySide6
- Nuitka (for building EXE)

## Installation & Running

### Option 1: Run with Python

1. Install dependencies:
```bash
py -3.11 -m pip install -r requirements.txt
```

2. Run the application:
```bash
py -3.11 LaserCounter.py
```

### Option 2: Build Standalone EXE with Nuitka

1. Install dependencies:
```bash
py -3.11 -m pip install -r requirements.txt
```

2. Install Nuitka:
```bash
py -3.11 -m pip install nuitka
```

3. Build the EXE:
```bash
py -3.11 -m nuitka --standalone --onefile --windows-disable-console --enable-plugin=pyside6 --company-name="abaye" --product-name="LaserCounter" --file-version=1.0.0.0 --product-version=1.0.0 --file-description="Hebrew Letter Counter" --output-dir=dist --output-filename=LaserCounter.exe --windows-icon-from-ico=icon.png LaserCounter.py
```

**Note**: Make sure you have an `icon.png` file in the project directory if using the `--windows-icon-from-ico` flag.

The built executable will be located at: `dist\LaserCounter.exe`

## Usage

1. **Input Text**: 
   - Paste from clipboard (Ctrl+V button)
   - Load text file
   - Type directly

2. **View Results**:
   - Main counter shows the number of letters (based on settings)
   - Additional details show comprehensive statistics

3. **Settings**:
   - Configure which characters to count in the main counter
   - Toggle dark/light mode
   - Add custom special characters

4. **Save**:
   - Copy main result to clipboard
   - Save full report as Markdown file

## Build Notes

- Build time: 3-10 minutes (first time)
- EXE size: ~50-80MB (includes Python runtime and PySide6)
- The executable is completely standalone and doesn't require Python installation

## Version

**v1.0.0** - February 2026

## Author

© 2026 abaye  
Email: cs@abaye.co
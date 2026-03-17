# WhatsappSearch

A desktop GUI application to search WhatsApp chat export files (.txt) for specific words or phrases. Shows only the most recent matching messages, automatically removing duplicates.

Ready-to-use .exe file included – Just double-click ‘whatsapp_gui.exe’ to run!

---

## Features

- OR Search: Find messages containing any of your keywords.
- AND Search: Find messages containing all words from a group (one group per line).
- Smart Deduplication: Automatically removes duplicate messages, keeping only the most recent occurrence.
- Results Summary: Shows total matches and unique matches.
- Standalone Executable: No Python installation needed – just click the .exe.
- WhatsApp Export Compatible: Works with standard WhatsApp chat .txt exports.
- Modern UI: Custom colors, logo support, resizable window.

---

## Quick Start (EXE Version)

1. Download the release folder containing ‘whatsapp_gui.exe’.
2. Double-click ‘whatsapp_gui.exe’ to launch the app.
3. Choose your WhatsApp chat file (.txt export) using the "Browse..." button.
4. Enter search terms:
   - Words OR (top box): Comma-separated or space-separated keywords.
   - Combinations AND (bottom box): One group of words per line (must match all words in a group).
5. Click "Searching without duplication".
6. View results in the bottom panel – shows date, sender, message, and duplicate count.

---

## Example Usage

OR Search: Enter ‘order, deal, price’ → Finds messages with any of these words.

AND Search:
order deal
price discount
text
→ Finds messages containing "order" AND "deal", OR "price" AND "discount".

---

## Results Format

Each result shows:

3/15/26 | 2:45 PM (Latest)

Ahmed

Order deal price discount 500

(1/10 Unique)

---

## Requirements (Source Code Version)

### Python Dependencies
pip install pillow
text

### Files needed
- ‘whatsapp_gui.py’ (main application)
- ‘logo.png’ (optional logo in header)
- ‘whatsapp_gui-2.spec’ (PyInstaller configuration)

---

## Building the EXE (Advanced Users)

1. Install PyInstaller: ‘pip install pyinstaller’
2. Run: ‘pyinstaller whatsapp_gui-2.spec’
3. Find ‘whatsapp_gui.exe’ in the ‘dist’ folder.

---

## How It Works

1. Parses WhatsApp format: ‘3/15/26, 2:45 PM - Ahmed: message text’
2. Searches messages using your keywords/phrases.
3. Deduplicates by normalizing text (removes extra spaces/symbols) and keeping the newest version.
4. Displays results with date, sender, text, and stats.

---

## Supported WhatsApp Export Format

3/15/26, 2:45 PM - Ahmed: Hello

3/15/26, 2:46 PM - Ahmed: Hello

3/16/26, 3:00 PM - Ahmed: Order deal price


The app finds duplicates across the entire chat and shows only the latest one.

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Error reading the file" | Ensure your .txt file is UTF-8 encoded and matches WhatsApp export format. |
| No results | Check spelling, try broader search terms, verify file path. |
| EXE doesn't start | Run as administrator, check Windows Defender exclusions, or use source code version. |

---

## Privacy & Security

- No internet connection required – everything runs locally.
- No data collection – your chat files stay on your computer.
- Source code available – review and modify as needed.

Made with care for WhatsApp chat analysis.


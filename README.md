# Minecraft Tree Chopping Bot

Unfinished Minecraft automation project for experimenting with screenshot
collection, dataset preparation, and eventually a computer-vision-assisted tree
chopping bot.

The current repo is intentionally scoped as a prototype. It does not yet detect
trees or play Minecraft by itself. What it does have is the beginning of a
workflow: capture gameplay screenshots, shuffle them into a training-friendly
image folder, and keep a small dry-run control loop scaffold for future bot
experiments.

## Current Status

- Captures Minecraft screenshots at a fixed interval with `mss`.
- Prepares captured screenshots into sequentially named dataset images.
- Keeps generated screenshots, local virtual environments, IDE files, and model
  artifacts out of Git.
- Includes the original exploratory notebook in `sample.ipynb`.
- Includes a cautious control-loop prototype that runs in dry-run mode unless
  explicitly told to control the mouse.

## Project Structure

```text
.
├── src/
│   ├── capture_screenshots.py   # Capture gameplay screenshots
│   ├── prepare_dataset.py       # Shuffle and rename screenshots
│   └── tree_chop_bot.py         # Experimental control-loop scaffold
├── data/                        # Local datasets; ignored except .gitkeep
├── models/                      # Local trained models; ignored except .gitkeep
├── docs/
│   └── ROADMAP.md               # What still needs to be built
├── sample.ipynb                 # Original notebook prototype
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Capture Screenshots

Open Minecraft, make sure the game window is visible, then run:

```bash
python src/capture_screenshots.py --interval 2 --output minecraft_screenshots
```

Stop capture with `Ctrl+C`.

Useful options:

```bash
python src/capture_screenshots.py --monitor 1 --max-frames 100
python src/capture_screenshots.py --output data/raw/minecraft_screenshots
```

## Prepare a Dataset Folder

After collecting images, shuffle and rename them:

```bash
python src/prepare_dataset.py --source minecraft_screenshots --output data/processed/tree_frames
```

This writes:

- `data/processed/tree_frames/images/img_000001.png`
- `data/processed/tree_frames/mapping.csv`

The mapping file tracks each original screenshot path to its new dataset name.

## Experimental Bot Scaffold

The bot scaffold is dry-run only by default:

```bash
python src/tree_chop_bot.py --duration 10
```

To let it move the mouse and hold click, pass `--execute`:

```bash
python src/tree_chop_bot.py --execute --duration 10
```

Use this only in a local single-player world or a testing environment. The
script does not understand Minecraft yet; it only proves where future movement
and chopping logic can connect.

## Roadmap

See `docs/ROADMAP.md` for the next pieces: labeling screenshots, training a
tree/log detector, adding a perception loop, and replacing the simple control
stub with real decisions.

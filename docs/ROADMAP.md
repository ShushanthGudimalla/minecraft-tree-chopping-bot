# Roadmap

This project is currently a data-collection prototype. A practical Minecraft
tree chopping bot still needs these pieces.

## 1. Collect Better Data

- Capture screenshots in forests, plains, and mixed lighting.
- Include screenshots where trees are centered, partly visible, and absent.
- Store local captures under `data/raw/` or `minecraft_screenshots/`.
- Keep raw images out of Git unless a small sample set is intentionally added.

## 2. Label Trees and Logs

- Choose a labeling format, such as YOLO bounding boxes or COCO JSON.
- Label visible tree trunks/log blocks rather than whole trees at first.
- Split labeled data into train, validation, and test sets.

## 3. Train a Detector

- Start with a lightweight object detector.
- Save trained weights under `models/` locally.
- Document model metrics before committing any model card or release artifact.

## 4. Add Perception

- Capture the current screen.
- Run the detector on each frame.
- Convert detections into actions: center the trunk, move forward, hold click,
  and stop when the block breaks or the target disappears.

## 5. Add Safer Controls

- Keep dry-run mode as the default.
- Add a hotkey kill switch.
- Limit runtime and movement range.
- Test only in a local single-player or controlled test world.


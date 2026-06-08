from __future__ import annotations

import argparse
import time
from datetime import datetime
from pathlib import Path


def positive_float(value: str) -> float:
    parsed = float(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def capture_screenshots(
    output_dir: Path,
    interval_seconds: float,
    monitor_index: int,
    max_frames: int | None,
) -> None:
    import mss
    import mss.tools

    output_dir.mkdir(parents=True, exist_ok=True)

    with mss.mss() as sct:
        if monitor_index >= len(sct.monitors):
            raise ValueError(
                f"Monitor {monitor_index} was not found. "
                f"Available monitor indexes: 0-{len(sct.monitors) - 1}"
            )

        monitor = sct.monitors[monitor_index]
        frame_count = 0

        print(f"Saving screenshots to: {output_dir.resolve()}")
        print(f"Capturing every {interval_seconds} seconds. Ctrl+C to stop.")

        try:
            while max_frames is None or frame_count < max_frames:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                filename = output_dir / f"mc_{timestamp}.png"

                image = sct.grab(monitor)
                mss.tools.to_png(image.rgb, image.size, output=str(filename))

                frame_count += 1
                if max_frames is None or frame_count < max_frames:
                    time.sleep(interval_seconds)
        except KeyboardInterrupt:
            print("\nStopped.")

    print(f"Captured {frame_count} screenshot(s).")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Capture Minecraft gameplay screenshots for bot training data."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("minecraft_screenshots"),
        help="Folder to write captured screenshots into.",
    )
    parser.add_argument(
        "--interval",
        type=positive_float,
        default=2.0,
        help="Seconds to wait between screenshots.",
    )
    parser.add_argument(
        "--monitor",
        type=int,
        default=1,
        help="mss monitor index. 1 is usually the primary monitor; 0 is all monitors.",
    )
    parser.add_argument(
        "--max-frames",
        type=positive_int,
        default=None,
        help="Optional maximum number of screenshots to capture.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    capture_screenshots(
        output_dir=args.output,
        interval_seconds=args.interval,
        monitor_index=args.monitor,
        max_frames=args.max_frames,
    )


if __name__ == "__main__":
    main()

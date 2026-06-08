from __future__ import annotations

import argparse
import time


def positive_float(value: str) -> float:
    parsed = float(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def run_dry(duration: float, sweep_pixels: int, sweep_seconds: float) -> None:
    print("Dry run. No mouse or keyboard input will be sent.")
    print(f"Duration: {duration} seconds")
    print(f"Each cycle would hold left click and sweep {sweep_pixels} pixels.")
    print(f"Sweep duration: {sweep_seconds} seconds")


def run_execute(duration: float, sweep_pixels: int, sweep_seconds: float) -> None:
    import pyautogui

    print("Executing in 3 seconds. Focus Minecraft now.")
    time.sleep(3)

    deadline = time.monotonic() + duration
    pyautogui.PAUSE = 0.05

    try:
        while time.monotonic() < deadline:
            pyautogui.mouseDown(button="left")
            pyautogui.moveRel(sweep_pixels, 0, duration=sweep_seconds)
            pyautogui.moveRel(-sweep_pixels, 0, duration=sweep_seconds)
            pyautogui.mouseUp(button="left")
            time.sleep(0.2)
    finally:
        pyautogui.mouseUp(button="left")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Experimental tree-chopping control scaffold. It does not detect "
            "trees yet; use it only for local testing."
        )
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually send mouse input. Without this flag the script is dry-run only.",
    )
    parser.add_argument(
        "--duration",
        type=positive_float,
        default=10.0,
        help="How many seconds to run.",
    )
    parser.add_argument(
        "--sweep-pixels",
        type=int,
        default=80,
        help="Horizontal mouse movement per chopping sweep.",
    )
    parser.add_argument(
        "--sweep-seconds",
        type=positive_float,
        default=0.25,
        help="How long each mouse sweep should take.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.execute:
        run_execute(args.duration, args.sweep_pixels, args.sweep_seconds)
    else:
        run_dry(args.duration, args.sweep_pixels, args.sweep_seconds)


if __name__ == "__main__":
    main()

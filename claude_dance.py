#!/usr/bin/env python3
"""
Claude's Dance Animation
A fun ASCII animation of Claude dancing!
"""

import time
import os
import sys

# Dance frames
FRAMES = [
    """
    \\o/
     |
    / \\
    """,
    """
     o
    /|\\
    / \\
    """,
    """
    \\o
     |\\
    / \\
    """,
    """
     o/
     |\\
    / \\
    """,
    """
    \\o/
     |
    / \\
    """,
    """
     o
    <|>
    / \\
    """,
    """
    \\o
     |>
    <  \\
    """,
    """
     o/
    <|
    / >
    """,
    """
    \\o/
     |
    / \\
    """,
    """
     |o|
     |
    < >
    """,
    """
    \\o/
     |
    / \\
    """,
]

LABELS = [
    "Let's Dance!",
    "Step Right",
    "Lean Left",
    "Lean Right",
    "Arms Up!",
    "The Robot",
    "Twist Left",
    "Twist Right",
    "Jump!",
    "Spin!",
    "Finale!",
]

def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')

def animate_dance(loops=2, speed=0.3):
    """
    Animate Claude's dance

    Args:
        loops: Number of times to repeat the dance
        speed: Delay between frames in seconds
    """
    try:
        for loop in range(loops):
            for frame, label in zip(FRAMES, LABELS):
                clear_screen()
                print("\n" * 2)
                print("=" * 40)
                print(f"  🎵 CLAUDE'S DANCE 🎵  (Loop {loop + 1}/{loops})")
                print("=" * 40)
                print(frame)
                print(f"\n    {label}")
                print("\n" + "=" * 40)
                time.sleep(speed)

        clear_screen()
        print("\n" * 3)
        print("=" * 40)
        print("  🎉 Thanks for watching! 🎉")
        print("=" * 40)
        print()

    except KeyboardInterrupt:
        print("\n\nDance interrupted! 👋")
        sys.exit(0)

if __name__ == "__main__":
    print("\n🎭 Starting Claude's Dance Animation...")
    print("Press Ctrl+C to stop\n")
    time.sleep(1)
    animate_dance(loops=2, speed=0.4)

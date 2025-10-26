#!/usr/bin/env python3
#
# create_video.py - Create video from rendered frames
#

import argparse
import os
import sys
from pathlib import Path

# Add current directory to Python path for utils import
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.image_utils import frames2video


def main():
    parser = argparse.ArgumentParser(description="Create video from rendered frames")
    parser.add_argument("--render_path", type=str, required=True,
                        help="Directory path containing rendered frames")
    parser.add_argument("--output_video", type=str, default="output_video.mp4",
                        help="Output video file path (default: output_video.mp4)")
    parser.add_argument("--fps", type=int, default=25,
                        help="Video frame rate (default: 25)")

    args = parser.parse_args()

    # Check if render path exists
    if not os.path.exists(args.render_path):
        print(f"Error: Render path does not exist: {args.render_path}")
        sys.exit(1)

    # Check if there are PNG files in the path
    png_files = list(Path(args.render_path).glob("*.png"))
    if not png_files:
        print(f"Error: No PNG files found in {args.render_path}")
        sys.exit(1)

    print(f"Found {len(png_files)} PNG files")
    print(f"Input path: {args.render_path}")
    print(f"Output video: {args.output_video}")
    print(f"Frame rate: {args.fps} FPS")

    try:
        # Create video
        frames2video(args.render_path, args.output_video)
        print(f"Video created successfully: {args.output_video}")
    except Exception as e:
        print(f"Error creating video: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
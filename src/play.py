from playsound3 import playsound
from pathlib import Path
from playsound3 import AVAILABLE_BACKENDS, DEFAULT_BACKEND

print(AVAILABLE_BACKENDS)  # for example: ["gstreamer", "ffmpeg", ...]
print(DEFAULT_BACKEND)  # for example: "gstreamer"

def main(directory_path: Path):
    mp3_files = sorted(directory_path.glob('*.mp3'))
    for mp3_file in mp3_files:
        playsound(str(mp3_file), block=True)

if __name__ == "__main__":
    directory_path = Path("./downloads")
    main(directory_path)


import subprocess
import requests
import time
import os

url = "https://media-hls.saawsedge.com/b-hls-08/3952510/3952510_240p.m3u8"

output_dir = r"C:\output4"
os.makedirs(output_dir, exist_ok=True)

while True:
    try:
        response = requests.head(url, timeout=10)

        if response.status_code == 200:
            print("Playlist found. Starting FFmpeg...")

            cmd = [
                r"C:\ffmpeg\bin\ffmpeg.exe",
                "-i", url,
                "-c", "copy",
                "-f", "segment",
                "-segment_time", "60",
                "-reset_timestamps", "1",
                os.path.join(output_dir, "output_%03d.mp4")
            ]

            subprocess.run(cmd)

            print("FFmpeg finished.")
            break

        else:
            print(f"Playlist not available yet. Status: {response.status_code}")

    except Exception as e:
        print(f"Check failed: {e}")

    print("Retrying in 30 seconds...")
    time.sleep(30)

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import subprocess
import requests

app = FastAPI()

FFMPEG_PATH = "ffmpeg"


class DownloadRequest(BaseModel):
    url: str


@app.post("/download")
async def download_video(request: DownloadRequest):

    try:
        response = requests.head(
            request.url,
            timeout=10,
            allow_redirects=True
        )

        if response.status_code not in [200, 206]:
            raise HTTPException(
                status_code=404,
                detail="Stream URL not available"
            )

        cmd = [
            FFMPEG_PATH,
            "-i", request.url,
            "-c", "copy",
            "-f", "mp4",
            "-movflags", "frag_keyframe+empty_moov",
            "pipe:1"
        ]

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL
        )

        return StreamingResponse(
            process.stdout,
            media_type="video/mp4",
            headers={
                "Content-Disposition": "attachment; filename=video.mp4"
            }
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=404,
            detail="Stream URL not available"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
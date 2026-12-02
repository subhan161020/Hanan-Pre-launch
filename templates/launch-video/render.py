"""Render HANAN launch scenes.

python3 render.py check   -> writes key-frame JPEGs to ./check
python3 render.py full    -> one MP4 per scene in ./parts, then final MP4
"""
import os, subprocess, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
SCENES = ["s1", "s2", "s3", "s4", "sp", "s5"]
CHECK = {"s1": [2.6], "s2": [2.8], "s3": [3.6], "s4": [3.0], "sp": [3.0], "s5": [3.6]}
ENC = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def open_scene(browser, sid):
    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    page.goto(f"file://{ROOT}/scenes.html")
    page.evaluate("document.fonts.ready")
    page.wait_for_function("document.fonts.status === 'loaded'")
    dur = page.evaluate(f"setup('{sid}')")
    page.wait_for_timeout(150)
    return page, dur


def main(mode):
    os.makedirs(f"{ROOT}/check", exist_ok=True)
    os.makedirs(f"{ROOT}/parts", exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for sid in (SCENES if mode == "full" else list(CHECK)):
            page, dur = open_scene(b, sid)
            if mode == "check":
                for t in CHECK[sid]:
                    page.evaluate(f"setT({t})")
                    page.screenshot(path=f"{ROOT}/check/{sid}_{t}.jpg", type="jpeg", quality=92)
            else:
                n = round(dur * FPS)
                tmp = f"{ROOT}/parts/{sid}.tmp.mp4"
                ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                       "-c:v", "mjpeg", "-i", "-", *ENC, tmp], stdin=subprocess.PIPE)
                for i in range(n):
                    page.evaluate(f"setT({i / FPS})")
                    ff.stdin.write(page.screenshot(type="jpeg", quality=92))
                ff.stdin.close()
                if ff.wait() == 0:
                    os.replace(tmp, f"{ROOT}/parts/{sid}.mp4")
                    print(sid, n, "frames")
                else:
                    sys.exit(f"ffmpeg failed on {sid}")
            page.close()
        b.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "check")

"""Local-only Flask MJPEG camera-streaming tutorial.

There is no recognition model or facial identity inference in this app.
"""
from flask import Flask, render_template, Response
import cv2
from stream_frames import generate_frames

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video")
def video():
    return Response(generate_frames(lambda: cv2.VideoCapture(0), cv2.imencode),
                    mimetype="multipart/x-mixed-replace; boundary=frame",
                    headers={"Cache-Control": "no-store"})


if __name__ == "__main__":
    # The camera route has no authentication; never bind it to a public address.
    app.run(host="127.0.0.1", debug=False)

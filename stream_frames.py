"""Generate an MJPEG stream without storing or globally opening the camera."""


def generate_frames(camera_factory, encode):
    """Open one camera lazily for a client, and release it on disconnect/error.

    camera_factory and encode are injected so the lifecycle is testable
    without requesting webcam permissions or displaying real camera frames.
    """
    camera = camera_factory()
    try:
        while True:
            success, frame = camera.read()
            if not success:
                return
            encoded, buffer = encode(".jpg", frame)
            if not encoded:
                continue
            jpeg = buffer.tobytes()
            yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" +
                   jpeg + b"\r\n")
    finally:
        camera.release()

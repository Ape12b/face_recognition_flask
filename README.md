# Flask fundamentals — local webcam streaming

A Flask/OpenCV learning project featuring an MJPEG webcam-streaming demo plus routing/template exercises. Despite the repository name, it has no face-detection or face-identification model; no recognition accuracy is claimed.

## Run locally (optional, requires a webcam)

Install the packages in `requirements.txt`, run `python app.py`, then visit the loopback URL displayed by Flask. Press **Start camera** to open a stream, **Stop camera** to end it. The server binds to 127.0.0.1 and debug mode is off. There is no authentication: keep it on your trusted local computer. Camera frames are not deliberately persisted by the server.

`python -m unittest -v` runs three data-free stream lifecycle tests with fake camera/encoder objects. Live Flask/OpenCV streaming and a real webcam have not been tested in this audit; no webcam was activated.

## Project map

- [app.py](app.py): MJPEG video streaming.
- [templates/index.html](templates/index.html): streaming page.
- [main.py](main.py) and [tutorials/](tutorials/): Flask fundamentals; the historical score-checker example and shared template are not a separate runnable service.

No real camera frames were accessed for this audit. Do not add a face-recognition model or distribute biometric recordings without informed consent and an appropriate privacy/security design.

## Original Flask tutorial notes


### Redirect and url_to

This can be use to build dynamic URLs

``` python
@app.route("/result/<int:score>")
def result(score):
    status = "success" if score > 60 else "fail"
    return redirect(url_for(status, score=score))

@app.route("/pass/<int:score>")
def success(score):
    return "The person has passed!"

@app.route("/fail/<int:score>")
def fail(score):
    return "The person has failed"
```

### Render template

1. Create a folder called "templates" in your root directory.
2. Place your HTML code in the "templates" folder.
3. Call it as such

``` python
return render_templates('file_name.html)
```

Depending upon the score, the URL will change
```
http://127.0.0.1:5000/result/40 -> http://127.0.0.1:5000/fail/40
"The person has failed"

http://127.0.0.1:5000/result/100 -> http://127.0.0.1:5000/success/100
"The person has passed!"
```

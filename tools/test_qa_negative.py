"""Write a deliberately broken page for a negative test of _skill-web-3d-qa/scripts/qa_check.py.

Usage: python tools/test_qa_negative.py [out_dir]
Default out_dir: reports/_qa-negative-test
Serve out_dir on 127.0.0.1 and run qa_check.py against it. Expected failures:
console, requests, document, labels, contrast, canvas, overflow_desktop, overflow_mobile.
Expected warnings: tap_targets. no_javascript should pass (text is in the HTML).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "reports" / "_qa-negative-test"
out.mkdir(parents=True, exist_ok=True)

BODY = " ".join(["This deliberately broken test page has enough readable words to pass the no-JavaScript word count check."] * 4)

HTML = f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Negative QA test page</title>
  <style>
    body {{ font-family: sans-serif; background: #ffffff; color: #111111; margin: 0; }}
    .low {{ color: #cccccc; }}
    h1 {{ font-size: 32px; }}
    h3 {{ margin-top: 0; }}
    .wide {{ width: 1600px; height: 10px; background: #ddd; }}
    button.tiny {{ width: 16px; height: 16px; padding: 0; border: 0; background: #333; }}
    canvas {{ display: block; width: 300px; height: 150px; background: #f4f4f4; }}
  </style>
</head>
<body>
  <h1>Negative QA test page</h1>
  <h3>Skipped heading level</h3>
  <p class="low">Low contrast grey text on a white background.</p>
  <p>{BODY}</p>
  <img src="missing-image.png" width="20" height="20">
  <button><svg width="16" height="16"><rect width="16" height="16" fill="#000"></rect></svg></button>
  <button class="tiny" aria-label="tiny"></button>
  <input type="text">
  <div id="dup"></div><div id="dup"></div>
  <canvas id="blank" width="300" height="150"></canvas>
  <div class="wide"></div>
  <script>
    console.error("deliberate console error for the QA negative test");
    setTimeout(function () {{ throw new Error("deliberate uncaught error for the QA negative test"); }}, 50);
  </script>
</body>
</html>
"""
(out / "index.html").write_text(HTML, encoding="utf-8")
print("written:", out / "index.html")

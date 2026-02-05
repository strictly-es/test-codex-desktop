from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/api/hello")
def read_hello():
    return {"message": "Hello World"}


@app.get("/", response_class=HTMLResponse)
def read_root():
    return """<!doctype html>
<html lang="ja">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Hello World</title>
    <style>
      body { font-family: system-ui, -apple-system, sans-serif; padding: 24px; }
      .card { border: 1px solid #ddd; border-radius: 8px; padding: 16px; max-width: 420px; }
      .title { font-size: 20px; margin-bottom: 8px; }
      .value { font-size: 18px; color: #2b6cb0; }
    </style>
  </head>
  <body>
    <div class="card">
      <div class="title">Hello World API の結果</div>
      <div id="result" class="value">読み込み中...</div>
    </div>
    <script>
      fetch("/api/hello")
        .then((r) => r.json())
        .then((d) => {
          document.getElementById("result").textContent = d.message ?? "No message";
        })
        .catch(() => {
          document.getElementById("result").textContent = "取得に失敗しました";
        });
    </script>
  </body>
</html>
"""

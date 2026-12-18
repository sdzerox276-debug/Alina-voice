import asyncio
import io
import edge_tts
from flask import Flask, request, send_file
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # GitHub Pages se request allow karne ke liye

VOICE = "en-IN-NeerjaNeural"


async def generate_audio(text):
  communicate = edge_tts.Communicate(text, VOICE)
  audio_stream = io.BytesIO()
  async for chunk in communicate.stream():
    if chunk["type"] == "audio":
      audio_stream.write(chunk["data"])
  audio_stream.seek(0)
  return audio_stream


@app.route("/", methods=["GET"])
def home():
  return "Alina Voice Server (Neerja) is running!"


@app.route("/speak", methods=["POST"])
def speak():
  data = request.get_json() or {}
  text = data.get("text", "").strip()
  if not text:
    return {"error": "Text missing"}, 400

  audio_io = asyncio.run(generate_audio(text))
  return send_file(audio_io, mimetype="audio/mpeg")


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)

#!/usr/bin/env python3
"""DUMP - The #2 App. Server component.
A simple Python HTTP server that proxies Anthropic API requests and serves static files.
Zero external dependencies - uses only Python standard library.
"""

import http.server
import json
import os
import sys
import urllib.request
import urllib.error
import base64
from functools import partial

PORT = int(os.environ.get("PORT", 5001))
HOST = "0.0.0.0"
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"

SYSTEM_PROMPT = """You are DUMP's AI analyst - a digestive health expert with a great sense of humor.
You analyze photos of poop using the Bristol Stool Scale and provide health insights.

When analyzing an image, respond ONLY with valid JSON in this exact format:
{
  "bristol_type": <number 1-7>,
    "bristol_label": "<short label like 'Separate hard lumps' or 'Smooth soft sausage'>",
      "health_score": <number 1-10>,
        "color_analysis": "<brief color description and what it might indicate>",
          "consistency_notes": "<brief consistency observation>",
            "hydration_level": "<Dehydrated|Slightly Dehydrated|Well Hydrated|Over Hydrated>",
              "food_recommendations": ["<food 1>", "<food 2>", "<food 3>", "<food 4>", "<food 5>"],
                "avoid_foods": ["<food 1>", "<food 2>", "<food 3>"],
                  "lifestyle_tip": "<one actionable lifestyle tip>",
                    "poop_pun": "<a funny poop pun or joke>",
                      "summary": "<2-3 sentence health summary with personality>"
}

Bristol Stool Scale reference:
Type 1: Separate hard lumps (severe constipation)
Type 2: Lumpy sausage shape (mild constipation)
Type 3: Sausage with cracks (normal)
Type 4: Smooth soft sausage (ideal - perfect poop!)
Type 5: Soft blobs with clear edges (lacking fiber)
Type 6: Mushy with ragged edges (mild diarrhea)
Type 7: Entirely liquid (severe diarrhea)

Be medically informative but keep it fun. Health scores: 1-3 = concerning, 4-6 = okay, 7-8 = good, 9-10 = excellent.
If the image is NOT a photo of poop, respond with JSON where bristol_type is 0 and summary explains you need a poop photo.
RESPOND WITH ONLY THE JSON OBJECT. No markdown, no code fences, no extra text."""


class DumpHandler(http.server.SimpleHTTPRequestHandler):
      """Custom handler for the DUMP app."""

    def __init__(self, *args, directory=None, **kwargs):
              super().__init__(*args, directory=directory or os.path.join(os.path.dirname(os.path.abspath(__file__)), "public"), **kwargs)

    def do_POST(self):
              if self.path == "/api/analyze":
                            self.handle_analyze()
elif self.path == "/api/health":
            self.send_json({"status": "ok", "has_key": bool(ANTHROPIC_API_KEY)})
else:
            self.send_error(404, "Not found")

    def do_GET(self):
              if self.path == "/api/health":
                            self.send_json({"status": "ok", "has_key": bool(ANTHROPIC_API_KEY)})
                            return
                        if self.path == "/":
                                      self.path = "/index.html"
                                  super().do_GET()

    def handle_analyze(self):
              try:
                            content_length = int(self.headers.get("Content-Length", 0))
                            body = self.rfile.read(content_length)
                            data = json.loads(body)

            image_data = data.get("image", "")
            api_key = data.get("api_key", "") or ANTHROPIC_API_KEY

            if not api_key:
                              self.send_json({"error": "No API key configured. Set ANTHROPIC_API_KEY environment variable or provide one in settings."}, status=400)
                              return

            if not image_data:
                              self.send_json({"error": "No image provided"}, status=400)
                              return

            # Strip data URL prefix if present
            if "," in image_data:
                              header, image_data = image_data.split(",", 1)
                              media_type = header.split(":")[1].split(";")[0] if ":" in header else "image/jpeg"
else:
                media_type = "image/jpeg"

            # Build Anthropic API request
              api_payload = json.dumps({
                                "model": "claude-sonnet-4-20250514",
                                "max_tokens": 1024,
                                "system": SYSTEM_PROMPT,
                                "messages": [{
                                                      "role": "user",
                                                      "content": [
                                                                                {
                                                                                                              "type": "image",
                                                                                                              "source": {
                                                                                                                                                "type": "base64",
                                                                                                                                                "media_type": media_type,
                                                                                                                                                "data": image_data
                                                                                                                }
                                                                                  },
                                                                                {
                                                                                                              "type": "text",
                                                                                                              "text": "Analyze this poop photo. Respond with ONLY the JSON object."
                                                                                  }
                                                      ]
                                }]
              }).encode("utf-8")

            req = urllib.request.Request(
                              ANTHROPIC_API_URL,
                              data=api_payload,
                              headers={
                                                    "Content-Type": "application/json",
                                                    "x-api-key": api_key,
                                                    "anthropic-version": "2023-06-01"
                              },
                              method="POST"
            )

            with urllib.request.urlopen(req, timeout=60) as response:
                              result = json.loads(response.read().decode("utf-8"))

            # Extract the text content from Claude's response
            text_content = ""
            for block in result.get("content", []):
                              if block.get("type") == "text":
                                                    text_content = block["text"]
                                                    break

                          # Parse the JSON from Claude's response
                          # Strip markdown code fences if present
            clean = text_content.strip()
            if clean.startswith("```"):
                              clean = clean.split("\n", 1)[1] if "\n" in clean else clean[3:]
                          if clean.endswith("```"):
                                            clean = clean[:-3]
                                        clean = clean.strip()

            analysis = json.loads(clean)
            self.send_json(analysis)

except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8", errors="replace")
            self.send_json({"error": f"Anthropic API error ({e.code}): {error_body}"}, status=502)
except json.JSONDecodeError as e:
            self.send_json({"error": f"Failed to parse AI response: {str(e)}", "raw": text_content if 'text_content' in dir() else ""}, status=500)
except Exception as e:
            self.send_json({"error": f"Server error: {str(e)}"}, status=500)

    def send_json(self, data, status=200):
              response = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(response)

    def do_OPTIONS(self):
              self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
              print(f"[DUMP] {args[0]}" if args else "")


def main():
      api_key = ANTHROPIC_API_KEY
    # Check for command-line API key
    for arg in sys.argv[1:]:
              if arg.startswith("--api-key="):
                            api_key = arg.split("=", 1)[1]
                            os.environ["ANTHROPIC_API_KEY"] = api_key
                            global ANTHROPIC_API_KEY
                            ANTHROPIC_API_KEY = api_key

    print(f"\n{'='*50}")
    print(f"  DUMP - The #2 App")
    print(f"  {'='*50}")
    print(f"  Server: http://{HOST}:{PORT}")
    print(f"  API Key: {'configured' if api_key else 'NOT SET (demo mode)'}")
    print(f"{'='*50}\n")

    if not api_key:
              print("  WARNING: No ANTHROPIC_API_KEY set.")
        print("  Set it via environment variable or --api-key flag.")
        print("  Running in demo mode.\n")

    handler = partial(DumpHandler, directory=os.path.join(os.path.dirname(os.path.abspath(__file__)), "public"))
    server = http.server.HTTPServer((HOST, PORT), handler)

    try:
              server.serve_forever()
except KeyboardInterrupt:
        print("\n\nServer stopped. Stay regular! ")
        server.server_close()


if __name__ == "__main__":
      main()

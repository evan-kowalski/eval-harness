import os
import sys
import time
import json
import urllib.request
import urllib.error

def main():
      model = os.environ.get("MODEL", "DeepSeek-R1")
      prompt = os.environ.get("PROMPT", "What is the capital of France? Answer in one short sentence.")
      token = os.environ.get("GITHUB_TOKEN", "")
      url = "https://models.inference.ai.azure.com/chat/completions"

    headers = {
              "Content-Type": "application/json",
              "Authorization": f"Bearer {token}"
    }

    payload = {
              "messages": ["role": "user"],
        "model": model,
              "temperature": 0.7
    }

    data = json.dumps(payload).encode("utf-8")
    max_retries = 5
    delay = 2.0
    result = None

    for attempt in range(max_retries + 1):
              start = time.time()
              req = urllib.request.Request(url, data=data, headers=headers, method="POST")
              try:
                            with urllib.request.urlopen(req, timeout=120) as resp:
                                              lat = time.time() - start
                                              body = json.loads(resp.read().decode("utf-8"))
                                              msg = body["choices"][0]["message"]["content"] if "choices" in body and body["choices"] else str(body)
                                              result = {
                                                                    "prompt": prompt,
                                                                    "model": model,
                                                                    "response": msg,
                                                                    "latency": round(lat, 4),
                                                                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(start)),
                                                                    "status": "success"
                                              }
                                              break
              except urllib.error.HTTPError as e:
                            lat = time.time() - start
                            if e.code == 429 and attempt < max_retries:
                                              time.sleep(delay)
                                              delay *= 2.0
                                              continue
                                          err = e.read().decode("utf-8", errors="replace")
                            result = {
                                              "prompt": prompt,
                                              "model": model,
                                              "response": f"HTTP {e.code}: {err}",
                                              "latency": round(lat, 4),
                                              "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(start)),
                                              "status": "error"
                            }
                            break
except Exception as e:
            lat = time.time() - start
            result = {
                              "prompt": prompt,
                              "model": model,
                              "response": str(e),
                              "latency": round(lat, 4),
                              "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(start)),
                              "status": "exception"
            }
            break

    print("Result:", json.dumps(result, indent=2))
    with open("results.jsonl", "a", encoding="utf-8") as f:
              f.write(json.dumps(result, ensure_ascii=False) + "
                      ")

                      if __name__ == "__main__":
          main()

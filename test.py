import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "qwen3.5:4b",
    "prompt": "Explain neural networks",
    "stream": False
}

response = requests.post(url, json=payload, timeout=1200)

response.raise_for_status()

result = response.json()

# Inspect the complete response
print(result)

# Extract individual fields
generated_text = result.get("response")
model = result.get("model")
finished = result.get("done")

# Performance information
total_duration = result.get("total_duration")
input_tokens = result.get("prompt_eval_count")
output_tokens = result.get("eval_count")

print("Generated text:", generated_text)
print("Model:", model)
print("Finished:", finished)
print("Total duration:", total_duration)
print("Input tokens:", input_tokens)
print("Output tokens:", output_tokens)
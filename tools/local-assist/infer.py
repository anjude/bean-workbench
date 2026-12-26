import json
import sys
from pathlib import Path
from huggingface_hub import snapshot_download
from mlx_lm import generate, load
import mlx.core as mx

path = snapshot_download("mlx-community/Qwen3.5-9B-4bit",
                         revision="8b2b98c00a6b4d291155e4890773ca8f769aee53",
                         allow_patterns=["*.json", "*.jinja", "*.safetensors", "*.txt"], local_files_only=True)
for shard in set(json.loads((Path(path)/'model.safetensors.index.json').read_text())['weight_map'].values()):
    if not (Path(path)/shard).is_file():
        raise FileNotFoundError(shard)
model, tokenizer = load(path)
prompt = tokenizer.apply_chat_template(
    [{"role": "user", "content": sys.stdin.read()}],
    tokenize=False, add_generation_prompt=True, enable_thinking=False)
answer = generate(model, tokenizer, prompt=prompt, max_tokens=3000)
print(json.dumps(dict(answer=answer, peak_mb=round(mx.get_peak_memory()/1e6))))

"""用固定输入试跑，不采纳生成结果。"""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
samples = {
    'prototype': ('html', '大鹅便签年度目标，鼠尾草绿。显示阅读 12 本，已读 3 本，点击记录一本更新数字和进度，满 12 本禁用按钮。'),
    'poster': ('html', '制作 1080×1440 暖白底简洁海报，标题「一年读完 12 本书」，副标题「每月一本」，用 CSS 绘制书本。'),
}
root = here.parents[1]/'.agents/local-config/local-assist'
root.mkdir(parents=True, exist_ok=True)
out = Path(tempfile.mkdtemp(dir=root))
config = out/'trial.json'
config.write_text(json.dumps(dict(enabled=True, timeout=180, stages=dict.fromkeys(samples,'shadow'))))
print(out, flush=True)
for stage, (suffix, prompt) in samples.items():
    source = out/(stage+'.input')
    source.write_text(prompt)
    target = out/(stage+'.'+suffix)
    result = subprocess.run([sys.executable,here/'run.py',stage,source,target,'--manifest',config],
                            capture_output=True, text=True)
    print(stage, result.stdout.strip(), result.stderr.strip(), target.exists(), flush=True)

"""让 YuE2 Studio 在校验前解析指向工作台模型缓存的软链接。"""
from pathlib import Path

root = Path(__file__).resolve().parents[2]
config = root / ".agents/local-config/yue2-studio/yue2_studio/config.py"
text = config.read_text(encoding="utf-8")
for old in (
    'CONVERTED_DIR = MODELS_DIR / "converted"',
    'VAE_DIR = MODELS_DIR / "vae"',
    'return self.models_dir / "converted"',
    'return self.models_dir / "vae"',
):
    new = old.replace('MODELS_DIR / "converted"', '(MODELS_DIR / "converted").resolve()')
    new = new.replace('MODELS_DIR / "vae"', '(MODELS_DIR / "vae").resolve()')
    new = new.replace('self.models_dir / "converted"', '(self.models_dir / "converted").resolve()')
    new = new.replace('self.models_dir / "vae"', '(self.models_dir / "vae").resolve()')
    if old in text:
        text = text.replace(old, new, 1)
    elif new not in text:
        raise SystemExit(f"YuE2 Studio 配置结构已改变，请检查：{old}")
config.write_text(text, encoding="utf-8")

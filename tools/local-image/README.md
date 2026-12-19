# 本机图片生成

通过本机 MFLUX 和 Z-Image Turbo Q4 生成图片。默认 512 × 768、6 步和低内存模式，先用于预览；画面确认后可用 `--width`、`--height`、`--steps` 提高参数，按需指定随机种子 `--seed`。实际瞬时功率取决于机器负载。

```sh
python3 tools/local-image/generate.py --prompt '画面描述' --output /绝对路径/图片.png
```

依赖 `.agents/local-config/models/xhs-image-venv/` 内的 MFLUX 和 `.agents/local-config/models/z-image-turbo-q4/` 模型；输出图片及参数记录放在用户或任务指定的位置。输出文件已存在时停止，避免覆盖。

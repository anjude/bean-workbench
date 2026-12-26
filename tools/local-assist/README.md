# 本地辅助试跑

本期本地模型只辅助生图、海报排版与独立 HTML 原型。Codex 负责项目代码、测试、排错与评审。确认原型后由 Codex 在项目中实现。

工作台默认读取同目录 manifest.json。任务根目录有 local-assist.json 时用它完整替换默认配置，显式指定的 --manifest 优先。用户要求本次关闭时直接跳过。enabled 为 false 或没有对应阶段时沿用原流程。一个阶段只运行一次，失败立即切回，禁止自动重试。

| 阶段 | 本地候选 | 采用前必须检查 |
|---|---|---|
| 00 建档 | 沿用编号脚本与模板 | 路径和编号 |
| 01 需求 | 原流程决定范围、歧义与验收条件 | 对照用户要求 |
| 02 prototype | Qwen 生成单文件交互原型 | 离线隔离预览，按需求点击每条路径，核对移动端、空态、异常态和并排方案，保留用户确认 |
| 02 poster | Qwen 生成海报 HTML | 与定稿逐字比对，检查目标尺寸、裁切、字体与层次，按原流程导出 |
| 02 illustration | 本机 Z-Image 出无字配图 | 核对主体、风格、留白及品牌一致性 |
| 03 实现与评审 | 类型、格式、契约生成优先已有工具 | 业务代码、数据迁移和评审保留原流程 |
| 04 交付 | 沿用构建与检查脚本 | 原流程核验部署和交接 |

将 manifest.json 复制到任务目录命名为 local-assist.json，设 enabled 为 true，只修改需要的阶段。off 跳过，shadow 生成对照样本并继续原流程，draft 生成待复核草稿。先 shadow，用相同输入对照原流程，记录缺陷、耗时、模型及主会话实际 token 用量。仅在代表样本质量达到原标准且节省用量后手动改 draft。任一缺陷、疑问或缺少验证环境都回原流程。切回时设该项 off 或关闭总开关。对照期有额外开销。

从工作台根目录运行，输入只放该步所需的脱敏文本，输出使用独立的新文件。按上面的优先级由调用方选配置，默认配置可省略 --manifest。

```sh
python3 tools/local-assist/run.py prototype brief.txt trial/preview.html --manifest task/workbench/local-assist.json
```

退出码 0 仅表示 draft 可复核。其他退出码或命令中断均由调用方用原始输入执行原流程，禁止读取旧文件充当结果。--off 强制跳过。模型生成的 HTML 视为不可信，检查代码后在无网络、无本地文件权限的隔离环境预览。输出目录只放草稿，不自动覆盖、执行或发布。

文本使用 [Qwen3.5-9B MLX 4bit](https://huggingface.co/mlx-community/Qwen3.5-9B-4bit)，运行时离线。首次准备缓存用以下命令。配图依赖 [本机图片工具](../local-image/README.md)。

```sh
uv run --no-project --python 3.12 --with mlx-lm==0.32.2 python -c 'from huggingface_hub import snapshot_download; snapshot_download("mlx-community/Qwen3.5-9B-4bit",revision="8b2b98c00a6b4d291155e4890773ca8f769aee53")'
```

# hunyuan-3d

A Chinese-language agent skill for Tencent Hunyuan 3D Studio. Includes a read-only Python helper for duplicate checks and GLB inspection.

面向 Codex、Antigravity 等助手的中文技能，处理腾讯混元 3D 网页版的单图建模、排队续跑、下载和验收。非腾讯官方项目。

## 角色参考图预处理

默认先用宿主已有的图生图工具（如 Nano Banana 或 ImageGen）润色原画，按需将坐姿、抱物等改成方便绑骨的自然 A 姿，再对照原图检查五官、服装、手指和轮廓。仅换白底不算完成。技能不自带生图模型，工具不可用时会停在上传前。生图服务与混元的额度分别计算。

> 先用 Nano Banana 把这张抱书人物原画改成空手 A 姿，保留发饰和裙摆刺绣。检查双手与头发是否粘连，给我看修正前后对比，先不上传混元。

## 安装

将仓库克隆到助手能读取的技能目录。例如在 PowerShell 中运行

```powershell
git clone https://github.com/Yvainekuozyx-la/hunyuan-3d.git "$HOME/.agents/skills/hunyuan-3d"
```

重新打开会话。若助手未自动发现技能，可在 Antigravity 中直接指定本地 SKILL.md 的完整路径，要求助手读取后执行。使用其他目录时请相应调整脚本路径。

## 第一次使用

> 使用 hunyuan-3d 检查混元网页的免费次数和已有资产。先不要上传、提交或发布。

> 用已授权的 refs/Character.png 生成一次带纹理的高模，只用免费次数。先核对 status.md，再下载 GLB 并检查面数。

需要宿主提供浏览器和文件选择能力，登录由用户完成。页面可能改版，免费额度和可见性以当前账号显示为准。仅上传有权使用且允许发送给平台的素材。

## 本地检查

在仓库根目录使用 Python 3.9+，无需安装第三方包。先准备 UTF-8 任务记录文件 status.md。

```sh
python scripts/check.py check refs/ready/Character-v01.png status.md
python scripts/check.py inspect raw_glb/Character.glb
python scripts/check.py inspect raw_glb/Character.glb --faces 80000
```

将示例面数替换为页面实际值。check 输出 SHA256，请把它写进任务记录。它只能识别已经登记过的相同文件。inspect 检查常规内嵌纹理三角网格 GLB 的结构与面数，不能判断外观、版权或绑定质量。返回 0 表示检查通过，2 表示需要复核。脚本不连接网站，也不保存账户信息。

完整流程见 [SKILL.md](SKILL.md)。

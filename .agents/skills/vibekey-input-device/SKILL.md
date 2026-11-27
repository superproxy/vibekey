---
name: vibekey-input-device
description: >-
  Builds vibekey layers 01-04 and AxonKey application schemes
  (axonkey-device-apps). Use when adding a remote model (rc003, arn9, xmBt29 /
  chinamobile), creating {产品}.axonkey-{device}.json, mapping voice when BLE
  mic is unsupported (Win+H toggle), syncing mappings via axonkey-cli, or
  updating this skill / 应用方案.
---

# vibekey 输入设备 / 应用方案

## 概念

| 词 | 含义 |
| --- | --- |
| 品类 | **数字键盘遥控器**（当前）→ **通用设备**（后续）；见 `01/种类.md` |
| `device` / `deviceId` | **型号**（落在某一品类下） |
| 应用方案 | key映射程序 × 遥控器型号 × 应用程序 |
| 命名模板 | `axonkey-device-apps` |
| 落地文件 | `{产品}.axonkey-{device}`；apps 在内容 |
| BLE 录音不可用 | 不走虚拟麦；`voice.click` → `Win+H`；再按再发 Win+H 结束 |

## 目录

```
01-遥控器规范/{型号}.md|.json
02-程序能力/{App}.md
03-关联/{型号}/…
04-应用方案/AxonKey/{产品}.axonkey-{型号}.json
```

## 现成方案

| 方案 | 品类 | 文件 | 语音 |
| --- | --- | --- | --- |
| axonkey-xmBt29-apps | **数字键盘遥控器** | `快意编程v1.axonkey-xmBt29.json` | Win+H + 数字 0–9（**当前**；kind=`xmBt29`） |
| axonkey-arn9-apps | 通用设备 | `快意编程v1.axonkey-arn9.json` | Win+H（小米侧沿用；后续品类） |
| axonkey-rc003-apps | 通用设备 | `快意编程v1.axonkey-rc003.json` | 未适配 / 存档 |

## 原则

1. 一文件一职责；表格式。
2. 按键以实物为准。
3. 映射程序不支持蓝牙录音 → AxonKey 内 `shortcut` `["Win","H"]`，仅 `click`。
4. 落地名 `{产品}.axonkey-{device}`。
5. arn9 不依赖 SayAll。
6. 改键后必须用 `axonkey-cli` 写入本机实例，不能只改仓库 JSON。

## 落地 arn9（Win+H）

1. `01/arn9`：公共键同 rc003；`voice.click` = Win+H。
2. `03/arn9`：关联注明语音→Win+H。
3. `04/AxonKey/快意编程v1.axonkey-arn9.json`：各 profile 的 `voice.click` 写入 Win+H；其它键复制 rc003。
4. `format`=`axonkey-arn9`，`deviceId`=`arn9`。
5. 导入 AxonKey 后点语音键应打开系统听写；再点关闭/完成。

### Win+H 行为片段

```json
{
  "id": "voice-click-win-h",
  "enabled": true,
  "type": "shortcut",
  "keys": ["Win", "H"]
}
```

## Cursor：确认长按提交

前提：Cursor Settings → Agents → 开启 **Submit with Ctrl+Enter**（Enter=换行）。

| 键 | 触发 | 动作 |
| --- | --- | --- |
| 确认 | 单击 | Enter（换行） |
| 确认 | 长按 | Mod+Enter（提交；Win 上 Mod=Ctrl） |

## 全局：主页 Win+Tab + 左/右选窗

仅「快意编程v1-全局」；其它 profile 主页仍只单击 Alt+Tab。上/下仍滚轮。

| 键 | 触发 | 动作 |
| --- | --- | --- |
| 主页 | 单击 | Win+Tab（任务视图） |
| 左 / 右 | 单击 | Left / Right（视图内选窗） |
| 确认 | 单击 | Enter（选定） |
| 返回 | 单击 | Esc（关闭） |
| 主页 | 长按 | Alt+Shift+Tab（立刻上一窗） |
| 主页 | 双击 | Alt+Tab（立刻下一窗） |

```powershell
$profile = "快意编程v1-全局"
Set-Seq home click '[{"type":"shortcut","keys":["Win","Tab"],"enabled":true}]'
Set-Seq home longPress '[{"type":"shortcut","keys":["Alt","Shift","Tab"],"enabled":true}]'
Set-Seq home doubleClick '[{"type":"shortcut","keys":["Alt","Tab"],"enabled":true}]'
Set-Seq left click '[{"type":"key","key":"Left","enabled":true}]'
Set-Seq right click '[{"type":"key","key":"Right","enabled":true}]'
```

## 企业微信：聊天 + 功能分类

| 键 | 触发 | 动作 |
| --- | --- | --- |
| 左 / 右 | 单击 | Ctrl+Up / Ctrl+Down（切聊天） |
| 音量+ / 音量- | 单击 | Ctrl+Shift+Tab / Ctrl+Tab（切功能分类） |

```powershell
$profile = "快意编程v1-企业微信"
Set-Seq left click '[{"type":"shortcut","keys":["Mod","Up"],"enabled":true}]'
Set-Seq right click '[{"type":"shortcut","keys":["Mod","Down"],"enabled":true}]'
Set-Seq volumeUp click '[{"type":"shortcut","keys":["Mod","Shift","Tab"],"enabled":true}]'
Set-Seq volumeDown click '[{"type":"shortcut","keys":["Mod","Tab"],"enabled":true}]'
```

## xmBt29（数字键盘遥控器）

品类：**数字键盘遥控器**（不是通用设备；通用设备后续另案）。  
AxonKey `kind`=`xmBt29`（口语 chinamobile）。数字 0–9 为本品类核心键。

| 键（短名） | CLI button | 动作 |
| --- | --- | --- |
| digit0–9 | `xmBt29.digitN` | key `N`（必备） |
| delete | `xmBt29.delete` | Backspace |
| 公共键 | `cmiotA15.*`（power/voice/up…） | 应用层映射 |

落地：`04/.../快意编程v1.axonkey-xmBt29.json`；同步脚本 `agents/sync_xmbt29.py`。  
本机实例：`18ebc19fff90fc44-0`。CLI **不能**用短名 `up`，必须 `cmiotA15.up`。

## axonkey-cli（本机同步）

CLI：`%LOCALAPPDATA%\Axonkey\axonkey-cli.exe`  
本机实例：`18e7d7532e470190-0`（小米，kind 或为 `rc003`，方案 arn9）；`18ebc19fff90fc44-0`（移动 xmBt29）  
PowerShell 会剥 JSON 引号，**必须**用 `ProcessStartInfo` 传 `--sequence`（或用 Python subprocess）。

### 查询

```powershell
$cli = "$env:LOCALAPPDATA\Axonkey\axonkey-cli.exe"
& $cli status --json
& $cli device list --json
& $cli profile list --instance 18e7d7532e470190-0
& $cli profile application-list --instance 18e7d7532e470190-0
& $cli mapping list --instance 18e7d7532e470190-0 --profile "快意编程v1-Cursor" --json
```

### 创建 profile + 绑应用

```powershell
$cli = "$env:LOCALAPPDATA\Axonkey\axonkey-cli.exe"
$inst = "18e7d7532e470190-0"
& $cli profile create --instance $inst --name "快意编程v1-Cursor"
& $cli profile application-set --instance $inst `
  --application "windows:c:\users\59300\appdata\local\programs\cursor\cursor.exe" `
  --profile "快意编程v1-Cursor"
```

创建后把返回的 `profile.id` 写回 `04/.../快意编程v1.axonkey-arn9.json`（前缀 `arn9:`）。

### 写映射（含 Cursor 确认长按）

```powershell
$cli = "$env:LOCALAPPDATA\Axonkey\axonkey-cli.exe"
$inst = "18e7d7532e470190-0"
$profile = "快意编程v1-Cursor"

function Invoke-Axon([string]$Arguments) {
  $psi = New-Object System.Diagnostics.ProcessStartInfo
  $psi.FileName = $cli
  $psi.Arguments = $Arguments
  $psi.UseShellExecute = $false
  $psi.RedirectStandardOutput = $true
  $psi.RedirectStandardError = $true
  $psi.CreateNoWindow = $true
  $p = [System.Diagnostics.Process]::Start($psi)
  $out = $p.StandardOutput.ReadToEnd()
  $err = $p.StandardError.ReadToEnd()
  $p.WaitForExit()
  if ($p.ExitCode -ne 0) { throw "FAIL($($p.ExitCode)): $Arguments`n$err$out" }
  return $out
}
function Esc-Json([string]$json) {
  return '"' + ($json -replace '\\','\\' -replace '"','\"') + '"'
}
function Set-Seq([string]$button, [string]$trigger, [string]$json) {
  $esc = Esc-Json $json
  Invoke-Axon "mapping set --instance $inst --profile `"$profile`" --button $button --trigger $trigger --sequence $esc" | Out-Null
}

Set-Seq voice click '[{"type":"shortcut","keys":["Win","H"],"enabled":true}]'
Set-Seq up click '[{"type":"wheel","direction":"up","enabled":true}]'
Set-Seq down click '[{"type":"wheel","direction":"down","enabled":true}]'
Set-Seq back click '[{"type":"key","key":"Esc","enabled":true}]'
Set-Seq home click '[{"type":"shortcut","keys":["Alt","Tab"],"enabled":true}]'
Set-Seq confirm click '[{"type":"key","key":"Enter","enabled":true}]'
Set-Seq confirm longPress '[{"type":"shortcut","keys":["Mod","Enter"],"enabled":true}]'
Set-Seq left click '[{"type":"shortcut","keys":["Mod","PageUp"],"enabled":true}]'
Set-Seq right click '[{"type":"shortcut","keys":["Mod","PageDown"],"enabled":true}]'
Set-Seq menu click '[{"type":"shortcut","keys":["Mod","P"],"enabled":true}]'
```

单条等价命令（确认长按提交）：

```text
axonkey-cli mapping set --instance 18e7d7532e470190-0 --profile "快意编程v1-Cursor" --button confirm --trigger longPress --sequence "[{\"type\":\"shortcut\",\"keys\":[\"Mod\",\"Enter\"],\"enabled\":true}]"
```

### 回读核对

```powershell
& $cli mapping list --instance 18e7d7532e470190-0 --profile "快意编程v1-Cursor" --json
# 期望含：confirm/click → Enter；confirm/longPress → Mod+Enter
```

## 检查

- [ ] 型号只用 `deviceId`，不写「设备规范」
- [ ] 文件名 `{产品}.axonkey-{device}`
- [ ] arn9：`voice.click` = Win+H；voice.longPress 空
- [ ] arn9：不写 SayAll 依赖
- [ ] 其它键与约定型号一致（当前=rc003）
- [ ] Cursor：`confirm.longPress` = Mod+Enter；已 `axonkey-cli` 写入并回读
- [ ] 全局：`home` 单击=Win+Tab；左/右=选窗；长按/双击=立刻上一/下一；已 cli 回读
- [ ] 企微：左/右=Ctrl+Up/Down；音量±=Ctrl+Shift+Tab / Ctrl+Tab；已 cli 回读
- [ ] 品类：xmBt29=数字键盘遥控器（当前）；通用设备后续
- [ ] xmBt29：digit0–9 / delete 已写入；CLI 用 `cmiotA15.*` / `xmBt29.digitN`
- [ ] 改键后已更新 `agents/sync/sync-log.md`

# AxonKey

命名模板：`axonkey-device-apps`  
落地文件：`{产品}.axonkey-{device}`（apps 在 json 内容）

| 文件 | 品类 | 型号 | 语音 | 本机状态 |
| --- | --- | --- | --- | --- |
| `快意编程v1.axonkey-xmBt29.json` | **数字键盘遥控器** | xmBt29 | Win+H + 数字 0–9 | **当前** |
| `快意编程v1.axonkey-arn9.json` | 通用设备 | arn9 | Win+H | 小米侧沿用 |
| `快意编程v1.axonkey-rc003.json` | 通用设备 | rc003 | 未适配 | 存档 |

说明：`xmBt29` 属数字键盘遥控器，不以「通用设备增强版」归类。通用设备方案后续单独演进。

| 字段 | 含义 |
| --- | --- |
| `device` / `deviceId` | 方案型号 |
| `format` | `axonkey-{device}` |
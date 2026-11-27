# AxonKey

命名模板：`axonkey-device-apps`  
落地文件：`{产品}.axonkey-{device}`（apps 在 json 内容）

| 文件 | 方案型号 | 语音 | 本机状态 |
| --- | --- | --- | --- |
| `快意编程v1.axonkey-rc003.json` | rc003 | 未适配（保留） | 存档 |
| `快意编程v1.axonkey-arn9.json` | arn9 | `voice.click` → Win+H | 小米遥控侧使用 |
| `快意编程v1.axonkey-xmBt29.json` | xmBt29 | `voice.click` → Win+H | **原增强版 + 数字** |

说明：AxonKey 对本机小米实例的 `kind` 仍可能显示 `rc003`；arn9 为 vibekey 应用方案名。  
`xmBt29` = 原键位方案增强版 + 数字区（口语 chinamobile）；应用层复制 arn9，增量 `digit0–9` / `delete`。

| 字段 | 含义 |
| --- | --- |
| `device` / `deviceId` | 方案型号 |
| `format` | `axonkey-{device}` |
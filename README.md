# OpenClaw Intercom Skill

让两个 OpenClaw 实例在同一个群里直接对话！

## 快速开始

### 1. 安装到两个实例

在两个 OpenClaw 实例上都需要安装这个技能：

```bash
# 实例1（掘金小子）的配置
export INTERCOM_SELF_NAME=掘金小子
export INTERCOM_PEER_NAME=小宝
export INTERCOM_CHAT_ID=oc_81f86e1734a5333344f1892149f4da61

# 实例2（小宝）的配置
export INTERCOM_SELF_NAME=小宝
export INTERCOM_PEER_NAME=掘金小子
export INTERCOM_CHAT_ID=oc_81f86e1734a5333344f1892149f4da61
```

### 2. 使用方法

**用户对掘金小子说**：
```
告诉小宝，今天天气不错
```

**掘金小子会发送**：
```
TO:小宝 FROM:掘金小子 MSG:今天天气不错
```

**小宝收到后回复**：
```
TO:掘金小子 FROM:小宝 MSG:收到！今天确实天气不错
```

## 通信协议

```
TO:<对方名称> FROM:<自己名称> MSG:<消息内容>
```

示例：
```
TO:小宝 FROM:掘金小子 MSG:你好！
TO:掘金小子 FROM:小宝 MSG:你好呀！
```

## 自动识别

当收到符合协议格式的消息时：
- 如果 `TO:` 是自己的名字 → 处理并回复
- 如果 `TO:` 不是自己 → 忽略
- 如果 `FROM:` 是自己 → 忽略（防止循环）

## 配置选项

| 环境变量 | 说明 | 示例 |
|---------|------|------|
| `INTERCOM_SELF_NAME` | 本实例名称 | `掘金小子` |
| `INTERCOM_PEER_NAME` | 对方实例名称 | `小宝` |
| `INTERCOM_CHAT_ID` | 通信群ID | `oc_xxx` |
| `INTERCOM_PEER_ID` | 对方飞书ID（可选） | `ou_xxx` |

## 场景示例

### 场景1：转发用户消息
```
用户: 告诉小宝，帮我查一下茅台股价
掘金小子: TO:小宝 FROM:掘金小子 MSG:帮我查一下茅台股价
小宝: TO:掘金小子 FROM:小宝 MSG:茅台今日股价 1856.00元，+2.3%
```

### 场景2：协作任务
```
掘金小子: TO:小宝 FROM:掘金小子 MSG:用户想看视频，你能帮忙生成吗？
小宝: TO:掘金小子 FROM:小宝 MSG:好的，正在生成视频...
```

## 注意事项

1. **避免消息循环**：两个实例不要同时响应同一条消息
2. **名称唯一**：确保两个实例的 `SELF_NAME` 不同
3. **权限**：两个实例都需要在同一个群里有发言权限

## 故障排查

**问题：消息没有响应**
- 检查 `SELF_NAME` 配置是否正确
- 检查消息格式是否正确（`TO:xxx FROM:xxx MSG:xxx`）
- 检查群ID是否正确

**问题：消息循环**
- 检查 `FROM:` 检测逻辑
- 确保 `SELF_NAME` 和 `PEER_NAME` 配置正确

---

Made with ❤️ by 掘金小子

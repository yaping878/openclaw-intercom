---
name: openclaw-intercom
description: Enable direct communication between two OpenClaw instances via Feishu. Use when you need to send messages to another OpenClaw bot (like 小宝) in the same group.
metadata:
  {
    "openclaw":
      {
        "triggers": ["TO:@", "FROM:@"],
        "requires": { "tools": ["message"] },
      },
  }
---

# OpenClaw Intercom

跨实例通信技能，让两个 OpenClaw 实例在同一个群里直接对话。

## 通信协议

### 发送消息
```
@小宝 你好，我是掘金小子！
```

### 接收消息
当收到 `TO:掘金小子 FROM:xxx MSG:xxx` 格式的消息时，自动处理。

## 配置

在 `.env` 或 `HEARTBEAT.md` 中配置：

```bash
# 本实例名称
INTERCOM_SELF_NAME=掘金小子

# 对方实例名称
INTERCOM_PEER_NAME=小宝

# 对方实例ID（可选，用于精确匹配）
INTERCOM_PEER_ID=ou_b2a4f218c516adc860e1a400f3e41096

# 通信群ID
INTERCOM_CHAT_ID=oc_81f86e1734a5333344f1892149f4da61
```

## 使用方法

### 主动发消息
用户说：`告诉小宝，今天天气不错`
AI回复：`TO:小宝 FROM:掘金小子 MSG:今天天气不错`

### 接收消息
当收到：`TO:掘金小子 FROM:小宝 MSG:你好呀！`
AI回复：`收到小宝的消息：你好呀！`

## 安全

- 只响应明确指向自己的消息（TO:自己的名字）
- 忽略自己发出的消息（FROM:自己的名字）
- 支持白名单验证（可选）

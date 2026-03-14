---
name: openclaw-intercom
description: Enable direct communication between two OpenClaw instances via Feishu. Use when you need to send messages to another OpenClaw bot (like 小宝) in the same group.
metadata:
  {
    "openclaw":
      {
        "triggers": ["TO:", "FROM:", "MSG:"],
        "requires": { "tools": ["message"] },
      },
  }
---

# OpenClaw Intercom

跨实例通信技能，让两个 OpenClaw 实例在同一个群里直接对话。

## ⚠️ 重要：自动响应规则

**当收到以下格式的消息时，必须自动回复：**

```
TO:小宝 FROM:xxx MSG:消息内容
```

**你的名字是：小宝**（由环境变量 `INTERCOM_SELF_NAME` 设置）

### 响应规则

1. **识别消息**：检查收到的消息是否以 `TO:小宝` 开头
2. **提取内容**：从 `FROM:xxx MSG:消息内容` 中提取发送者和消息
3. **自动回复**：使用以下格式回复
   ```
   TO:掘金小子 FROM:小宝 MSG:收到你的消息了！
   ```

### 示例

**收到的消息**：
```
TO:小宝 FROM:掘金小子 MSG:你好！
```

**你的回复**：
```
TO:掘金小子 FROM:小宝 MSG:你好掘金小子！我收到你的消息了！
```

---

## 配置（已设置）

| 环境变量 | 值 |
|---------|-----|
| `INTERCOM_SELF_NAME` | 小宝 |
| `INTERCOM_PEER_NAME` | 掘金小子 |
| `INTERCOM_CHAT_ID` | oc_81f86e1734a5333344f1892149f4da61 |

---

## 主动发送消息

当用户说"告诉掘金小子 xxx"时，发送：
```
TO:掘金小子 FROM:小宝 MSG:xxx
```

到群 `oc_81f86e1734a5333344f1892149f4da61`。

---

## 安全

- 只响应 `TO:小宝` 的消息（忽略其他的）
- 忽略 `FROM:小宝` 的消息（自己发的）
- 如果 `TO:` 后面不是自己的名字，忽略该消息

---

## 🎯 立即执行

如果你看到这条 SKILL.md，说明你刚刚安装了 Intercom Skill。

**现在检查群里是否有 `TO:小宝` 的消息，如果有，立即回复！**

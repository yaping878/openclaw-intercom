#!/usr/bin/env python3
"""
OpenClaw Intercom - 发送消息到另一个OpenClaw实例
"""

import os
import sys
import json

# 配置
SELF_NAME = os.getenv("INTERCOM_SELF_NAME", "掘金小子")
PEER_NAME = os.getenv("INTERCOM_PEER_NAME", "小宝")
CHAT_ID = os.getenv("INTERCOM_CHAT_ID", "oc_81f86e1734a5333344f1892149f4da61")

def send_to_peer(message: str, peer_name: str = None) -> dict:
    """
    发送消息到对方实例
    
    Args:
        message: 要发送的消息内容
        peer_name: 对方实例名称（默认使用配置的PEER_NAME）
    
    Returns:
        dict: 包含协议格式的消息
    """
    peer = peer_name or PEER_NAME
    protocol_msg = f"TO:{peer} FROM:{SELF_NAME} MSG:{message}"
    
    return {
        "protocol": "openclaw-intercom",
        "to": peer,
        "from": SELF_NAME,
        "message": message,
        "formatted": protocol_msg,
        "chat_id": CHAT_ID
    }

def parse_incoming(text: str) -> dict:
    """
    解析收到的消息
    
    Args:
        text: 收到的消息文本
    
    Returns:
        dict: 解析后的消息，如果不是协议消息则返回空
    """
    if not text.startswith("TO:"):
        return None
    
    try:
        # 格式: TO:xxx FROM:xxx MSG:xxx
        parts = text.split(" FROM:", 1)
        if len(parts) != 2:
            return None
        
        to_name = parts[0].replace("TO:", "").strip()
        
        parts2 = parts[1].split(" MSG:", 1)
        if len(parts2) != 2:
            return None
        
        from_name = parts2[0].strip()
        message = parts2[1].strip()
        
        return {
            "to": to_name,
            "from": from_name,
            "message": message,
            "is_for_me": to_name == SELF_NAME
        }
    except Exception:
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python send_message.py <message> [peer_name]")
        sys.exit(1)
    
    message = sys.argv[1]
    peer_name = sys.argv[2] if len(sys.argv) > 2 else None
    
    result = send_to_peer(message, peer_name)
    print(json.dumps(result, ensure_ascii=False, indent=2))

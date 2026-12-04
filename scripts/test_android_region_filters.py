#!/usr/bin/env python3
"""Android Mihomo 地区筛选回归测试。

测试常见节点命名的正向匹配、易误判名称的负向匹配，
并确认全部节点组可以动态收纳未识别的新地区节点。
"""
from pathlib import Path
import re
import yaml

CONFIG = Path("configs/android/mihomo_android_v0.1.yaml")

CASES = {
    "🇭🇰 香港": {
        "positive": ["香港 01", "Hong Kong Premium", "HK-01", "🇭🇰 香港"],
        "negative": ["Singapore 01", "Hokkaido JP", "每日签到"],
    },
    "🇹🇼 台湾": {
        "positive": ["台湾 01", "臺灣高速", "Taipei-02", "TW_01", "高雄节点"],
        "negative": ["每日签到", "台式线路", "Tokyo-01"],
    },
    "🇯🇵 日本": {
        "positive": ["日本东京", "Tokyo-01", "JP-02", "Osaka", "福岡"],
        "negative": ["每日签到", "Taipei-01", "Singapore 01"],
    },
    "🇸🇬 新加坡": {
        "positive": ["新加坡 01", "Singapore", "SG-01", "狮城"],
        "negative": ["Los Angeles", "Tokyo-01", "每日签到"],
    },
    "🇺🇸 美国": {
        "positive": ["美国西部", "美國東部", "Los Angeles", "US-01", "San Francisco"],
        "negative": ["Australia", "Russia", "Business Class", "AUS-01", "每日签到"],
    },
    "🇰🇷 韩国": {
        "positive": ["韩国首尔", "韓國高速", "Seoul-01", "KR-01", "Busan"],
        "negative": ["Tokyo-01", "KRYPTO", "每日签到"],
    },
}

def main():
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    groups = {group["name"]: group for group in config["proxy-groups"]}

    for name, cases in CASES.items():
        assert name in groups, f"缺少地区策略组：{name}"
        pattern = groups[name].get("filter")
        assert pattern, f"地区策略组缺少 filter：{name}"
        compiled = re.compile(pattern)
        for node in cases["positive"]:
            assert compiled.search(node), f"{name} 未匹配预期节点：{node}"
        for node in cases["negative"]:
            assert not compiled.search(node), f"{name} 误匹配节点：{node}"

    all_nodes = groups.get("全部节点")
    assert all_nodes, "缺少「全部节点」兜底组"
    assert all_nodes.get("use") == ["airport"], "「全部节点」必须动态引用 airport provider"
    assert "filter" not in all_nodes, "「全部节点」不应设置地区过滤器"
    assert "全部节点" in groups["节点选择"].get("proxies", []), "「节点选择」未包含「全部节点」"

    print(f"地区筛选回归测试通过：{len(CASES)} 个地区组；正向 {sum(len(v['positive']) for v in CASES.values())} 例；负向 {sum(len(v['negative']) for v in CASES.values())} 例。")
    print("全部节点兜底组检查通过：新节点无需逐个写入 YAML。")

if __name__ == "__main__":
    main()

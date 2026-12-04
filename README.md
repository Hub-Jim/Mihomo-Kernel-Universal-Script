# Mihomo Kernel Universal Script

> 当前阶段：优先制作、验证和维护可直接使用的 Mihomo YAML 配置。图形化工具暂不开发。

## 项目目标

- 面向 Android、Windows、macOS、Linux 等常见平台整理可用的 Mihomo 配置。
- 当前优先验证 Android。
- 配置文件与使用说明一并维护，尽量在单一主分支中完成开发。
- 订阅凭证由使用者在本地填写，不提交到 GitHub，也不通过聊天发送。

## 当前状态

- Android 配置：V0.1 初始草稿，已做 YAML 语法解析。
- Mihomo 内核配置校验：待完成。
- Android 客户端导入与实机测试：待完成。
- 跨平台配置：待 Android 版本稳定后规划。
- 图形化工具：暂缓，待完整 YAML 配置成熟后再评估。

## 目录

- `configs/android/mihomo_android_v0.1.yaml`：Android 初始配置草稿。

## 安全提示

请勿提交包含真实订阅 URL、访问令牌、密码或其他凭证的配置文件。请只在本地副本中替换 YAML 内的 `YOUR_SUBSCRIPTION_URL` 占位符。提交前务必检查差异，确认没有泄露凭证。

## Android 配置注意事项

- 订阅提供方地址必须返回 Mihomo/Clash 代理集合 YAML（包含 `proxies:` 列表）；Base64 订阅或完整客户端配置不保证能直接作为 `proxy-providers` 使用。
- Android TUN 已启用 `strict-route`，以支持 DNS 劫持并降低地址泄漏风险。若系统开启自定义私人 DNS，DNS 劫持可能无法按预期工作。
- “自动选择”组使用 `include-all-providers` 引入订阅节点，避免 URL 测速组仅检测静态 `proxies` 字段的问题。
- 音乐规则优先于一般视频规则，避免 YouTube Music 被前面的 YouTube 域名规则截获。

## 验证状态说明

“YAML 语法解析通过”不代表 Mihomo 内核校验通过，也不代表特定 Android 设备实测可用。所有验证状态会分别记录，不混为一谈。

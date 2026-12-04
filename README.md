# Mihomo 多平台配置计划

> **当前阶段：** 优先制作、验证和维护可直接使用的 Mihomo YAML 配置；图形化工具暂不开发。

## 项目目标

- 为 Android、Windows、macOS、Linux 等常见平台整理 Mihomo 配置。
- 当前优先推进 Android 版本。
- 配置文件与中文使用说明同步维护。
- 订阅地址、访问令牌等私密凭证由使用者仅在本地填写，不提交到 GitHub，也不要发送到聊天中。

## 当前进度

| 项目 | 状态 | 说明 |
|---|---|---|
| Android YAML V0.1 | 已建立 | 初始配置草稿已提交仓库 |
| YAML 基础语法解析 | 已验证 | 仅代表 YAML 格式可解析 |
| 配置结构静态检查 | 已验证 | 已检查策略组、规则目标和引用关系 |
| Mihomo 内核实际校验 | 已验证 | 2026-12-04 通过 GitHub Actions，使用 Mihomo v1.19.34 执行 `-t` 配置检查 |
| 机场订阅兼容性 | 待验证 | 已核实 Mihomo Provider 支持 YAML、URI 与 Base64 URI 节点列表；真实机场格式仍待确认 |
| 地区筛选回归测试 | 已建立 | 六个地区组已加入正向/负向样例，GitHub Actions 自动运行 |
| 新地区节点兜底 | 已建立 | 「全部节点」组动态引用整个机场 Provider，新节点无需逐个添加 |
| Android 客户端实测 | 待完成 | 当前没有完成真实设备导入和联网测试 |
| 其他平台 | 暂缓 | 暂不安排需要 macOS、Linux 或 Apple 设备的人工实测 |
| 图形化工具 | 暂缓 | 等配置体系稳定后再评估 |

## 目录结构

- `configs/android/mihomo_android_v0.1.yaml`：Android 初始配置。

## Android 配置说明

1. 将配置导入支持 Mihomo 的 Android 客户端。
2. 配置中的 `YOUR_SUBSCRIPTION_URL` 是占位符，必须在本地替换为适用的订阅地址；不要把替换后的文件上传或发送给他人。
3. Mihomo HTTP `proxy-providers` 支持 YAML 节点列表、URI 节点列表和 Base64 编码的 URI 节点列表；完整客户端配置不等同于节点列表，不能假定可直接用作 Provider。必要时可研究订阅转换器，但不要把私人订阅交给不可信的公共转换服务。
4. 六个地区策略组通过节点名称筛选，覆盖常见中文地区名、城市名、英文名称、旗帜和独立地区代码。筛选仍依赖机场节点命名，无法保证识别任意自定义命名。
5. 「全部节点」策略组不设置地区过滤，直接动态引用机场 Provider。机场更新后新增节点会自动出现，不需要逐个写入 YAML；尚未配置专属策略组的新地区节点也可从这里选择。
6. FlClash 已支持读取订阅响应头中的 `Subscription-Userinfo`，并展示已用/总流量、流量进度和到期时间。机场必须实际返回该响应头；若机场不提供，客户端无法凭空得知额度或到期日。
7. Android 的 VPN/TUN 通常由客户端应用申请权限并启动。系统自定义私人 DNS 可能影响 DNS 劫持行为。

## 可借鉴的成熟项目

- [SubConverter-Extended](https://github.com/Aethersailor/SubConverter-Extended)：订阅格式转换，并针对 Mihomo 提供 Proxy Provider 支持。可作为订阅兼容性研究对象；不要未经评估就把私人订阅提交给公共实例。
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)：成熟的规则碎片和策略模板，适合借鉴规则分类。
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)：自动构建和更新 geosite/geoip 等规则数据，适合减少手工维护分流规则的工作。
- [KaringX/karing-ruleset](https://github.com/KaringX/karing-ruleset)：整合多来源规则集的参考项目。

说明：规则集自动更新与节点地区识别是两件事。当前配置通过 Provider 动态获取节点，并通过地区筛选自动归类；「全部节点」作为未知地区兜底。若未来需要自动生成任意新地区的独立策略组，需要订阅转换器或额外生成逻辑支持。

## 安全注意事项

- 不要将真实订阅 URL、访问令牌、密码或其他凭证提交到 GitHub。
- 不要在聊天中粘贴订阅链接、令牌或包含凭证的配置。
- 修改配置时请在本地副本中操作；提交前检查 Git 差异，确认没有私密信息。

## 自动检查

仓库已配置 GitHub Actions 工作流：`.github/workflows/android-config-check.yml`。Android 配置相关文件变更时会自动执行 YAML 解析、策略组与规则引用检查、订阅占位符检查、六个地区筛选的正向/负向回归测试，以及 Mihomo 内核配置校验。也可在 GitHub Actions 页面手动触发。

[查看 Android 配置自动检查记录](https://github.com/Hub-Jim/Mihomo-Kernel-Universal-Script/actions/workflows/android-config-check.yml)

## 验证标准

不同验证层级必须分开记录：

- **YAML 语法解析通过**：只能说明文件符合 YAML 语法。
- **结构静态检查通过**：说明策略组、规则目标等结构关系符合检查脚本的预期。
- **Mihomo 内核校验通过**：需要由 Mihomo 内核实际加载并检查配置。
- **客户端实测通过**：需要在目标客户端导入配置，并验证连接、DNS、规则和节点选择等行为。

前一层通过不代表后一层自动通过。未实际执行的测试不得标记为已验证。

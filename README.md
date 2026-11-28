# tv

电视直播源，分两套：**电信网** 与 **移动网**。两套都按 `频道名,地址` 的 TXT 格式，M3U 同名。

## 目录

| 目录 | 适用网络 | 说明 |
|---|---|---|
| `dianxin/` | 中国电信家宽（江西实测） | 央视 17 个 + 卫视 43 + 卡通 16 + 电影 3，共 132 条，每条都有实测 |
| `yidong/` | 中国移动网络 / 移动 IPTV | 来自你给的原始 IPTV.txt，去重后每台最多 2 条，共 380 条 |

## 链接

- 电信 TXT：`https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/dianxin/tv.txt`
- 电信 M3U：`https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/dianxin/tv.m3u`
- 移动 TXT：`https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/yidong/tv.txt`
- 移动 M3U：`https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/yidong/tv.m3u`
- EPG：`https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/epg.xml`

镜像（jsdelivr 抽风时用，把 `https://cdn.jsdelivr.net/gh/X-Z-Y-xzy/tv@main` 换成下面之一）：
- `https://fastly.jsdelivr.net/gh/X-Z-Y-xzy/tv@main`
- `https://ghproxy.net/https://raw.githubusercontent.com/X-Z-Y-xzy/tv/main`
- `https://gh-proxy.com/https://raw.githubusercontent.com/X-Z-Y-xzy/tv/main`

## 用法

OK影视 / DIYP / 影视仓：直播源处填上面的 TXT 或 M3U；EPG 填 `epg.xml`。

## 说明

- 电信套只保留在江西电信家宽下实测能播的源，已剔除需要 IPTV 专网的地址。
- 移动套保留原始列表里各台的线路（多为 `*.chinamobile.com`、`39.134.x`、`2409:8087` 移动 IPTV 节点），在移动网络下使用。
- 江西都市等省内地面频道不在公网，两套里都没有。

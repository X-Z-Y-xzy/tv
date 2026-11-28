# tv

电视直播源，两套，文件名就是网络：

| 文件 | 用在哪 |
|---|---|
| `dianxin.txt` / `dianxin.m3u` | 电信（江西电信家宽实测可用） |
| `yidong.txt` / `yidong.m3u` | 移动（本地云平台，含江西当地频道） |
| `tvbox.json` | TVBox/OK影视 接口，直播里自动出「电信 / 移动」两组 |
| `epg.xml` | 备用节目单（官方 EPG 用 http://epg.cdn.loc.cc） |

## 填法

接口：`https://fastly.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/tvbox.json`
直播源：`https://fastly.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/dianxin.txt`（或 yidong.txt）
EPG：`http://epg.cdn.loc.cc`

镜像：`https://gcore.jsdelivr.net/gh/X-Z-Y-xzy/tv@main/` 或
`https://gh-proxy.com/https://raw.githubusercontent.com/X-Z-Y-xzy/tv/main/`

## 内容

- 电信：130 条 / 71 台 —— 央视 24（CCTV-1~17 全 + 5+ + CGTN + CCTV+）、卫视 42、卡通 16、电影 3、江西本地（江西卫视）
- 移动：226 条 / 11 组 —— 央视、纪实、卫视高清、江西当地（含江西都市）、购物、咪咕、少儿、电影、剧场、港澳台、其他

江西都市等省内地面频道只在运营商 IPTV 内网，公网 CDN 需要签名，暂未收录。

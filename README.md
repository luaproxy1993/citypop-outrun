# City Pop OutRun V3 · 海岸巡航

竖屏 9:16 的 16-bit OutRun 风格陪伴驾驶小游戏：伪 3D 海岸公路、WebGL2 体积云与光影、沿途 4 段风景轮换、4 个时段平滑渐变，并接入在线 City Pop 电台。车辆会自己一直往前开，不操作也能挂机听歌。

**在线试玩：https://luaproxy1993.github.io/citypop-outrun/**

手机竖屏打开效果最好。

![晴昼 · 泳池别墅段](docs/02-daylight-poolside-rich.png)
![暮色黄昏 · 椰林沙滩段](docs/03-twilight-beach-rich.png)

## 玩法操作

- **自动巡航**：默认 `AUTO CRUISE`，车辆沿弯道自行前进。
- **左右操控**：按住屏幕下半区左右滑动即可变道；桌面可用 `←` / `→` 或 `A` / `D`。松手后会自然回到自动巡航。
- **切换时段**：点左上角的时段标签，可手动切换。
- **切换路段**：点右上角的路段标签，可手动切换。
- **电台**：首次点击屏幕或顶部电台条开始播放（浏览器要求用户手势后才能出声）；用 `‹` `›` 切台。

## 4 个路段

沿途风景会自动轮换，相邻路段之间用渐变缓冲带过渡，粉色高架入口有跨海拱门作为过场地标。

| 路段 | 英文名 | 沿途风景 |
| --- | --- | --- |
| 泳池别墅 | POOLSIDE VILLA | 海蓝泳池别墅、海景酒店、遮阳伞、三角梅与棕榈 |
| 椰林沙滩 | PALM BEACH BAY | 金色沙滩、救生塔、太阳伞、海面帆船、斜倚棕榈 |
| 粉色高架 | PASTEL CAUSEWAY | 粉白护栏、开阔海面、路灯，视野打开 |
| 都会花坛 | BAYSIDE PARK | 紫白 / 明黄 / 洋红花丛、棕榈大道、海滨酒店 |

## 4 个时段

晴昼 → 粉调午后 → 暮色黄昏 → 湾岸午夜，缓慢循环。天空、云层、地面与建筑调色随时间插值，夜间亮起大楼窗灯、路灯与车尾灯辉光。

## 电台清单

| 频率 | 电台 | 流地址 |
| --- | --- | --- |
| FM 88.4 | JAPAN CITY POP（默认） | https://play.streamafrica.net/japancitypop |
| FM 89.2 | YUMI CITY POP | https://yumicoradio.net/stream |
| FM 90.1 | NIGHTWAVE PLAZA | https://radio.plaza.one/mp3 |
| FM 91.5 | CITY POPPERS | https://stream.zeno.fm/ricmeoweux2uv |
| FM 92.3 | ASIA DREAM FM | https://quincy.torontocast.com:2020/stream.mp3 |
| FM 80.8 | SYNTH DECK（内置 Web Audio 合成器兜底） | 离线 / 所有在线台都连不上时自动切换 |

在线电台是第三方公共流，可能随时下线；某个台连不上时会自动尝试下一个。

## 本地运行

`index.html` 是自包含单文件（19 组 WebP 资产已内嵌为 base64），直接双击用浏览器打开即可，不需要服务器。

如果想通过本地服务器访问：

```bash
python3 -m http.server 8080
# 然后打开 http://localhost:8080/
```

## 目录结构

```
index.html          最终可运行的单文件（GitHub Pages 直接托管）
src/template.html   游戏源码模板，含资产占位符
assets/*.webp       19 组透明底像素资产
build.py            把 assets 内嵌进模板，生成 index.html
docs/               实机截图
```

修改源码或资产后重新打包：

```bash
python3 build.py
```

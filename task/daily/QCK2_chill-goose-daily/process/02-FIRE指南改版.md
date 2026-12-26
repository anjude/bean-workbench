# FIRE 指南改版预览

对照 pages/fire/index.vue、knowledge.vue、article.vue、prompt.vue、data/fireGuide.ts 和后端 fire_service.go。沿用知识与提问独立、三篇阅读和四个场景。新版尝试直接展示文章、按场景补充问题，复用 journal/abai.svg。Easy 仅用示例。购买力口径参考[欧洲央行](https://data.ecb.europa.eu/methodology/what-are-interest-rates)。

Chrome 检查两版放大、阅读、下一篇、返回、示例填入和剪贴板全文一致，320 像素宽度检查列表溢出。待用户选版，未改业务仓。

## 已确认并完成本地开发

采用第二版布局，沿用首页 Easy 文案。知识在指南内直接列出，撤下多余的知识目录页。找 AI 参谋沿用第一版双栏卡，保留后端四个主题。正文用实际收支例子重写。系统提示词下方可补充个人情况，留空只复制系统内容，补充只在本页拼接。用户明确未填写时沿用 Easy 默认金额，后端标注数据来源。

前端 release、后端 dev。npm run type-check、npm run build:mp-weixin、go test ./internal/domain/fire/... 通过。对编译后的页面逻辑用模拟接口及剪贴板检查跳转、列表重试、空白和多行复制。微信端交互和真实服务联调未验，未部署。

## 三篇知识与提问页高度

按认识 FIRE、对照六个阶段、动手做计划重写 fireGuide.ts，保留原主题与键。对照 gk-header 的动态导航占位，prompt.vue 和 article.vue 移除固定扣减 100rpx 的内部滚动，使用页面自然滚动和底部安全区。Easy 原函数核对 320 万、480 万与 5.4 万算例。类型检查、微信构建、产物样式和模拟复制逻辑检查通过，真机键盘和底部滚动待验。

## 栏目滑动和参谋标题

沿用大转盘的 swiper 与导航高度处理，知识和找 AI 参谋支持点按及左右滑动，详情导航固定为找 AI 参谋，问题在正文顶部换行。类型检查和微信构建通过，模拟编译产物事件验证滑动、点击、失败重试、重复切换、标题和复制。真机手势待验。


## FIRE 小圈子二维码

- 在 `business-repo/uni-chill-goose/src/pages/fire/index.vue` 沿用现有 swiper 和页签结构增加小圈子；支持 `pages/fire/index?tab=circle` 直达、左右滑动及图片长按菜单，样式见 `src/styles/06-pages/_fire.scss`。
- 原图和使用版本均为 `../utools_1797789252948.png`，未裁剪；通过 live 图片上传接口获得 `https://mmbiz.qpic.cn/sz_mmbiz_png/ukEzL1MVZzKCVlZC3pDibUklFqnXFo6eKYQqvM6PVzezYVv6oTFIndDpZb0JeQPf2sxicFsOib7GEB7IFonMaq7SKtJwjAYEM1ibmzq3vibJibA7A/0?from=appmsg`。原上传工具凭证返回无图片数据，改用 `tools-backend-auth` 短时鉴权上传成功；HTTP 读取内容与原图 SHA-256 一致。
- 交互预览：`../plans/FIRE小圈子·交互预览.html`。`npm run type-check` 和 `npm run build:mp-weixin` 通过；微信开发者工具与真机长按识别、直达和图片域名访问待验收，未部署。

- 根据用户反馈，二维码下方提示调整为「长按识别二维码，加我时请备注 FIRE」，同步更新交互预览。

## 2026-12-22 右上角分享

对照 src/pages/tools/easy/index.vue 的两个分享钩子和品牌头像。指南按 tab 分享，文章与参谋按 key 分享，不带用户输入。新增页面默认由 scripts/default-page-share.mjs 在构建时补齐，保留已有自定义分享，排除工具网页。类型检查、微信构建和隔离新增页面构建通过，真机收发待验。

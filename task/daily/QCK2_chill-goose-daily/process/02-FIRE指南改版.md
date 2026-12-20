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

<!-- 横幅和身份文字分开，便于双语切换。 -->
<img src="./assets/header.svg" width="100%" alt="Hi, I’m ease2K">

<p align="center"><img src="./assets/identity-zh.svg" width="320" alt="AI 全栈开发者　·　曾是算法竞赛选手"></p>

<p align="center">📍 Wuhan & Tianjin, China</p>

<p align="center"><code>@ease2K</code> · eAs1nGG-_- · 华中农业大学</p>

<p align="center"><a href="mailto:eas1ng@outlook.com">Mail</a>　·　<a href="https://ease2k.github.io/zh.html">个人主页</a>　·　<a href="https://eas1ng-ease2k.cn/">个人博客</a>　·　<a href="https://github.com/ease2K?tab=repositories">项目</a>　·　<a href="./README.md">English</a> / <b>简体中文</b></p>

## 👋 关于我

- 🎓 我是华中农业大学计算机科学与技术专业学生，专注于 AI 全栈开发。
- 🛠️ 我使用 Spring Boot 和 MyBatis 开发后端服务，使用 React、Vue 和 TypeScript 构建前端界面。
- 🧠 我熟练使用 Codex 等 AI 辅助开发工具进行需求分析、方案比较、问题排查和测试编写。
- 🏆 我曾使用 C++ 参加 ICPC 和 CCPC 竞赛，目前在个人博客中记录项目实践。

## 🚀 精选项目

### [ease2k-Life](https://github.com/ease2K/ease2k-Life-public)　`维护模式`

<p align="center"><a href="https://github.com/ease2K/ease2k-Life-public"><img src="./assets/project-life-zh.svg" width="100%" alt="ease2k-Life 项目摘要"></a></p>

多商户本地生活平台，整合探店点评、商家入驻与门店外卖配送，前端由五端 React 19 + Vite 8 应用组成（点评网站、点餐 H5、商家后台、平台后台、骑手端）。顾客用同一账号即可浏览笔记、领券核销、点餐查单与申请退款申诉。

> 已发布 `v1.0.0` 并转入维护模式，后续仅做缺陷修复、安全补丁与文档维护。

<details>
<summary><strong>技术实现与测试</strong></summary>

- **分步入驻与商户隔离**　商铺入驻审核与外卖开通审核分离；MySQL 视图将商家读写限定在本店，店长按岗位分配接单、配送、退款与到店券核销权限。
- **到店券秒杀与跨业务用券**　Redis Lua 脚本原子校验限购并预扣库存，Redis Streams 异步创建秒杀订单；到店券支持动态核销码、取消与退款，外卖满减券支持结算锁券、支付核销与取消返券。
- **本店骑手配送与库存回补**　店长配置员工配送区域与接单上限，骑手在独立骑手端上线接单、取餐与送达；取消或拒单时按实际预留量幂等回补库存，退款遭拒支持向平台申诉。
- **平台治理与经营分析**　平台后台负责入驻/外卖审核、内容举报治理、用户管理、跨店操作审计，以及支持区间对比和 CSV 导出的经营报表。
- **架构与测试**　点评与外卖在同一 Spring Boot 4.2（Java 21）进程中运行，各自管理本地事务并通过异步 Outbox 表与共享 Redis 协作；集成测试覆盖跨店隔离、到店券交易、并发库存与履约链路。

</details>

`Java` `Spring Boot` `MyBatis-Plus` `MySQL` `Redis` `Redisson` `WebSocket` `React` `TypeScript` `Vite`

[GitHub](https://github.com/ease2K/ease2k-Life-public) · [开发指南](https://github.com/ease2K/ease2k-Life-public/blob/main/GUIDE.md) · [项目介绍](https://eas1ng-ease2k.cn/entry/ease2k-life)

---

### [ease2k Blog](https://github.com/ease2K/ease2k-blog-springboot-public)

<p align="center"><a href="https://github.com/ease2K/ease2k-blog-springboot-public"><img src="./assets/project-blog-zh.svg" width="100%" alt="ease2k Blog 项目摘要"></a></p>

我把个人博客的后端从 Node.js 迁到 Spring Boot，保留了 React 前端。工作台支持 Markdown 草稿、图片管理和版本历史，读者可以切换中英文、全文搜索或订阅 RSS。

文章和历史版本存入 PostgreSQL。首页、详情页和搜索索引共用一份公开快照，文章转为私有后，新的搜索请求会使用新的缓存键。

`Java` `Spring Boot` `MyBatis` `PostgreSQL` `Redis` `Caffeine` `React` `TypeScript` `Nginx`

[GitHub](https://github.com/ease2K/ease2k-blog-springboot-public) · [在线访问](https://eas1ng-ease2k.cn/) · [项目介绍](https://eas1ng-ease2k.cn/entry/personal-blog) · [Node.js 旧版](https://github.com/ease2K/ease2k-blog-public)

---

<details>
<summary><strong>早期项目 · ease2k-Review 与 ease2k-Takeout</strong></summary>

### [ease2k-Review](https://github.com/ease2K/ease2k-Review-public)　`已停更`

城市探店与商铺点评系统。用 Redis GEO 查找附近商铺，用有序集合记录笔记点赞顺序，通过 Lua 和 Redisson 处理并发抢券。

> 独立版已停止常规维护，后续开发转至 ease2k-Life。

`Java` `Spring Boot` `MyBatis-Plus` `MySQL` `Redis` `Redisson` `React` `TypeScript`

[GitHub](https://github.com/ease2K/ease2k-Review-public) · [项目介绍](https://eas1ng-ease2k.cn/entry/ease2k-review)

---

### [ease2k-Takeout](https://github.com/ease2K/ease2k-Takeout-public)　`已停止功能更新`

单店外卖系统，包含商家后台、H5 顾客端和微信小程序。服务端核价并防止重复下单，商家实时接单、跟踪配送、查看经营报表。

> 单店版仅修复安全问题和严重缺陷，新功能转至 ease2k-Life。

`Java` `Spring Boot` `MyBatis` `MySQL` `Redis` `RabbitMQ` `Kafka` `WebSocket` `React` `Taro`

[GitHub](https://github.com/ease2K/ease2k-Takeout-public) · [项目介绍](https://eas1ng-ease2k.cn/entry/ease2k-sky-out)

</details>

## 🛠️ 技术栈

<table>
<tr>
<td><b>编程语言</b></td>
<td>
<img src="./assets/tech/java.svg" width="96" height="26" alt="Java">
<img src="./assets/tech/cplusplus.svg" width="96" height="26" alt="C++">
<img src="./assets/tech/typescript.svg" width="96" height="26" alt="TypeScript">
<img src="./assets/tech/javascript.svg" width="96" height="26" alt="JavaScript">
<img src="./assets/tech/python.svg" width="96" height="26" alt="Python">
<img src="./assets/tech/lua.svg" width="96" height="26" alt="Lua">
</td>
</tr>
<tr>
<td><b>后端开发</b></td>
<td>
<img src="./assets/tech/springboot.svg" width="96" height="26" alt="Spring Boot">
<img src="./assets/tech/spring.svg" width="96" height="26" alt="Spring MVC">
<img src="./assets/tech/mybatis.svg" width="96" height="26" alt="MyBatis">
<img src="./assets/tech/mybatis-plus.svg" width="96" height="26" alt="MyBatis-Plus">
<img src="./assets/tech/springsecurity.svg" width="96" height="26" alt="Spring Security">
</td>
</tr>
<tr>
<td><b>数据库与缓存</b></td>
<td>
<img src="./assets/tech/mysql.svg" width="96" height="26" alt="MySQL">
<img src="./assets/tech/postgresql.svg" width="96" height="26" alt="PostgreSQL">
<img src="./assets/tech/sqlite.svg" width="96" height="26" alt="SQLite">
<img src="./assets/tech/redis.svg" width="96" height="26" alt="Redis">
<img src="./assets/tech/redisson.svg" width="96" height="26" alt="Redisson">
<img src="./assets/tech/caffeine.svg" width="96" height="26" alt="Caffeine">
</td>
</tr>
<tr>
<td><b>消息与通信</b></td>
<td>
<img src="./assets/tech/rabbitmq.svg" width="96" height="26" alt="RabbitMQ">
<img src="./assets/tech/apachekafka.svg" width="96" height="26" alt="Apache Kafka">
<img src="./assets/tech/redisstreams.svg" width="96" height="26" alt="Redis Streams">
<img src="./assets/tech/websocket.svg" width="96" height="26" alt="WebSocket">
</td>
</tr>
<tr>
<td><b>前端开发</b></td>
<td>
<img src="./assets/tech/html.svg" width="96" height="26" alt="HTML">
<img src="./assets/tech/css.svg" width="96" height="26" alt="CSS">
<img src="./assets/tech/react.svg" width="96" height="26" alt="React">
<img src="./assets/tech/vuedotjs.svg" width="96" height="26" alt="Vue.js">
<img src="./assets/tech/vite.svg" width="96" height="26" alt="Vite">
<img src="./assets/tech/tailwindcss.svg" width="96" height="26" alt="Tailwind CSS">
</td>
</tr>
<tr>
<td><b>跨端开发</b></td>
<td>
<img src="./assets/tech/taro.svg" width="96" height="26" alt="Taro">
<img src="./assets/tech/uni-app.svg" width="96" height="26" alt="uni-app">
<img src="./assets/tech/wechat.svg" width="96" height="26" alt="微信小程序">
</td>
</tr>
<tr>
<td><b>部署与运维</b></td>
<td>
<img src="./assets/tech/linux.svg" width="96" height="26" alt="Linux">
<img src="./assets/tech/docker.svg" width="96" height="26" alt="Docker">
<img src="./assets/tech/nginx.svg" width="96" height="26" alt="Nginx">
<img src="./assets/tech/githubactions.svg" width="96" height="26" alt="GitHub Actions">
</td>
</tr>
</table>

## 🏆 算法竞赛

| 赛事 | 奖项 |
| --- | --- |
| 2026 年 CCPC 中国大学生程序设计竞赛全国邀请赛（秦皇岛） | 🥈 **银奖** |
| 2026 年辽宁省大学生程序设计竞赛暨 ICPC 国际大学生程序设计竞赛（辽宁省赛） | 🥉 **铜奖**<br>⚡ **最快解题奖** |

<details>
<summary>其他 5 项获奖记录与 4 次参赛经历</summary>

| 赛事 | 奖项 |
| --- | --- |
| 2026 年中国高校计算机大赛—团体程序设计天梯赛（湖北省“华山论剑”组） | 团队三等奖（华农二队） |
| 2026 年第九届牛客暑期多校训练营 | 三等奖 |
| 2026 年第九届牛客寒假算法基础集训营 | 二等奖 |
| 华中农业大学第十五届程序设计竞赛（2026） | 三等奖 |
| 华中农业大学第十五届程序设计竞赛新生赛（2025） | 二等奖 |

### 其他参赛经历

- 2026 年 ICPC 国际大学生程序设计竞赛全国邀请赛（沈阳） · **185th**
- 第 51 届 ICPC 国际大学生程序设计竞赛亚洲区域赛（西安） · **310th**
- 第 51 届 ICPC 国际大学生程序设计竞赛亚洲区域赛（沈阳） · **291st**
- 第 12 届 CCPC 中国大学生程序设计竞赛（厦门） · **187th**

</details>

## 📊 GitHub 贡献记录

<!-- GitHub Actions 每天更新图中的日期和计数，两种语言共用。 -->
<img src="./assets/weeks.svg" width="100%" alt="近 49 天的 GitHub 贡献记录">

<sub>每天更新，每柱代表 7 天，最右侧为最近 7 天 · <a href="https://github.com/ease2K#year-list-container">查看最新记录</a></sub>


<p align="center"><a href="https://eas1ng-ease2k.cn/">阅读我的博客</a>　🐈‍⬛</p>

<!-- 横幅和身份文字分开，便于双语切换。 -->
<img src="./assets/header.svg" width="100%" alt="Hi, I’m ease2K">

<p align="center"><img src="./assets/identity-en.svg" width="512" alt="AI Full-Stack Developer　·　Former Competitive Programmer"></p>

<p align="center">📍 Wuhan & Tianjin, China</p>

<p align="center"><code>@ease2K</code> · eAs1nGG-_- · Huazhong Agricultural University</p>

<p align="center"><a href="mailto:eas1ng@outlook.com">Mail</a>　·　<a href="https://ease2k.github.io/">Website</a>　·　<a href="https://eas1ng-ease2k.cn/">Blog</a>　·　<a href="https://github.com/ease2K?tab=repositories">Projects</a>　·　<b>English</b> / <a href="./README.zh-CN.md">简体中文</a></p>

## 👋 About me

- 🎓 I am a Computer Science and Technology student at HZAU, focused on AI full-stack development.
- 🛠️ I build backend services with Spring Boot and MyBatis, and web interfaces with React, Vue and TypeScript.
- 🧠 I am proficient in using Codex and other AI-assisted development tools to analyze requirements, compare implementation approaches, debug issues and write tests.
- 🏆 I used to compete in ICPC and CCPC contests with C++, and now document my project practices on my blog.

## 🚀 Featured projects

### [ease2k-Life](https://github.com/ease2K/ease2k-Life-public)　`Maintenance`

<p align="center"><a href="https://github.com/ease2K/ease2k-Life-public"><img src="./assets/project-life-en.svg" width="100%" alt="ease2k-Life project summary"></a></p>

A multi-store local commerce platform uniting reviews, merchant onboarding and store delivery across five React 19 + Vite 8 web apps (review site, mobile ordering, merchant console, platform console and rider app). Customers use one account to browse reviews, claim vouchers, order meals, track delivery and file refund appeals.

> `v1.0.0` is released and the project is now in maintenance mode (bug fixes, security patches and documentation maintenance only).

<details>
<summary><strong>Implementation and tests</strong></summary>

- **Two-stage onboarding & isolation**　Shop listing approval and delivery approval are separated. MySQL views scope each merchant to its own data, while store managers assign permissions for orders, delivery, refunds and in-store voucher redemption.
- **Vouchers & flash sales**　A Redis Lua script atomically checks per-customer limits and reserves stock, with Redis Streams processing flash-sale orders asynchronously. In-store vouchers support dynamic redemption codes, cancellation and refunds; delivery coupons lock at checkout, redeem on payment and return on eligible cancellations.
- **Store delivery & stock recovery**　Managers assign store riders with delivery areas and order limits; riders accept, pick up and complete orders in the standalone rider app. Canceled or rejected orders restore only reserved quantities idempotently, and customers can appeal rejected refunds to the platform.
- **Platform governance & analytics**　Platform admins review shop and delivery applications, moderate reported content, manage users and export period-over-period analytics.
- **Architecture and tests**　Review and Takeout run in one Spring Boot 4.2 (Java 21) process with separate local transactions, async outbox tables and shared Redis. Automated tests cover cross-store access, voucher trading, concurrent stock updates and fulfillment flows.

</details>

`Java` `Spring Boot` `MyBatis-Plus` `MySQL` `Redis` `Redisson` `WebSocket` `React` `TypeScript` `Vite`

[GitHub](https://github.com/ease2K/ease2k-Life-public) · [Developer guide](https://github.com/ease2K/ease2k-Life-public/blob/main/GUIDE.md) · [Project notes](https://eas1ng-ease2k.cn/entry/ease2k-life)

---

### [ease2k Blog](https://github.com/ease2K/ease2k-blog-springboot-public)

<p align="center"><a href="https://github.com/ease2K/ease2k-blog-springboot-public"><img src="./assets/project-blog-en.svg" width="100%" alt="ease2k Blog project summary"></a></p>

I migrated my blog from Node.js to Spring Boot and kept the React frontend. The editor supports Markdown drafts, images and revision history. Readers can switch languages, search full text and subscribe via RSS.

PostgreSQL stores posts and revisions. The homepage, article pages and search index share a public snapshot. Making a post private changes the cache keys used for search.

`Java` `Spring Boot` `MyBatis` `PostgreSQL` `Redis` `Caffeine` `React` `TypeScript` `Nginx`

[GitHub](https://github.com/ease2K/ease2k-blog-springboot-public) · [Live site](https://eas1ng-ease2k.cn/) · [Project notes](https://eas1ng-ease2k.cn/entry/personal-blog) · [Node.js version](https://github.com/ease2K/ease2k-blog-public)

---

<details>
<summary><strong>Earlier projects · ease2k-Review and ease2k-Takeout</strong></summary>

### [ease2k-Review](https://github.com/ease2K/ease2k-Review-public)　`Discontinued`

A local review app that uses Redis GEO for nearby shops, sorted sets for likes, and Lua and Redisson to handle concurrent voucher claims.

> Regular maintenance has ended. Development continues in ease2k-Life.

`Java` `Spring Boot` `MyBatis-Plus` `MySQL` `Redis` `Redisson` `React` `TypeScript`

[GitHub](https://github.com/ease2K/ease2k-Review-public) · [Project notes](https://eas1ng-ease2k.cn/entry/ease2k-review)

---

### [ease2k-Takeout](https://github.com/ease2K/ease2k-Takeout-public)　`Maintenance only`

A single-store ordering system for mobile web and WeChat. The server verifies prices and prevents duplicate orders. Merchants receive live alerts, manage deliveries and view sales reports.

> Only security and critical fixes continue here. New features go to ease2k-Life.

`Java` `Spring Boot` `MyBatis` `MySQL` `Redis` `RabbitMQ` `Kafka` `WebSocket` `React` `Taro`

[GitHub](https://github.com/ease2K/ease2k-Takeout-public) · [Project notes](https://eas1ng-ease2k.cn/entry/ease2k-sky-out)

</details>

## 🛠️ Tech stack

<table>
<tr>
<td><b>Languages</b></td>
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
<td><b>Backend</b></td>
<td>
<img src="./assets/tech/springboot.svg" width="96" height="26" alt="Spring Boot">
<img src="./assets/tech/spring.svg" width="96" height="26" alt="Spring MVC">
<img src="./assets/tech/mybatis.svg" width="96" height="26" alt="MyBatis">
<img src="./assets/tech/mybatis-plus.svg" width="96" height="26" alt="MyBatis-Plus">
<img src="./assets/tech/springsecurity.svg" width="96" height="26" alt="Spring Security">
</td>
</tr>
<tr>
<td><b>Data &amp; caching</b></td>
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
<td><b>Messaging</b></td>
<td>
<img src="./assets/tech/rabbitmq.svg" width="96" height="26" alt="RabbitMQ">
<img src="./assets/tech/apachekafka.svg" width="96" height="26" alt="Apache Kafka">
<img src="./assets/tech/redisstreams.svg" width="96" height="26" alt="Redis Streams">
<img src="./assets/tech/websocket.svg" width="96" height="26" alt="WebSocket">
</td>
</tr>
<tr>
<td><b>Frontend</b></td>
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
<td><b>Cross-platform</b></td>
<td>
<img src="./assets/tech/taro.svg" width="96" height="26" alt="Taro">
<img src="./assets/tech/uni-app.svg" width="96" height="26" alt="uni-app">
<img src="./assets/tech/wechat.svg" width="96" height="26" alt="WeChat Mini Programs">
</td>
</tr>
<tr>
<td><b>Deployment &amp; operations</b></td>
<td>
<img src="./assets/tech/linux.svg" width="96" height="26" alt="Linux">
<img src="./assets/tech/docker.svg" width="96" height="26" alt="Docker">
<img src="./assets/tech/nginx.svg" width="96" height="26" alt="Nginx">
<img src="./assets/tech/githubactions.svg" width="96" height="26" alt="GitHub Actions">
</td>
</tr>
</table>

## 🏆 Competitive programming

| Competition | Award |
| --- | --- |
| 2026 China Collegiate Programming Contest (CCPC) National Invitational (Qinhuangdao) | 🥈 **Silver Medal** |
| 2026 ICPC China Liaoning Provincial Programming Contest | 🥉 **Bronze Medal**<br>⚡ **Fastest Solve Award** |

<details>
<summary>5 more awards and 4 other contests</summary>

| Contest | Award |
| --- | --- |
| 2026 China Collegiate Computing Contest: Group Programming Ladder Tournament (Hubei, Huashan Lunjian Division) | Third Prize, Team Award (HZAU Team 2) |
| 2026 9th Nowcoder Summer Multi-School Training Camp | Third Prize |
| 2026 9th Nowcoder Winter Algorithm Foundation Training Camp | Second Prize |
| 15th Huazhong Agricultural University Programming Contest (2026) | Third Prize |
| 15th Huazhong Agricultural University Programming Contest, Freshman Division (2025) | Second Prize |

### Other contests

- 2026 ICPC China Shenyang National Invitational Programming Contest · **185th**
- 51st ICPC Asia Regional Contest (Xi'an) · **310th**
- 51st ICPC Asia Regional Contest (Shenyang) · **291st**
- 12th China Collegiate Programming Contest (CCPC), Xiamen Site · **187th**

</details>

## 📊 GitHub activity

<!-- GitHub Actions 每天更新图中的日期和计数，两种语言共用。 -->
<img src="./assets/weeks.svg" width="100%" alt="GitHub contributions over 49 days">

<sub>Updated daily. Each bar covers 7 days, newest on the right · <a href="https://github.com/ease2K#year-list-container">Live activity</a></sub>


<p align="center"><a href="https://eas1ng-ease2k.cn/">Read my blog</a>　🐈‍⬛</p>

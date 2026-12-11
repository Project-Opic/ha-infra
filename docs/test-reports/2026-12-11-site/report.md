# ha-infra 文档站浏览器自动化测试报告

**测试时间**：2026-12-11 13:40:24
**测试地址**：https://project-opic.github.io/ha-infra
**测试工具**：Playwright 驱动 Chromium（headless_shell），逐步截图
**用例总数**：17  **通过**：17  **失败**：0  **通过率**：100.0%

## 用例明细

### TC-01 根入口首页加载

- **状态**：PASS
- **预期**：根入口 200，标题含 OPIC HA Infra，四个板块卡片可见
- **实际**：OPIC HA Infra

1. 打开根入口并等待首页渲染（HTTP 200）  ![打开根入口并等待首页渲染](screenshots/TC-01/S01.png)

### TC-02 默认语言 /zh/ 跳转

- **状态**：PASS
- **预期**：/zh/ 最终落在 /ha-infra/，绝不进入 /ha-infra/ha-infra/
- **实际**：https://project-opic.github.io/ha-infra/

1. 访问 /zh/ 并等待重定向完成（最终 URL: https://project-opic.github.io/ha-infra/）  ![访问 /zh/ 并等待重定向完成](screenshots/TC-02/S01.png)

### TC-03 全站无双路径链接（负向断言）

- **状态**：PASS
- **预期**：首页与 docs 页所有 href/src 不含 /ha-infra/ha-infra/
- **实际**：checked links, bad=0

1. 链接检查汇总  ![链接检查汇总](screenshots/TC-03/S01.png)

### TC-04 首页板块卡片跳转

- **状态**：PASS
- **预期**：文档/设计/贡献/博客四个卡片均可点击到达对应索引页
- **实际**：见各步骤截图

1. 点击「文档」卡片进入 /docs/  ![点击「文档」卡片进入 /docs/](screenshots/TC-04/S01.png)
2. 点击「设计」卡片进入 /design/  ![点击「设计」卡片进入 /design/](screenshots/TC-04/S02.png)
3. 点击「贡献」卡片进入 /contribute/  ![点击「贡献」卡片进入 /contribute/](screenshots/TC-04/S03.png)
4. 点击「博客」卡片进入 /blog/  ![点击「博客」卡片进入 /blog/](screenshots/TC-04/S04.png)

### TC-05 参考手册页

- **状态**：PASS
- **预期**：包含 Playbook 矩阵与 21 个角色实现状态表
- **实际**：见各步骤截图

1. 打开参考手册页并整页截图  ![打开参考手册页并整页截图](screenshots/TC-05/S01.png)

### TC-06 设计 ADR（001~003）

- **状态**：PASS
- **预期**：三篇 ADR 均可访问且含「被否决的备选」
- **实际**：见各步骤截图

1. 打开 ADR-001  ![打开 ADR-001](screenshots/TC-06/S01.png)
2. 打开 ADR-002  ![打开 ADR-002](screenshots/TC-06/S02.png)
3. 打开 ADR-003  ![打开 ADR-003](screenshots/TC-06/S03.png)

### TC-07 贡献指南（SDD 工作流 + 工作记忆）

- **状态**：PASS
- **预期**：两页加载成功，Mermaid 流程图渲染为 SVG
- **实际**：见各步骤截图

1. 打开 SDD 工作流页  ![打开 SDD 工作流页](screenshots/TC-07/S01.png)
2. 打开工作记忆规范页  ![打开工作记忆规范页](screenshots/TC-07/S02.png)

### TC-08 博客文章

- **状态**：PASS
- **预期**：SDD 方法论与独立公告两篇文章可读
- **实际**：见各步骤截图

1. 打开博客 sdd  ![打开博客 sdd](screenshots/TC-08/S01.png)
2. 打开博客 migration  ![打开博客 migration](screenshots/TC-08/S02.png)

### TC-09 文档子页全量巡检（11 页）

- **状态**：PASS
- **预期**：11 个 docs 子页全部 200 且正文非空
- **实际**：见各步骤截图

1. 巡检文档页 /docs/overview/（HTTP 200）  ![巡检文档页 /docs/overview/](screenshots/TC-09/S01.png)
2. 巡检文档页 /docs/quickstart/（HTTP 200）  ![巡检文档页 /docs/quickstart/](screenshots/TC-09/S02.png)
3. 巡检文档页 /docs/reference/（HTTP 200）  ![巡检文档页 /docs/reference/](screenshots/TC-09/S03.png)
4. 巡检文档页 /docs/operations/（HTTP 200）  ![巡检文档页 /docs/operations/](screenshots/TC-09/S04.png)
5. 巡检文档页 /docs/failover/（HTTP 200）  ![巡检文档页 /docs/failover/](screenshots/TC-09/S05.png)
6. 巡检文档页 /docs/backup/（HTTP 200）  ![巡检文档页 /docs/backup/](screenshots/TC-09/S06.png)
7. 巡检文档页 /docs/certificates/（HTTP 200）  ![巡检文档页 /docs/certificates/](screenshots/TC-09/S07.png)
8. 巡检文档页 /docs/monitoring/（HTTP 200）  ![巡检文档页 /docs/monitoring/](screenshots/TC-09/S08.png)
9. 巡检文档页 /docs/troubleshooting/（HTTP 200）  ![巡检文档页 /docs/troubleshooting/](screenshots/TC-09/S09.png)
10. 巡检文档页 /docs/upgrade/（HTTP 200）  ![巡检文档页 /docs/upgrade/](screenshots/TC-09/S10.png)
11. 巡检文档页 /docs/faq/（HTTP 200）  ![巡检文档页 /docs/faq/](screenshots/TC-09/S11.png)

### TC-10 外观切换（预设/明暗）

- **状态**：PASS
- **预期**：切换 Slate 预设与暗色模式后，<html> 属性更新
- **实际**：见各步骤截图

1. 初始状态（Paper 浅色）  ![初始状态（Paper 浅色）](screenshots/TC-10/S01.png)
2. 切换为 Slate 暗色模式并关闭抽屉  ![切换为 Slate 暗色模式并关闭抽屉](screenshots/TC-10/S02.png)

### TC-11 离线全文搜索

- **状态**：PASS
- **预期**：输入「Patroni」能搜出架构/参考手册相关页面
- **实际**：见各步骤截图

1. 搜索「Patroni」并等待结果  ![搜索「Patroni」并等待结果](screenshots/TC-11/S01.png)

### TC-12 机读输出（llms.txt + .md）

- **状态**：PASS
- **预期**：llms.txt 含项目索引；文章 .md 可直接读取
- **实际**：见各步骤截图

1. 机读输出检查  ![机读输出检查](screenshots/TC-12/S01.png)

### TC-13 品牌 Logo 回根入口

- **状态**：PASS
- **预期**：子页点击 Logo 回到 /ha-infra/，无双路径
- **实际**：见各步骤截图

1. 从参考手册点击 Logo 回到根入口（最终 URL: https://project-opic.github.io/ha-infra/）  ![从参考手册点击 Logo 回到根入口](screenshots/TC-13/S01.png)

### TC-14 全用例 JS 异常审计

- **状态**：PASS
- **预期**：pageerror / console.error 数量为 0
- **实际**：JS_ERRORS=0

1. JS 异常审计  ![JS 异常审计](screenshots/TC-14/S01.png)

### TC-15 顶级栏目索引与无尾斜杠跳转

- **状态**：PASS
- **预期**：/docs/ /design/ /contribute/ /blog/ 与 /design 均 200
- **实际**：见各步骤截图

1. 打开栏目索引 /docs/（HTTP 200）  ![打开栏目索引 /docs/](screenshots/TC-15/S01.png)
2. 打开栏目索引 /design/（HTTP 200）  ![打开栏目索引 /design/](screenshots/TC-15/S02.png)
3. 打开栏目索引 /contribute/（HTTP 200）  ![打开栏目索引 /contribute/](screenshots/TC-15/S03.png)
4. 打开栏目索引 /blog/（HTTP 200）  ![打开栏目索引 /blog/](screenshots/TC-15/S04.png)
5. 无尾斜杠 /design 自动跳转（最终 URL: https://project-opic.github.io/ha-infra/design/）  ![无尾斜杠 /design 自动跳转](screenshots/TC-15/S05.png)

### TC-16 栏目卡片逐一点击

- **状态**：PASS
- **预期**：/docs/ /design/ /contribute/ /blog/ 全部卡片带尾斜杠且点击后到达正确页面
- **实际**：见各步骤截图

1. 点击 /docs/ 首张卡片「架构总览」（到达 https://project-opic.github.io/ha-infra/docs/overview/）  ![点击 /docs/ 首张卡片「架构总览」](screenshots/TC-16/S01.png)
2. 点击 /design/ 首张卡片「ADR-001」（到达 https://project-opic.github.io/ha-infra/design/adr-001/）  ![点击 /design/ 首张卡片「ADR-001」](screenshots/TC-16/S02.png)
3. 点击 /contribute/ 首张卡片「SDD 工作流」（到达 https://project-opic.github.io/ha-infra/contribute/sdd-workflow/）  ![点击 /contribute/ 首张卡片「SDD 工作流」](screenshots/TC-16/S03.png)
4. 点击 /blog/ 首张卡片「文档驱动开发：ha-infra 的工程约定」（到达 https://project-opic.github.io/ha-infra/blog/sdd/）  ![点击 /blog/ 首张卡片「文档驱动开发：ha-infra 的工程约定」](screenshots/TC-16/S04.png)
5. 栏目卡片点击汇总  ![栏目卡片点击汇总](screenshots/TC-16/S05.png)

### TC-17 全站站内链接巡检

- **状态**：PASS
- **预期**：首页及主要栏目页所有 /ha-infra/ 站内链接均返回 200
- **实际**：unique_links=35 bad=0

1. 全站站内链接巡检  ![全站站内链接巡检](screenshots/TC-17/S01.png)

<p align="center">
  <a href="https://alexalwayswithme.com/?lang=zh">
    <img src="./assets/aleX-Lockup-2560x1440.png" width="100%" alt="阳光下的办公桌，笔记本电脑、耳机和三个小伙伴围绕着 aleX 标识">
  </a>
</p>

<p align="center">
  <a href="https://alexalwayswithme.com/download?lang=zh"><strong>下载 aleX</strong></a> ·
  <a href="https://alexalwayswithme.com/?lang=zh#product-tour">体验交互演示</a> ·
  <a href="https://alexalwayswithme.com/help?lang=zh">使用帮助</a> ·
  <a href="./README.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/YichuanAlex/aleX/stargazers"><img src="https://img.shields.io/github/stars/YichuanAlex/aleX?style=flat&amp;label=Stars&amp;labelColor=25223B&amp;color=7844D5&amp;logo=github&amp;logoColor=white" alt="GitHub Star 数"></a>
  <a href="https://github.com/YichuanAlex/aleX/forks"><img src="https://img.shields.io/github/forks/YichuanAlex/aleX?style=flat&amp;label=Forks&amp;labelColor=25223B&amp;color=7140CE&amp;logo=github&amp;logoColor=white" alt="GitHub Fork 数"></a>
  <a href="https://github.com/YichuanAlex/aleX/graphs/contributors"><img src="https://img.shields.io/github/contributors/YichuanAlex/aleX?style=flat&amp;label=Contributors&amp;labelColor=25223B&amp;color=7844D5&amp;logo=github&amp;logoColor=white" alt="贡献者人数"></a>
  <a href="https://github.com/YichuanAlex/aleX/commits/main/"><img src="https://img.shields.io/github/last-commit/YichuanAlex/aleX?style=flat&amp;label=Last%20commit&amp;labelColor=25223B&amp;color=6941C6&amp;logo=github&amp;logoColor=white" alt="最近提交"></a>
</p>

# aleX

aleX 是一款适用于 macOS、Windows 和 Linux 的桌面应用，可以实时转写和翻译对话。你可以照常用腾讯会议、Zoom 或 Teams 开会，在旁边的 aleX 窗口看转写和译文。想确认刚才说了什么，直接提问，aleX 会结合本场对话和你选的资料回答。

「第一版的试用范围是怎么定的？」想不起是哪次会聊过这件事，可以在「对话检索」里直接问。点击回答里的引用编号，就能回到那段原话。

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=search&amp;lang=zh&amp;theme=light">
    <picture>
      <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/demo/search-zh-dark.png">
      <source media="(prefers-reduced-motion: reduce)" srcset="./assets/demo/search-zh-light.png">
      <source media="(prefers-color-scheme: dark)" srcset="./assets/demo/search-zh-dark.webp">
      <img src="./assets/demo/search-zh-light.webp" width="100%" alt="在历史对话中搜索试用范围，点开引用，核对原始发言。">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=search&amp;lang=zh&amp;theme=light"><strong>试用对话检索 ↗</strong></a> · Mac 版演示，使用示例对话
</p>

## 快速上手

[下载当前预览版](https://alexalwayswithme.com/download?lang=zh)。安装包已包含语音识别模型，下载页提供每个文件的 SHA-256 校验值。

| 系统 | 处理器 | 安装方式 |
| --- | --- | --- |
| macOS 13.3 及以上 | Apple 芯片、Intel | 打开 DMG，把 aleX 拖进「应用程序」，也可以用 PKG 安装。 |
| Windows 10 / 11 | x64、x86、ARM64 | 运行 EXE 或解压 ZIP，需安装 WebView2。 |
| Ubuntu 24.04 及以上或兼容的 Linux 发行版 | x64、ARM64 | 选择 DEB、RPM 或 TAR.GZ，需具备 GTK 3、WebKitGTK 4.1 和音频依赖库。 |

1. **启动 aleX 并登录。** 按提示授权。macOS 用户请在「系统设置 → 隐私与安全性」中允许辅助功能、屏幕录制和麦克风访问。
2. **选择套餐或接入自己的 API。** [7 天试用](https://alexalwayswithme.com/pricing?lang=zh)需绑定支付卡，面试和会议共用 150 分钟。试用到期后按所选月度套餐自动续费，可在首次扣款前在线取消。付费套餐包含全部五种模式。
3. **开一场会。** 选择「会议」，填写主题，选好自己的角色，把议程粘贴到「会议备注」里。按需选择翻译语言，点「开始会议」。一个人试用时，在电脑上播放一小段访谈录音，就能看到转写内容逐句出现。

<details>
<summary><strong>使用自己的模型 API</strong></summary>

支付卡验证通过后，试用期间、订阅期间和到期未续费时都可以使用自己的 API，用量由模型服务商计费。

打开「设置 → 自定义 API」，选择平台模板，填入 API Key 和文本模型 ID。要用截图提问，请再选一个支持图片输入的视觉模型。测试连接后，点「保存所有设置」。接口地址和模型名称可查阅[模型配置指南](https://alexalwayswithme.com/help/model-api?lang=zh)。

</details>

## 会议

> 还需要确认两个接口的依赖，周四可以一起过一遍。

这场上线讨论里，研发同事提议周四评审。两个接口分别由谁负责？评审前要准备哪些材料？aleX 把这两个还没说清的问题放在发言下方，方便你当场追问。

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=meeting&amp;lang=zh&amp;theme=light">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/screenshots/meeting-zh-dark.png">
      <img src="./assets/screenshots/meeting-zh-light.png" width="100%" alt="官网 Mac 版会议示例。左侧是发言和追问建议，右侧是草稿、资料和会议问答。">
    </picture>
  </a>
</p>

**开会时**，译文显示在每段发言下方。没听懂刚才那句话，可以点「解释最新发言」。想知道已经定了哪些事，可以在「会议问答」里直接问。中途休息时，点「暂停录音」，回来后点「继续录音」。

**结束会议后**，在回顾里查看决定、待办和未解决的问题。

**下周想核对原话时**，打开「设置 → 对话检索」，搜「周四」。要是只记得大意，就用「AI 帮我找」问问哪次会聊过接口评审。按日期或会话类型筛选后，点「打开原文与上下文」就能看到那段对话。

## 面试

> 这个项目里，你如何确定第一版的交付范围？

面试前，填好公司、岗位和职位描述，选中简历和项目复盘。遇到这个问题，aleX 建议先讲用户最需要完成的任务。接着就能用复盘里的具体经历，说明哪些依赖影响了交付范围，试用反馈又让团队改了什么。

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=interview&amp;lang=zh&amp;theme=light">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/screenshots/interview-zh-dark.png">
      <img src="./assets/screenshots/interview-zh-light.png" width="100%" alt="官网 Mac 版面试示例。左侧展示关于第一版交付范围的提问和回答提示，右侧可查看资料、记草稿或添加截图。">
    </picture>
  </a>
</p>

碰到编程题，可以把题干和测试用例分成几张截图一起发，再补一句「用 Python，额外空间保持常数级」。继续追问时，aleX 会参考本场选中的资料和最近几轮回答。

在「设置 → 常规 → 自定义回答指令」里，还可以写下自己的表达习惯，比如「先说我负责的部分，再讲一次取舍。只举一个例子」。

## 招聘访谈、销售与专注

| 模式 | 使用场景 | 会话结束后 |
| --- | --- | --- |
| **招聘访谈** | 根据岗位要求和候选人经历准备提纲，把观察笔记关联到候选人的具体发言。 | 面试记录和下一轮可追问的问题，关键判断可以回到原话核对。 |
| **销售** | 带上客户目标和产品资料，随手记下异议、承诺和后续安排。 | 跟进邮件草稿和可以直接粘贴到 CRM 的记录。 |
| **专注** | 设定任务目标和计时，记下进展、阻碍与决定。 | 任务回顾和下一步安排。 |

招聘访谈和销售文档都能导出为 Markdown。专注模式只用你填写的任务和进展，不采集屏幕或音频。

## 资料、同步与屏幕共享

- **选择本场资料**　进入设置，在「简历」和「本地知识库」中分别添加简历和项目文档，开始前选择这次要用的文件。临时想法可以写在本场的草稿区。
- **账户同步**　aleX 会在设备上加密资料、对话和偏好设置，再进行同步。换设备后登录同一账户即可恢复，也可以在[网页版账户](https://alexalwayswithme.com/account?lang=zh)里管理。
- **检索与模型请求**　关键词查找在本机完成。使用「AI 帮我找」时，当前模型服务会收到问题和相关片段。截图提问会发送你附上的图片。详见[隐私政策](https://alexalwayswithme.com/privacy?lang=zh)。
- **窗口操作**　用 **A−** 和 **A+** 调整字号。按 <kbd>⌘</kbd> + <kbd>4</kbd>（macOS）或 <kbd>Ctrl</kbd> + <kbd>4</kbd>（Windows、Linux）隐藏或显示窗口。
- **屏幕共享**　在支持的系统上，隐私显示功能会请求系统将 aleX 窗口排除在共享画面之外。共享前可在会议软件里预览对方看到的画面。

## Star 趋势与提交活动

<p align="center">
  <a href="https://www.star-history.com/?repos=YichuanAlex%2FaleX&amp;type=date&amp;legend=top-left">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/stars-zh-dark.svg">
      <img width="49%" src="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/stars-zh-light.svg" alt="近 30 天 Star 变化，点击查看交互图表。">
    </picture>
  </a>
  <a href="https://github.com/YichuanAlex/aleX/graphs/commit-activity">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/commits-zh-dark.svg">
      <img width="49%" src="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/commits-zh-light.svg" alt="近 30 天主分支每日提交，点击查看 GitHub 统计。">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://www.star-history.com/?repos=YichuanAlex%2FaleX&amp;type=date&amp;legend=top-left">查看 Star 历史 ↗</a> ·
  <a href="https://github.com/YichuanAlex/aleX/graphs/commit-activity">提交活动 ↗</a> ·
  <a href="https://github.com/YichuanAlex/aleX/graphs/contributors">贡献者 ↗</a>
</p>

图表按 UTC 日期每天更新。Star 曲线按当前收藏者的加星日期累计，提交图只统计 `main` 分支。

---

[帮助中心](https://alexalwayswithme.com/help?lang=zh) · [版本与价格](https://alexalwayswithme.com/pricing?lang=zh) · [联系 aleX 团队](mailto:alexalwayswithme@gmail.com)

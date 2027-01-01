# 做用户访谈的 Claude Code / Codex skills

[English](README.md) | 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero.zh-dark.svg">
  <img src="assets/readme/hero.zh-light.svg" alt="虚构访谈：做过的和只是说说的分开记，原文里没有的引文不保存，5 人中只有 2 人做过，所以想法不成立。">
</picture>

**interview-skills** 帮你问得不带诱导，提取一字不差的原话，弄清想法到底成不成立。

```text
/plugin marketplace add fujiezee/interview-skills
/plugin install interview-skills@interview-skills
```

然后说：*“帮我设计用户访谈”*，或者贴上访谈记录说 *“分析这份访谈”*。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-zh-dark.png">
  <img src="assets/loop-zh-light.png" alt="先写好什么算错，和真人聊，核对每句引文，再按人数判断。">
</picture>

用虚构的访谈试一遍：`python3 examples/demo.py`。

## Skills

| Skill | 可以让它做什么 |
|---|---|
| `interview-plan` | 定好什么结果说明你错了，写访谈问题，或检查你已有的问题 |
| `interview-recruit` | 确定该找谁，起草由你自己发送的一对一邀请，并记下谁不愿意，不再打扰 |
| `interview-notes` | 从一份记录里提取原话，分清哪些是做过的，哪些只是说说 |
| `interview-findings` | 汇总多场访谈，按人数统计，判断想法是否成立 |
| `interview-feedback` | 把 GitHub issue、评论或客服消息归成几类问题，按人数统计 |
| `interview-opinions` | 根据你收集的帖子，弄清大家到底怎么评价一个产品 |

## 引文怎么核对

AI 工具可能会编造引文。在这里，每句引文保存之前，都由程序和原文比对。改了字、拼接了两段话，或者不是受访者本人说的，都会被拒绝。书面反馈里引用别人的话，也不算作者本人说的。空格、大小写和引号样式的差别会忽略，保存的始终是原文。书面消息里特别短的引文必须是完整的一小句，免得从“不好用”里截出“好用”。

程序判断不了引文选得公不公平。它会附上这句话前后的完整回答，方便你自己看。

## 它不会做的事

扮演你的客户；美化引文；替你发消息或收集联系方式；把“5 人里有 4 人”说成“80% 的市场”；漏掉说“不”的人。

## 其他安装方式

Codex：

```bash
codex plugin marketplace add fujiezee/interview-skills
codex plugin add interview-skills@interview-skills
```

其他能读 `SKILL.md` 的 agent，可以装全部，也可以只装一个：

```bash
npx skills add fujiezee/interview-skills
npx skills add fujiezee/interview-skills --skill interview-notes
```

工具需要 Python 3.9 或更高版本，不用装别的包，也不联网。

## 隐私

访谈记录和引文保存在 `~/.interview-skills`（或 `$INTERVIEW_SKILLS_HOME`）。你提供的文字，所用的 AI agent 也会读到，所以要告诉受访者；`interview-plan` 起草的知情说明里会写明这一点。它不是法律意见。

有人要求退出时，`remove` 会删除对方的记录和引文，并标出用到这些内容的结论。你手里的原始文件和其他副本，它删不了。

有人拒绝邀请时，名字会被删除，只留一个指纹，防止再次添加同一个名字。书面反馈的作者只记作 `A1`、`A2`，邮箱地址会去掉，但消息正文里提到的名字不会自动去掉。

## 它知道什么，不知道什么

- 访谈记录里，每个人说的话前面要有名字。它不做录音转写。
- `interview-opinions` 不负责收集帖子。它会区分真正用过的人、客气话和推销，但这一步靠 agent 判断。
- 书面反馈支持 CSV 和 JSON。没有作者这一列时，只能数消息，不能数人。同一个人在两个地方留言，会算成两个人。
- 找人的建议是我们自己的做法，不是公开标准。
- 几场访谈只能说明这几个人做过什么，说明不了有多普遍。
- 这是新项目。工具本身测过，但检查 agent 是否照做的[用例](evals)用的是编写的访谈，92 个通过了 91 个；还没有用在真实的访谈上。

## 更多 skills

- [launch-skills](https://github.com/fujiezee/launch-skills)：判断产品适不适合在 Show HN 或 Product Hunt 首发，帮你做准备，再如实看结果。
- [x-skills](https://github.com/fujiezee/x-skills)：发 X（Twitter）之前先预测，再看真实数据，留下对你账号有效的做法。
- [reddit-skills](https://github.com/fujiezee/reddit-skills)：在 Reddit 发帖前先查社区规则，并从被删的帖子里学习。
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills)：把真实经历写成小红书笔记，再从自己的数据里学习。
- [appstore-skills](https://github.com/fujiezee/appstore-skills)：提交前对照苹果审核指南检查 App，被拒后写出引用准确的回复。
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme)：把项目真实的运行结果做成会动的 README 首图，并让别人搜得到它。

## 开发

```bash
python3 tools/sync.py                    # 改过 shared/ 之后运行
python3 -m unittest discover -s tests
python3 evals/run.py notes               # 还有 triggers、findings、feedback、opinions、questions、safety；会用你的 Claude 账号
python3 tools/render_images.py           # 重新画图，需要 Chrome
```

MIT 许可证。

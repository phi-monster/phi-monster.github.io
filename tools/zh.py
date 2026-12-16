"""Build the Chinese pages from the English ones: site/index.html -> site/zh/index.html,
site/bodydriver/index.html -> site/zh/bodydriver/index.html. Every replacement must match exactly once,
so a change to an English page that breaks a match stops the build instead of publishing a half-translated page.
Run from the repository root:  python3 tools/zh.py"""
import io, os

def build(src, dst, pairs, css):
    s = io.open(src, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            raise SystemExit(f'{src}: expected 1 match, found {n}: {old[:90]!r}')
        s = s.replace(old, new)
    s = s.replace('</style>', css + '</style>', 1)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    io.open(dst, 'w', encoding='utf-8').write(s)
    print('wrote', dst)

SERIF_ZH = '"Songti SC", "Noto Serif SC", "Source Han Serif SC", serif'

STORY_EN = ("Today’s robots have seen a billion pictures, and not one of them has ever taken a punch. "
            "We send them into combat and confrontation, because intelligence in the physical world is not taught; it is forced out. "
            "One day a robot will lose a fight it cares about, and something will well up in it that nobody ever wrote into its code.")
STORY_ZH = ("今天的机器人看过上亿张图片，却没有一台挨过一拳。"
            "我们把它们送进战斗与对抗，因为物理世界里的智能不是教会的，是被逼出来的。"
            "总有一天，会有一台机器人输掉一场它在乎的仗，身上涌出一点谁也没写进代码里的东西。")
LINE_ZH = '我们从战斗和对抗中研究物理 AI。'

build('site/index.html', 'site/zh/index.html', [
    ('<html lang="en">', '<html lang="zh-Hans">'),
    ('<title>Φ the monster</title>', '<title>戰怪獸研究 · Φ the monster</title>'),
    ('<meta name="description" content="We study physical AI through combat and confrontation.">', f'<meta name="description" content="{LINE_ZH}">'),
    ('<link rel="canonical" href="https://xn--7xa.monster/">', '<link rel="canonical" href="https://xn--7xa.monster/zh/">'),
    ('<meta property="og:title" content="Φ the monster">', '<meta property="og:title" content="戰怪獸研究">'),
    ('<meta property="og:description" content="We study physical AI through combat and confrontation.">', f'<meta property="og:description" content="{LINE_ZH}">'),
    ('<meta property="og:url" content="https://xn--7xa.monster/">', '<meta property="og:url" content="https://xn--7xa.monster/zh/">'),
    ('<meta property="og:image" content="https://xn--7xa.monster/og.jpg">', '<meta property="og:image" content="https://xn--7xa.monster/zh/og.jpg">'),
    ('<span>the monster</span>', '<span>戰怪獸研究</span>'),
    ('<a class="lang mono" href="zh/" lang="zh-Hans" hreflang="zh-Hans">中文</a>', '<a class="lang mono" href="../" lang="en" hreflang="en">EN</a>'),
    ('<h1>We study physical AI<br>through combat<br>and confrontation.</h1>', '<h1>我们从战斗和对抗中<br>研究物理 AI。</h1>'),
    (STORY_EN, STORY_ZH),
    ('<span class="mono k">Our first product</span><span class="pn">Body Driver<i>→</i></span>', '<span class="mono k">我们的第一个产品</span><span class="pn">Body Driver<i>→</i></span>'),
    # the referee's captions under the ring
    ("say(`${d.id} blocks`)", "say(`${d.id} 格挡`)"),
    ("say(`${a.id} rams ${d.id}`)", "say(`${a.id} 撞向 ${d.id}`)"),
    ("say(`${d.id} is struck`)", "say(`${d.id} 被击中`)"),
    ("say(`${d.id} loses a leg`)", "say(`${d.id} 断了一条腿`)"),
    ("say(`${d.id} loses its ${g.tool.type === 'shield' ? 'shield' : g.tool.type === 'lance' ? 'lance' : 'sword'}`)",
     "say(`${d.id} 丢了${g.tool.type === 'shield' ? '盾' : g.tool.type === 'lance' ? '长枪' : '剑'}`)"),
    ("say(`${d.id} is down · ${d.opp.id} wins`)", "say(`${d.id} 倒下 · ${d.opp.id} 胜`)"),
    ("say(`bout ${String(bout).padStart(2, '0')} · ${A.id} — ${B.id}`)", "say(`第 ${String(bout).padStart(2, '0')} 回合 · ${A.id} — ${B.id}`)"),
    ("say(`${m.id} is out of the ring · ${m.opp.id} wins`)", "say(`${m.id} 出界 · ${m.opp.id} 胜`)"),
    ("say(`${w.id} gives out · ${w.opp.id} wins`)", "say(`${w.id} 撑不住了 · ${w.opp.id} 胜`)"),
    ("say(`${c.id} steps in`)", "say(`${c.id} 上场`)"),
], f'  h1, .cry .story, .product .pn, .lockup {{ font-family: {SERIF_ZH}; }}\n'
   '  .cry .story { line-height: 1.95; letter-spacing: .04em; }\n  .product .k { letter-spacing: .3em; }\n')

build('site/bodydriver/index.html', 'site/zh/bodydriver/index.html', [
    ('<html lang="en">', '<html lang="zh-Hans">'),
    ('<title>Body Driver · Φ the monster</title>', '<title>Body Driver · 戰怪獸研究</title>'),
    ('<meta name="description" content="Body Driver. The robot driver for AI models. Any body. Any model. Any task.">',
     '<meta name="description" content="Body Driver：给大模型用的机器人通用驱动。Any body. Any model. Any task.">'),
    ('<link rel="canonical" href="https://xn--7xa.monster/bodydriver/">', '<link rel="canonical" href="https://xn--7xa.monster/zh/bodydriver/">'),
    ('<meta property="og:title" content="Body Driver · Φ the monster">', '<meta property="og:title" content="Body Driver · 戰怪獸研究">'),
    ('<meta property="og:description" content="Body Driver. The robot driver for AI models.">', '<meta property="og:description" content="Body Driver：给大模型用的机器人通用驱动。">'),
    ('<meta property="og:url" content="https://xn--7xa.monster/bodydriver/">', '<meta property="og:url" content="https://xn--7xa.monster/zh/bodydriver/">'),
    ('<meta property="og:image" content="https://xn--7xa.monster/bodydriver/og.jpg">', '<meta property="og:image" content="https://xn--7xa.monster/zh/bodydriver/og.jpg">'),
    ('<span>the monster</span>', '<span>戰怪獸研究</span>'),
    ('<div class="mono hr"><a href="https://x.com/gogogod_">Demos on X ↗</a><a href="../zh/bodydriver/" lang="zh-Hans" hreflang="zh-Hans">中文</a></div>',
     '<div class="mono hr"><a href="https://x.com/gogogod_">X 上的演示 ↗</a><a href="../../bodydriver/" lang="en" hreflang="en">EN</a></div>'),
    ('<p class="lead">The robot driver for AI models. A robot measures its own body, then any model can drive it. No robot data.</p>',
     '<p class="lead">给大模型用的机器人通用驱动。机器人先自己量出自己的身体，之后任何大模型都能开它。不用任何机器人数据。</p>'),
    ('placeholder="Email" autocomplete="email" aria-label="Email"', 'placeholder="邮箱" autocomplete="email" aria-label="邮箱"'),
    ('Notify me at launch <i>→</i>', '发布时通知我 <i>→</i>'),
    ("const MSG = { ok: \"You're on the list. We'll email you when Body Driver launches.\", err: 'Could not send. Please write to general@φ.monster', bad: \"That email address doesn't look right.\", count: n => n.toLocaleString('en-US') + ' on the list' };",
     "const MSG = { ok: '已登记。Body Driver 发布时，我们会发邮件给你。', err: '没有发出去，请写信到 general@φ.monster', bad: '这个邮箱地址好像不对。', count: n => n.toLocaleString('zh-CN') + ' 人已登记' };"),
    ('aria-label="Robot bodies"', 'aria-label="机器人身体"'),
    ("{ name: 'Humanoid',", "{ name: '人形',"),
    ("{ name: 'Quadruped',", "{ name: '四足',"),
    ("{ name: 'Drone',", "{ name: '无人机',"),
    ("{ name: 'Dual arm',", "{ name: '双臂',"),
    ("{ name: 'Arm',", "{ name: '机械臂',"),
    ("{ name: 'Yours',", "{ name: '你的',"),
    ("ui(0, 'unknown body');", "ui(0, '未知的身体');"),
    ("ui(0, `measuring ${body.name.toLowerCase()} · ${known}/${nB} links`);", "ui(0, `正在测量${body.name} · ${known}/${nB} 节`);"),
    ("ui(1, 'model attached');", "ui(1, '模型已接入');"),
    ("ui(2, 'on task');", "ui(2, '正在干活');"),
    ("label('ANY MODEL',", "label('任意模型',"),
    ("label(live ? 'YOUR CURSOR' : 'TARGET',", "label(live ? '你的光标' : '目标',"),
], f'  .lockup span {{ font-family: {SERIF_ZH}; }}\n  .lead {{ letter-spacing: .02em; }}\n')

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

STORY_EN = 'One day, a robot will lose a fight it cares about. <br>We want to see what it does next.'
STORY_ZH = '总有一天，一台机器人会输掉一场它在乎的仗。<br>我们想看看，它接下来会做什么。'
LINE_ZH = '当智能第一次拥有身体，它也第一次有了可以失去的东西。'

build('site/index.html', 'site/zh/index.html', [
    ('<html lang="en">', '<html lang="zh-Hans">'),
    ('<title>Φ the monster</title>', '<title>戰怪獸研究 · Φ the monster</title>'),
    ('<meta name="description" content="Give AI its first body. Give it something to lose.">', f'<meta name="description" content="{LINE_ZH}">'),
    ('<link rel="canonical" href="https://xn--7xa.monster/">', '<link rel="canonical" href="https://xn--7xa.monster/zh/">'),
    ('<meta property="og:title" content="Φ the monster">', '<meta property="og:title" content="戰怪獸研究">'),
    ('<meta property="og:description" content="Give AI its first body. Give it something to lose.">', f'<meta property="og:description" content="{LINE_ZH}">'),
    ('<meta property="og:url" content="https://xn--7xa.monster/">', '<meta property="og:url" content="https://xn--7xa.monster/zh/">'),
    ('<meta property="og:image" content="https://xn--7xa.monster/og.jpg">', '<meta property="og:image" content="https://xn--7xa.monster/zh/og.jpg">'),
    ('<span>the monster</span>', '<span>戰怪獸研究</span>'),
    ('<a class="lang mono" href="zh/" lang="zh-Hans" hreflang="zh-Hans">中文</a>', '<a class="lang mono" href="../" lang="en" hreflang="en">EN</a>'),
    ('<h1>Give AI its first body.<br>Give it something to lose.</h1>', '<h1>当智能第一次拥有身体，<br>它也第一次有了<br>可以失去的东西。</h1>'),
    (STORY_EN, STORY_ZH),
    ('<span class="mono k">A robot driver for AI models</span><span class="pn">Body Driver<i>→</i></span>', '<span class="mono k">给大模型用的机器人驱动</span><span class="pn">Body Driver<i>→</i></span>'),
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
   '  .cry .story { line-height: 1.95; letter-spacing: .04em; }\n  h1 { font-size: clamp(25px, 3.5vw, 58px); }\n  @media (max-width: 820px) { h1 { font-size: clamp(24px, 7.2vw, 40px); } }\n')

build('site/bodydriver/index.html', 'site/zh/bodydriver/index.html', [
    ('<html lang="en">', '<html lang="zh-Hans">'),
    ('<title>Body Driver · Φ the monster</title>', '<title>Body Driver · 戰怪獸研究</title>'),
    ('<meta name="description" content="Body Driver. A self-calibrating robot driver for AI models. The first dance is for itself.">',
     '<meta name="description" content="Body Driver，给大模型用的自标定机器人驱动。机器人的第一支舞，是跳给自己看的。">'),
    ('<link rel="canonical" href="https://xn--7xa.monster/bodydriver/">', '<link rel="canonical" href="https://xn--7xa.monster/zh/bodydriver/">'),
    ('<meta property="og:title" content="Body Driver · Φ the monster">', '<meta property="og:title" content="Body Driver · 戰怪獸研究">'),
    ('<meta property="og:description" content="Body Driver. A self-calibrating robot driver for AI models. The first dance is for itself.">',
     '<meta property="og:description" content="Body Driver，给大模型用的自标定机器人驱动。机器人的第一支舞，是跳给自己看的。">'),
    ('<meta property="og:url" content="https://xn--7xa.monster/bodydriver/">', '<meta property="og:url" content="https://xn--7xa.monster/zh/bodydriver/">'),
    ('<meta property="og:image" content="https://xn--7xa.monster/bodydriver/og.jpg">', '<meta property="og:image" content="https://xn--7xa.monster/zh/bodydriver/og.jpg">'),
    ('<span>the monster</span>', '<span>戰怪獸研究</span>'),
    ('<div class="mono hr"><a href="https://x.com/gogogod_">Demos on X ↗</a><a href="../zh/bodydriver/" lang="zh-Hans" hreflang="zh-Hans">中文</a></div>',
     '<div class="mono hr"><a href="https://x.com/gogogod_">X 上的演示 ↗</a><a href="../../bodydriver/" lang="en" hreflang="en">EN</a></div>'),
    ('<p class="definition">A self-calibrating robot driver for AI models.</p>', '<p class="definition">给大模型用的自标定机器人驱动。</p>'),
    ('<p class="lead">A robot moves to discover how its own body works. Body Driver turns what it measures into controls an AI model can use, without retraining the model for that robot.</p>', '<p class="lead">机器人通过运动认识自己的身体。Body Driver 把它量出来的身体变成大模型可以直接操控的接口，无需为这台机器人重新训练模型。</p>'),
    ('<p class="dance">The first dance is for itself.</p>', '<p class="dance">机器人的第一支舞，是跳给自己看的。</p>'),
    ('placeholder="Email" autocomplete="email" aria-label="Email"', 'placeholder="邮箱" autocomplete="email" aria-label="邮箱"'),
    ('Notify me at launch <i>→</i>', '发布时通知我 <i>→</i>'),
    ("const MSG = { ok: \"You're on the list. We'll email you when Body Driver launches.\", err: 'Could not send. Please write to general@φ.monster', bad: \"That email address doesn't look right.\", count: n => n.toLocaleString('en-US') + ' on the list' };",
     "const MSG = { ok: '已登记。Body Driver 发布时，我们会发邮件给你。', err: '没有发出去，请写信到 general@φ.monster', bad: '这个邮箱地址好像不对。', count: n => n.toLocaleString('zh-CN') + ' 人已登记' };"),
    ('aria-label="Robot bodies"', 'aria-label="机器人身体"'),
    ("{ name: 'Duck',", "{ name: '小鸭子',"),
    ("{ name: 'Humanoid',", "{ name: '人形',"),
    ("{ name: 'Quadruped',", "{ name: '四足',"),
    ("{ name: 'Drone',", "{ name: '无人机',"),
    ("{ name: 'Dual arm',", "{ name: '双臂',"),
    ("{ name: 'Arm',", "{ name: '机械臂',"),
    ("{ name: 'Yours',", "{ name: '你的',"),
    ("ui('unknown body');", "ui('未知的身体');"),
    ("measuring ${body.name.toLowerCase()}", "正在测量${body.name}"),
    ("ui('one body · two models');", "ui('一具身体 · 两个模型');"),
    ("ui('model attached');", "ui('模型已接入');"),
    ("ui('on task');", "ui('正在执行动作');"),
    ("socket('ANY MODEL',", "socket('任意模型',"),
    ("label(live ? 'YOUR CURSOR' : 'TARGET',", "label(live ? '你的光标' : '目标',"),
], f'  .lockup span, .definition, .dance {{ font-family: {SERIF_ZH}; }}\n  .lead {{ letter-spacing: .02em; }}\n  .dance {{ font-style: normal; font-size: clamp(16px, 1.4vw, 24px); }}\n')

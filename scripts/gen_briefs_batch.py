# -*- coding: utf-8 -*-
"""批量生成早晚报三件套（数据驱动）。补跑 12-05/12-06 全套 + 12-07 晚报。"""
import os, re, io

BASE = r"D:\WorkBuddy\Projects\VCPE每日咨询工作台\archive"

# 晚报七板块配色（本任务指定）
EVENING_COLORS = {
    "今日头条": "#304373", "VC/PE 与 IPO 投融资": "#d69e2e", "政策与监管": "#20BDA5",
    "特殊机会投资": "#9b2c5c", "汽车检测行业": "#276749", "二级市场收盘复盘": "#2c5282",
    "热点现象": "#4a5568",
}
# 早报六板块配色（prefs v7）
MORNING_COLORS = {
    "隔夜速览": "#304373", "今日大事件": "#20BDA5", "二级市场聚焦": "#2c5282",
    "VC/PE 与投融资": "#d69e2e", "特殊机会投资": "#9b2c5c", "汽车检测行业": "#276749",
}

def item(d):
    return d

def news_html(date, weekday, kind, lead, sections):
    colors = EVENING_COLORS if kind == "evening" else MORNING_COLORS
    title = "每日晚报" if kind == "evening" else "每日早报"
    out = io.StringIO()
    w = out.write
    w('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n')
    w('<meta name="viewport" content="width=device-width, initial-scale=1.0">\n')
    w(f'<title>{title} {date}</title>\n<style>\n')
    w(':root{--green:#20BDA5;--green-d:#138A76;--navy:#304373;--blue:#2c5282;--amber:#d69e2e;--plum:#9b2c5c;--forest:#276749;--gray:#4a5568;--line:#eceff2;}\n')
    w('*{box-sizing:border-box;}\n')
    w('body{margin:0;background:#f4f6f8;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;color:#1a1a1a;line-height:1.62;}\n')
    w('.wrap{max-width:800px;margin:0 auto;background:#fff;padding:18px 16px 44px;}\n')
    w('.hd{margin:6px 0 28px;}\n.hd .d{font-size:13px;color:#8896a8;margin-bottom:4px;}\n')
    w('.hd .ti{font-size:36px;font-weight:800;color:#111;letter-spacing:-0.5px;padding-bottom:8px;border-bottom:6px solid var(--green);display:inline-block;}\n')
    w('.hd .mo{background:#eafaf6;border-left:4px solid var(--green);padding:10px 12px;border-radius:0 8px 8px 0;font-size:14px;color:#1f3d36;margin-top:16px;}\n')
    w('.sec{margin:20px 0 6px;}\n.sec-h{display:inline-block;font-size:16px;font-weight:700;color:#fff;padding:9px 18px;border-radius:10px;margin:0 0 10px;}\n')
    w('.item{padding:12px 2px;border-bottom:1px solid var(--line);}\n')
    w('.item .t{font-weight:700;font-size:15.5px;color:#111;}\n')
    w('.item .s{font-size:12px;color:#9aa3ad;margin:4px 0 4px;}\n')
    w('.item .dd{font-size:14px;color:#37404a;}\n')
    w('.item a{color:var(--green-d);font-size:12px;text-decoration:none;border-bottom:1px dotted var(--green-d);margin-left:4px;}\n')
    w('.note{font-size:12.5px;color:#7a8492;background:#f7f9fb;padding:9px 11px;border-radius:6px;margin-top:7px;}\n')
    w('.ft{margin-top:28px;font-size:11.5px;color:#9aa3ad;text-align:center;border-top:1px solid #eee;padding-top:13px;}\n')
    w('.up{color:#d6453d;font-weight:700;} .down{color:#1b8a5a;font-weight:700;}\n')
    w('</style>\n</head>\n<body>\n<div class="wrap">\n')
    dparts = date.split("-")
    pretty = f"{dparts[0]}.{dparts[1]}.{dparts[2]} {weekday}"
    w(f'\n  <div class="hd">\n    <div class="d">{pretty}</div>\n    <div class="ti">{title}</div>\n')
    w(f'    <div class="mo">● {lead}</div>\n  </div>\n')
    for s in sections:
        w(f'\n  <!-- {s["title"]} -->\n  <div class="sec">\n')
        w(f'    <div class="sec-h" style="background:{colors[s["title"]]}">{s["title"]}</div>\n')
        for it in s["items"]:
            w('    <div class="item">\n')
            w(f'      <div class="t">{it["t"]}</div>\n')
            w(f'      <div class="s">{it["s"]}</div>\n')
            w(f'      <div class="dd">{it["d"]}')
            if it.get("l"):
                w(f'<a href="{it["l"]}" target="_blank">原文</a>')
            w('</div>\n    </div>\n')
        w('  </div>\n')
    w(f'\n  <div class="ft">{title}（训练期草稿）｜本简报基于公开信息整理，不构成投资建议。市场有风险，决策需独立。</div>\n</div>\n</body>\n</html>\n')
    return out.getvalue()

def wechat_html(date, weekday, kind, lead, sections):
    colors = EVENING_COLORS if kind == "evening" else MORNING_COLORS
    title = "每日晚报" if kind == "evening" else "每日早报"
    dparts = date.split("-")
    pretty = f"{dparts[0]}.{dparts[1]}.{dparts[2]} {weekday}"
    out = io.StringIO(); w = out.write
    w('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n')
    w(f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<title>{title} {date} 公众号版</title>\n</head>\n<body style="margin:0;padding:0;background:#ffffff;">\n')
    w('<div style="max-width:640px;margin:0 auto;padding:16px 14px 40px;font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Microsoft YaHei\',sans-serif;color:#1a1a1a;line-height:1.75;font-size:16px;">\n')
    w('<div style="margin-bottom:22px;">\n')
    w(f'<div style="font-size:13px;color:#8896a8;margin-bottom:6px;">{pretty}</div>\n')
    w(f'<div style="font-size:30px;font-weight:800;color:#111;letter-spacing:-0.5px;padding-bottom:8px;border-bottom:6px solid #20BDA5;display:inline-block;">{title}</div>\n')
    w(f'<div style="background:#eafaf6;border-left:4px solid #20BDA5;padding:12px 14px;border-radius:0 8px 8px 0;font-size:15px;color:#1f3d36;margin-top:18px;line-height:1.7;">{lead}</div>\n</div>\n')
    for s in sections:
        c = colors[s["title"]]
        w(f'<div style="margin:26px 0 12px;"><span style="display:inline-block;font-size:17px;font-weight:700;color:#fff;background:{c};padding:8px 18px;border-radius:10px;">{s["title"]}</span></div>\n')
        for it in s["items"]:
            w('<div style="padding:12px 0;border-bottom:1px solid #eceff2;">\n')
            w(f'<div style="font-weight:700;font-size:17px;color:#111;">{it["t"]}</div>\n')
            w(f'<div style="font-size:12px;color:#9aa3ad;margin:5px 0;">{it["s"]}</div>\n')
            w(f'<div style="font-size:16px;color:#37404a;">{it["d"]}')
            if it.get("m"):
                w(f'<br><b>含义：</b>{it["m"]}')
            w('</div>\n</div>\n')
    w('<div style="margin-top:26px;padding:12px 14px;background:#f7f9fb;border-radius:8px;font-size:13px;color:#7a8492;">本简报基于公开信息整理，不构成投资建议。市场有风险，决策需独立。</div>\n</div>\n</body>\n</html>\n')
    return out.getvalue()

def save(date, kind, content, ext):
    p = os.path.join(BASE, date)
    os.makedirs(p, exist_ok=True)
    fp = os.path.join(p, f"{ext}-{date}.{'md' if ext.startswith('xhs') else 'html'}")
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)
    print("WROTE", fp, len(content))

BAN = ["一级", "老板专项", "重点", "全球", "国内", "关注", "★"]
def scan(files):
    hits = []
    for fp in files:
        with open(fp, "r", encoding="utf-8") as f:
            txt = f.read()
        # 只扫描正文（去标签与链接）避免样式误报
        body = re.sub(r"<style.*?</style>", "", txt, flags=re.S)
        for b in BAN:
            if b in body:
                for m in re.finditer(re.escape(b), body):
                    ctx = body[max(0,m.start()-14):m.end()+14].replace("\n"," ")
                    hits.append((os.path.basename(fp), b, ctx))
    return hits

if __name__ == "__main__":
    import data_briefs_batch as D
    made = []
    for date, cfg in D.DATA.items():
        for kind in ["morning", "evening"]:
            blk = cfg.get(kind)
            if not blk: continue
            lead = blk["lead"]; secs = blk["sections"]
            save(date, kind, news_html(date, cfg["weekday"], kind, lead, secs), kind)
            made.append(os.path.join(BASE, date, f"{kind}-{date}.html"))
            save(date, kind, wechat_html(date, cfg["weekday"], kind, lead, secs), f"wechat-{kind}")
            made.append(os.path.join(BASE, date, f"wechat-{kind}-{date}.html"))
            xkey = f"xhs_{kind}"
            if blk.get("xhs"):
                save(date, kind, blk["xhs"], f"xhs-{kind}")
                made.append(os.path.join(BASE, date, f"xhs-{kind}-{date}.md"))
    print("\n==== 合规扫描 ====")
    h = scan(made)
    if not h:
        print("PASS：三件套无禁用词命中")
    else:
        for fn, b, ctx in h:
            print(f"[{fn}] 命中「{b}」: ...{ctx}...")
        print(f"共 {len(h)} 处")

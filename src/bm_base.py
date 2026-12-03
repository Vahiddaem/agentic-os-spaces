#!/usr/bin/env python3
"""Build interactive vertical mockups from the SalesMate interface.html template."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

SRC = Path("/workspace/salesmate/salesmate-design-system/assets/interface.html")
OUT = Path("/workspace/demo-door/landing/mockups")


def js_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def const_array(name: str, rows: list) -> str:
    lines = [f"const {name} = ["]
    for row in rows:
        inner = ",".join(js_str(x) if not isinstance(x, (int, float)) else str(x) for x in row)
        lines.append(f"    [{inner}],")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("  ];")
    return "\n  ".join(lines) if False else "\n".join(lines)


def const_list(name: str, items: list) -> str:
    return f"const {name}={json.dumps(items, ensure_ascii=False)};"


def replace_const(js: str, name: str, new_src: str) -> str:
    token = f"const {name} ="
    i = js.find(token)
    if i < 0:
        token = f"const {name}="
        i = js.find(token)
    if i < 0:
        raise SystemExit(f"missing const {name}")
    j = i + len(token)
    while j < len(js) and js[j] in " \n\t":
        j += 1
    opench = js[j]
    if opench not in "[{":
        # scalar / other
        k = js.find(";", j)
        return js[:i] + new_src + js[k + 1 :]
    closech = "]" if opench == "[" else "}"
    depth = 0
    k = j
    in_s = None
    esc = False
    while k < len(js):
        c = js[k]
        if in_s:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == in_s:
                in_s = None
        else:
            if c in ("'", '"', "`"):
                in_s = c
            elif c == opench:
                depth += 1
            elif c == closech:
                depth -= 1
                if depth == 0:
                    k += 1
                    if k < len(js) and js[k] == ";":
                        k += 1
                    src = new_src if new_src.rstrip().endswith(";") else new_src.rstrip() + ";"
                    return js[:i] + src + js[k:]
        k += 1
    raise SystemExit(f"unclosed const {name}")


def tools_js(tools: dict) -> str:
    lines = ["const tools = {"]
    for key, vals in tools.items():
        inner = ", ".join(js_str(v) for v in vals)
        lines.append(f"    {key}: [{inner}],")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("  };")
    return "\n".join(lines)


def helpers_js(rows: list) -> str:
    lines = ["const helpers = ["]
    for row in rows:
        inner = ",".join(js_str(x) for x in row)
        lines.append(f"    [{inner}],")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("  ];")
    return "\n".join(lines)


def cards_js(rows: list) -> str:
    lines = ["const cards = ["]
    for row in rows:
        inner = ",".join(js_str(x) for x in row)
        lines.append(f"    [{inner}],")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("  ];")
    return "\n".join(lines)


def steps_js(rows: list) -> str:
    lines = ["const steps = ["]
    for i, row in enumerate(rows):
        inner = ",".join(js_str(x) for x in row)
        comma = "," if i < len(rows) - 1 else ""
        # keep compact original grouping style
        lines.append(f"    [{inner}]{comma}")
    lines.append("  ];")
    return "\n".join(lines)


def swap_pairs(text: str, pairs: list[tuple[str, str, str, str]]) -> str:
    # Longer English first so "Tenders" wins over "Tender"
    pairs = sorted(pairs, key=lambda p: len(p[0]), reverse=True)
    for oe, ofa, ne, nfa in pairs:
        pattern = re.compile(
            r"\b(w|t|pick|localized)\(\s*(['\"])"
            + re.escape(oe)
            + r"\2\s*,\s*(['\"])"
            + re.escape(ofa)
            + r"\3\s*\)"
        )

        def repl(m, ne=ne, nfa=nfa):
            return f"{m.group(1)}({m.group(2)}{ne}{m.group(2)},{m.group(3)}{nfa}{m.group(3)})"

        text = pattern.sub(repl, text)
    return text


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"missing snippet for {label}: {old[:80]}")
    return text.replace(old, new, 1)


def fixtures_js(fx: dict) -> str:
    # Rebuild the fixture block from partSeeds through trends
    parts = ",\n    ".join(
        "{{id:{id}, name:[{n0},{n1}], family:{fam}, maker:{maker}, unit:{unit}, days:{days}, quality:{quality}, scope:{scope}}}".format(
            id=js_str(p["id"]),
            n0=js_str(p["name"][0]),
            n1=js_str(p["name"][1]),
            fam=js_str(p["family"]),
            maker=js_str(p["maker"]),
            unit=p["unit"],
            days=p["days"],
            quality=p["quality"],
            scope=js_str(p["scope"]),
        )
        for p in fx["partSeeds"]
    )
    fams = ", ".join(
        f"{js_str(k)}:[{js_str(v[0])},{js_str(v[1])}]" for k, v in fx["families"].items()
    )
    sample = fx["sample"]
    sample_js = (
        "{{id:{id}, company:{co}, title:[{t0},{t1}],text:[{x0},{x1}],service:{svc},file:{file}}}".format(
            id=js_str(sample["id"]),
            co=(('['+js_str(sample['company'][0])+','+js_str(sample['company'][1])+']') if isinstance(sample['company'], (list, tuple)) else js_str(sample['company'])),
            t0=js_str(sample["title"][0]),
            t1=js_str(sample["title"][1]),
            x0=js_str(sample["text"][0]),
            x1=js_str(sample["text"][1]),
            svc=js_str(sample["service"]),
            file=js_str(sample["file"]),
        )
    )
    opts = ",\n    ".join(
        "{{id:{id},name:[{n0},{n1}],price:{price},lines:{lines}}}".format(
            id=js_str(o["id"]),
            n0=js_str(o["name"][0]),
            n1=js_str(o["name"][1]),
            price=o["price"],
            lines=json.dumps(o["lines"]),
        )
        for o in fx["options"]
    )
    reqs = ",\n    ".join(
        "[{0},{1},{2},{3}]".format(*(js_str(x) for x in row)) for row in fx["requirements"]
    )
    checks = ",\n    ".join(
        "[{0},{1},{2},{3}]".format(*(js_str(x) for x in row)) for row in fx["checkSeeds"]
    )
    svcs = ", ".join(
        f"{js_str(k)}:[{js_str(v[0])},{js_str(v[1])}]" for k, v in fx["services"].items()
    )
    trends = ", ".join(
        f"{js_str(k)}:{json.dumps(v)}" for k, v in fx["trends"].items()
    )
    return "\n".join(
        [
            f"const partSeeds = [\n    {parts}\n  ];",
            f"  const families = {{{fams}}};",
            f"  const sample = {sample_js};",
            f"  const options = [\n    {opts}\n  ];",
            f"  const requirements = [\n    {reqs}\n  ];",
            f"  const checkSeeds = [\n    {checks}\n  ];",
            f"  const services = {{{svcs}}};",
            '  const tools = ["hpx","families","parts","tenders","lom","performance","requester"];',
            f"  const trends = {{{trends}}};",
        ]
    )


# --- Vertical configurations -------------------------------------------------

def shared_circle_roles(lead_en, lead_fa, lead_ins_en, lead_ins_fa, rec_en="Studio Secretary", rec_fa="دبیر استودیو"):
    return [
        ["catalog", lead_en, lead_fa, lead_ins_en, lead_ins_fa],
        ["workflow", "Facilitator", "تسهیل‌گر",
         "Show the steps in the current review and the information each step needs.",
         "مراحل بررسی و اطلاعات مورد نیاز هر مرحله را نشان بده."],
        ["quality", "Circle Rep", "نماینده حلقه",
         "Summarize a concern that needs another team’s input.",
         "موضوعی را که به نظر تیم دیگری نیاز دارد خلاصه کن."],
        ["records", rec_en, rec_fa,
         "Help organize the notes and supporting documents for the current request.",
         "به مرتب کردن یادداشت‌ها و مدارک مربوط به درخواست کمک کن."],
    ]


MARKETING = {
    "file": "marketing-branding.html",
    "title": "Marketing & Branding space · interactive mockup",
    "description": "Interactive mockup of a Marketing & Branding space. Invented sample records. Not a live product — the space is not built yet.",
    "short": "Marketing & Branding",
    "short_fa": "بازاریابی و برند",
    "workspace_label": ("Marketing & Branding · Back office", "بازاریابی و برند · فضای کار"),
    "workspace_title": ("Draft the campaign you can stand behind.", "کمپینی بنویسید که پشت آن بایستید."),
    "workspace_purpose": (
        "Mockup, not built yet. Invented sample records. Meet the brief, check the brand, and let a person approve anything that would go out.",
        "پیش‌نمایش؛ هنوز ساخته نشده. رکوردها ساختگی‌اند. بریف را پاسخ دهید، برند را بررسی کنید و انتشار را به تأیید یک انسان بگذارید.",
    ),
    "customer_title": "Brand desk",
    "dock": ("Marketing tools", "ابزارهای بازاریابی"),
    "process": ("Campaign review", "بررسی کمپین"),
    "helpers": [
        ["bid", "Brief Writer", "نویسندهٔ بریف",
         "Turn the briefing note into a first draft the user can edit.",
         "یادداشت بریف را به پیش‌نویس اول برای ویرایش کاربر تبدیل کن."],
        ["market", "Research Scout", "پژوهشگر",
         "Gather references from material already held in this preview, not from a live market survey.",
         "منابع را از مواد موجود در این پیش‌نمایش جمع کن، نه از پیمایش زندهٔ بازار."],
        ["sourcing", "Asset Librarian", "کتابدار دارایی‌ها",
         "Compare the listed assets using their specification and available estimate.",
         "دارایی‌های فهرست را با مشخصات و برآورد موجود مقایسه کن."],
        ["solutions", "Campaign Planner", "برنامه‌ریز کمپین",
         "Combine compatible assets and explain the trade-offs between campaign packages.",
         "دارایی‌های سازگار را ترکیب کن و تفاوت بسته‌های کمپین را توضیح بده."],
        ["margin", "Brand Guardian", "نگهبان برند",
         "Check the draft against the sample style notes and flag wording that needs a person to approve.",
         "پیش‌نویس را با یادداشت‌های سبک نمونه بسنج و عبارتی را که به تأیید انسان نیاز دارد مشخص کن."],
        ["sales", "Studio Lead", "راهبر فضا",
         "Help the user move from a brief to a clear, reviewable campaign package.",
         "به کاربر کمک کن تا از یک بریف به بستهٔ کمپین روشن و قابل بررسی برسد."],
        ["delivery", "Launch Steward", "هماهنگ‌کننده انتشار",
         "Prepare the checklist of details to confirm before anything is published.",
         "فهرست جزئیاتی را که پیش از انتشار باید تأیید شوند آماده کن."],
        ["coach", "Review Coach", "مربی بازبینی",
         "Summarize the alternatives and highlight the decision that needs a reviewer.",
         "گزینه‌ها را خلاصه کن و تصمیمی را که به بازبین نیاز دارد نشان بده."],
    ] + shared_circle_roles(
        "Channel Lead", "راهبر کانال",
        "Help the team choose which open brief to handle first.",
        "به تیم کمک کن تا اولویت بریف‌های باز را مشخص کند.",
    ),
    "shortNames": ["Brief Writer", "Research", "Assets", "Planner", "Brand", "Studio Lead", "Launch", "Coach", "Channel Lead", "Facilitator", "Rep Link", "Secretary"],
    "shortFa": ["نویسنده بریف", "پژوهش", "دارایی‌ها", "برنامه", "برند", "راهبر فضا", "انتشار", "مربی", "راهبر کانال", "تسهیل‌گر", "نماینده", "دبیر"],
    "tools": {
        "hpx": ["Pulse", "نبض", "market", "Campaign signals", "نشانه‌های کمپین"],
        "families": ["Channels", "کانال‌ها", "solutions", "Catalog", "کاتالوگ"],
        "parts": ["Assets", "دارایی‌ها", "sourcing", "Catalog", "کاتالوگ"],
        "tenders": ["Briefs", "بریف‌ها", "bid", "Campaign preparation", "آماده‌سازی کمپین"],
        "lom": ["Campaign builder", "سازنده کمپین", "solutions", "Campaign preparation", "آماده‌سازی کمپین"],
        "performance": ["Performance", "عملکرد", "margin", "Campaign operations", "عملیات کمپین"],
        "requester": ["Client view", "نمای سفارش‌دهنده", "sales", "Service catalog", "کاتالوگ خدمات"],
    },
    "cards": [
        ["tenders", "Northline Autumn launch", "پویش پاییزی نورث‌لاین",
         "A brand-kit refresh and autumn film, due within 18 days. Invented sample.",
         "نوسازی کیت برند و فیلم پاییزی، با مهلت هجده روز. نمونهٔ ساختگی."],
        ["lom", "Package comparison", "مقایسه بسته‌ها",
         "Adjust quantities and compare two campaign packages side by side.",
         "تعداد را تنظیم کنید و دو بستهٔ کمپین را کنار هم بسنجید."],
        ["performance", "Campaign performance", "عملکرد کمپین",
         "Read the sample delivery and margin indicators together.",
         "شاخص‌های نمونهٔ تحویل و حاشیه را کنار هم ببینید."],
        ["families", "Channels and platforms", "کانال‌ها و پلتفرم‌ها",
         "Explore the sample channels in the catalog.",
         "کانال‌های نمونهٔ کاتالوگ را مرور کنید."],
        ["parts", "Asset catalog", "کاتالوگ دارایی‌ها",
         "Filter the asset list and inspect a sample estimate.",
         "فهرست دارایی‌ها را فیلتر و یک برآورد نمونه را بررسی کنید."],
        ["hpx", "Campaign signals", "نشانه‌های کمپین",
         "Explore a sample index. This is invented data, not a market survey.",
         "یک شاخص نمونه را ببینید. این داده ساختگی است، نه پیمایش بازار."],
    ],
    "steps": [
        ["tenders", "Requirements", "نیازمندی‌ها"],
        ["parts", "Research", "پژوهش"],
        ["lom", "Configuration", "پیکربندی"],
        ["lom", "Review", "بازبینی"],
    ],
    "fixtures": {
        "partSeeds": [
            {"id": "BK1", "name": ["Autumn brand kit", "کیت برند پاییزی"], "family": "brand", "maker": "Northline Studio (sample)", "unit": 240, "days": 5, "quality": 94, "scope": "ours"},
            {"id": "BK2", "name": ["Compact brand kit", "کیت برند فشرده"], "family": "brand", "maker": "Vale Type (sample)", "unit": 180, "days": 8, "quality": 86, "scope": "global"},
            {"id": "FL1", "name": ["Hero film, 30 seconds", "فیلم اصلی، ۳۰ ثانیه"], "family": "film", "maker": "Northline Studio (sample)", "unit": 1200, "days": 14, "quality": 91, "scope": "ours"},
            {"id": "FL2", "name": ["Cut-down film, 15 seconds", "فیلم کوتاه، ۱۵ ثانیه"], "family": "film", "maker": "Harbour Edit (sample)", "unit": 420, "days": 21, "quality": 88, "scope": "global"},
            {"id": "SM1", "name": ["Social set, eight frames", "مجموعه شبکه، هشت قاب"], "family": "social", "maker": "Northline Studio (sample)", "unit": 160, "days": 6, "quality": 90, "scope": "ours"},
        ],
        "families": {"brand": ["Brand system", "سامانه برند"], "film": ["Campaign film", "فیلم کمپین"], "social": ["Social templates", "قالب شبکه‌های اجتماعی"]},
        "sample": {
            "id": "BR-204",
            "company": "Northline Goods (mockup)",
            "title": ["Northline Autumn launch", "پویش پاییزی نورث‌لاین"],
            "text": [
                "Refresh the shopfront brand kit and deliver one 30-second hero film plus a social set. Launch within 18 days. Invented brief for this mockup.",
                "کیت برند ویترین را نوسازی کنید و یک فیلم ۳۰ ثانیه‌ای به‌همراه مجموعه شبکه تحویل دهید. انتشار ظرف ۱۸ روز. بریف ساختگی برای این پیش‌نمایش.",
            ],
            "service": "campaign",
            "file": "Northline-autumn-brief.pdf",
        },
        "options": [
            {"id": "balanced", "name": ["Brand and film package", "بسته برند و فیلم"], "price": 1600, "lines": [["BK1", 1], ["FL1", 1], ["SM1", 1]]},
            {"id": "economy", "name": ["Compact alternative", "گزینه فشرده"], "price": 760, "lines": [["BK2", 1], ["FL2", 1], ["SM1", 1]]},
        ],
        "requirements": [
            ["Updated autumn brand kit", "کیت برند پاییزی به‌روز", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["One 30-second hero film", "یک فیلم اصلی ۳۰ ثانیه‌ای", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["Social set of eight frames", "مجموعه شبکه با هشت قاب", "Page 2, §1", "صفحهٔ ۲، بخش ۱"],
            ["Launch within 18 days", "انتشار ظرف ۱۸ روز", "Page 2, §3", "صفحهٔ ۲، بخش ۳"],
        ],
        "checkSeeds": [
            ["Scope", "دامنه", "One shopfront brand and one film", "یک برند ویترین و یک فیلم"],
            ["Quantities", "تعداد", "One kit, one hero film, one social set", "یک کیت، یک فیلم اصلی، یک مجموعه شبکه"],
            ["Channels", "کانال‌ها", "Shopfront, site and social posts", "ویترین، وبسایت و پست شبکه"],
            ["Film length", "مدت فیلم", "Thirty seconds for the hero film", "سی ثانیه برای فیلم اصلی"],
            ["Approval", "تأیید", "A person signs off before publish", "انسان پیش از انتشار تأیید می‌کند"],
            ["Launch", "انتشار", "18-day limit", "حداکثر ۱۸ روز"],
            ["Tone", "لحن", "Warm, plain language", "لحن گرم و ساده"],
            ["Alternatives", "جایگزین‌ها", "Equivalent assets accepted", "دارایی هم‌ارز پذیرفته می‌شود"],
            ["Evaluation", "ارزیابی", "Fit, quality and timing", "تناسب، کیفیت و زمان"],
            ["Acceptance", "پذیرش", "Confirm the review window with the client", "زمان بازبینی با سفارش‌دهنده مشخص شود"],
        ],
        "services": {
            "campaign": ["Campaign package", "بسته کمپین"],
            "assets": ["Assets and templates", "دارایی‌ها و قالب‌ها"],
            "brief": ["Brand brief", "بریف برند"],
        },
        "trends": {"brand": [100, 101, 98, 97, 99, 96, 94, 95, 92, 91, 93, 90], "film": [100, 100, 102, 104, 103, 101, 104, 106, 108, 107, 108, 110], "social": [100, 98, 98, 100, 101, 101, 103, 101, 100, 102, 100, 99]},
    },
    "metrics": (1, 1),
    "pairs": [
        ("HPX Radar", "رادار بازار", "Pulse", "نبض"),
        ("Product Families", "خانواده‌های محصول", "Channels", "کانال‌ها"),
        ("View related parts", "مشاهده قطعات مرتبط", "View related assets", "مشاهده دارایی‌های مرتبط"),
        ("View parts", "مشاهده قطعات", "View assets", "مشاهده دارایی‌ها"),
        ("All parts", "همه قطعات", "All assets", "همه دارایی‌ها"),
        ("Search parts", "جست‌وجوی قطعه", "Search assets", "جست‌وجوی دارایی"),
        ("No parts match these filters.", "قطعه‌ای با این فیلترها پیدا نشد.", "No assets match these filters.", "دارایی‌ای با این فیلترها پیدا نشد."),
        ("Add catalog parts to build this configuration.", "برای ساخت این پیکربندی قطعات را اضافه کنید.", "Add catalog assets to build this package.", "برای ساخت این بسته دارایی‌ها را اضافه کنید."),
        ("Parts Research", "پژوهش قطعات", "Asset research", "پژوهش دارایی‌ها"),
        ("Start parts research", "آغاز پژوهش قطعات", "Start asset research", "آغاز پژوهش دارایی‌ها"),
        ("This request is available for manual parts research. Its attachment has not been read.", "این درخواست برای پژوهش دستی قطعات آماده است. محتوای پیوست خوانده نشده است.", "This brief is available for manual asset research. Its attachment has not been read.", "این بریف برای پژوهش دستی دارایی‌ها آماده است. محتوای پیوست خوانده نشده است."),
        ("Parts cost", "هزینه قطعات", "Asset cost", "هزینه دارایی‌ها"),
        ("Matching parts, spares and compatible replacements.", "قطعات منطبق، لوازم یدکی و جایگزین‌های سازگار.", "Matching brand kits, films and compatible templates.", "کیت برند، فیلم و قالب‌های سازگار."),
        ("Research matching parts and compare an offer.", "قطعات سازگار را بررسی و پیشنهاد را مقایسه کنید.", "Research matching assets and compare a package.", "دارایی‌های سازگار را بررسی و یک بسته را مقایسه کنید."),
        ("Open the brief in the tender workspace.", "شرح نیاز را در میز مناقصه باز کنید.", "Open the brief in the campaign workspace.", "شرح نیاز را در میز کمپین باز کنید."),
        ("Keep this reference to find the request in Tenders.", "با این شناسه می‌توانید درخواست را در میز مناقصه پیدا کنید.", "Keep this reference to find the request in Briefs.", "با این شناسه می‌توانید درخواست را در میز بریف پیدا کنید."),
        ("View request in Tenders", "مشاهده درخواست در مناقصه‌ها", "View request in Briefs", "مشاهده درخواست در بریف‌ها"),
        ("Tender assessment", "ارزیابی مناقصه", "Brief assessment", "ارزیابی بریف"),
        ("Tender view", "نمای مناقصه", "Brief view", "نمای بریف"),
        ("Tenders", "مناقصه‌ها", "Briefs", "بریف‌ها"),
        ("Tender or RFQ", "مناقصه یا استعلام", "Brief or request", "بریف یا درخواست"),
        ("Tender", "مناقصه", "Brief", "بریف"),
        ("LOM Builder", "سازنده فهرست مواد", "Campaign builder", "سازنده کمپین"),
        ("Add to LOM", "افزودن به فهرست", "Add to package", "افزودن به بسته"),
        ("Open LOM Builder", "بازکردن سازنده فهرست", "Open campaign builder", "بازکردن سازنده کمپین"),
        ("Required switches", "سوئیچ‌های موردنیاز", "Required brand kit", "کیت برند موردنیاز"),
        ("Optical links", "لینک‌های نوری", "Campaign film", "فیلم کمپین"),
        ("Delivery limit", "مهلت تحویل", "Launch limit", "مهلت انتشار"),
        ("This configuration exceeds the 18-day delivery limit.", "این پیکربندی از مهلت تحویل ۱۸ روزه عبور می‌کند.", "This package exceeds the 18-day launch limit.", "این بسته از مهلت انتشار ۱۸ روزه عبور می‌کند."),
        ("This configuration meets the 18-day delivery limit.", "این پیکربندی در مهلت ۱۸ روزه تحویل می‌شود.", "This package meets the 18-day launch limit.", "این بسته در مهلت ۱۸ روزه منتشر می‌شود."),
        ("Manufacturer", "سازنده", "Studio", "استودیو"),
        ("All manufacturers", "همه سازندگان", "All studios", "همه استودیوها"),
        ("Platforms and families", "پلتفرم‌ها و خانواده‌ها", "Channels and families", "کانال‌ها و خانواده‌ها"),
        ("Family", "خانواده", "Channel", "کانال"),
        ("All families", "همه خانواده‌ها", "All channels", "همه کانال‌ها"),
        ("Part name", "نام قطعه", "Asset name", "نام دارایی"),
        ("Part number", "شماره قطعه", "Asset number", "شماره دارایی"),
        ("Save part", "ذخیره قطعه", "Save asset", "ذخیره دارایی"),
        ("Part removed.", "قطعه حذف شد.", "Asset removed.", "دارایی حذف شد."),
        ("Custom part saved.", "قطعه سفارشی ذخیره شد.", "Custom asset saved.", "دارایی سفارشی ذخیره شد."),
        ("Custom item", "قطعه سفارشی", "Custom asset", "دارایی سفارشی"),
        ("New custom item", "قطعه سفارشی جدید", "New custom asset", "دارایی سفارشی جدید"),
        ("Add part", "افزودن قطعه", "Add asset", "افزودن دارایی"),
        ("Candidate part", "قطعه پیشنهادی", "Candidate asset", "دارایی پیشنهادی"),
        ("Enter a unique part number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید.", "Enter a unique asset number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید."),
        ("Unit price · USD", "بهای واحد · دلار", "Estimate · USD (sample)", "برآورد · دلار (نمونه)"),
        ("Offer price · USD", "قیمت پیشنهاد · دلار", "Package price · USD (sample)", "قیمت بسته · دلار (نمونه)"),
        ("Price index", "شاخص قیمت", "Sample signal index", "شاخص نمونه نشانه"),
        ("Weekly price index", "شاخص هفتگی قیمت", "Weekly sample index", "شاخص هفتگی نمونه"),
        ("Week 1 = 100 · Sample quote basket", "هفته ۱ = ۱۰۰ · سبد نمونه قیمت‌ها", "Week 1 = 100 · Sample asset basket (invented)", "هفته ۱ = ۱۰۰ · سبد نمونه دارایی‌ها (ساختگی)"),
        ("Changes in parts prices over time.", "تغییر قیمت قطعات در طول زمان.", "Changes in the sample signal index over time.", "تغییر شاخص نمونه در طول زمان."),
        ("Quoted prices and lead times for catalog parts.", "قیمت پیشنهادی و زمان تأمین قطعات کاتالوگ.", "Sample estimates and lead times for catalog assets.", "برآورد نمونه و زمان تهیه دارایی‌های کاتالوگ."),
        ("Supplier quotes", "قیمت‌های پیشنهادی تأمین‌کنندگان", "Asset estimates", "برآورد دارایی‌ها"),
        ("Sample price index", "شاخص نمونهٔ قیمت", "Sample signal index", "شاخص نمونه نشانه"),
        ("Market", "بازار", "Pulse", "نبض"),
        ("Catalog", "کاتالوگ", "Catalog", "کاتالوگ"),
        ("Parts", "قطعات", "Assets", "دارایی‌ها"),
        ("Part", "قطعه", "Asset", "دارایی"),
        ("Selected configuration for ", "پیکربندی انتخاب‌شده برای ", "Selected package for ", "بسته انتخاب‌شده برای "),
        ("A complete equipment configuration with a materials list.", "پیکربندی کامل تجهیزات همراه با فهرست اقلام.", "A complete campaign package with an asset list.", "بسته کامل کمپین همراه با فهرست دارایی‌ها."),
        ("A response to your specification, schedule and evaluation criteria.", "پاسخ به مشخصات، زمان‌بندی و معیارهای ارزیابی شما.", "A response to your brief, schedule and evaluation criteria.", "پاسخ به بریف، زمان‌بندی و معیارهای ارزیابی شما."),
        ("Equipment sourcing and tender response", "تأمین تجهیزات و پاسخ به مناقصه", "Brand and campaign response", "پاسخ برند و کمپین"),
        ("Get the right equipment for the job.", "تجهیزات مناسب کارتان را پیدا کنید.", "Get the right campaign package for the brief.", "بسته مناسب بریف را پیدا کنید."),
        ("Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.",
         "با شماره قطعه، مشخصات سامانه یا یک مناقصه شروع کنید. قطعات، تعداد و شرایط تحویل را در یک درخواست ثبت کنید.",
         "Start with an asset number, a brand note or a brief. Put the assets, quantities and launch date together in one request.",
         "با شماره دارایی، یادداشت برند یا یک بریف شروع کنید. دارایی‌ها، تعداد و تاریخ انتشار را در یک درخواست ثبت کنید."),
        ("Describe your requirement or choose a tender PDF. Include your delivery date if you have one.",
         "شرح نیاز را بنویسید یا یک فایل PDF انتخاب کنید. اگر مهلت تحویل دارید، تاریخ آن را وارد کنید.",
         "Describe your brief or choose a PDF. Include your launch date if you have one.",
         "شرح بریف را بنویسید یا یک فایل PDF انتخاب کنید. اگر تاریخ انتشار دارید، آن را وارد کنید."),
        ("Requested delivery", "تحویل درخواستی", "Requested launch", "انتشار درخواستی"),
        ("Requested delivery date", "تاریخ تحویل درخواستی", "Requested launch date", "تاریخ انتشار درخواستی"),
        ("Sample sales pipeline", "مسیر فروش نمونه", "Sample campaign pipeline", "مسیر کمپین نمونه"),
        ("Orders won", "سفارش‌های موفق", "Launches shipped", "انتشارهای انجام‌شده"),
        ("Proposal win rate", "نرخ موفقیت پیشنهاد", "Package acceptance rate", "نرخ پذیرش بسته"),
        ("Revenue · USD", "درآمد · دلار", "Sample value · USD", "ارزش نمونه · دلار"),
        ("Revenue · USD thousands", "درآمد · هزار دلار", "Sample value · USD thousands", "ارزش نمونه · هزار دلار"),
        ("Six period revenue trend in thousands of dollars", "روند درآمد شش دوره به هزار دلار", "Six-period sample value trend in thousands of dollars", "روند ارزش نمونه در شش دوره به هزار دلار"),
        ("SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.",
         "دستیار فروش · پیش‌نمایش محلی. فقط نام پیوست استفاده می‌شود. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود.",
         "Marketing & Branding · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.",
         "بازاریابی و برند · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود."),
        ("Offer review", "بررسی پیشنهاد", "Campaign review", "بررسی کمپین"),
        ("Qualified", "واجد شرایط", "In review", "در بررسی"),
        ("Proposals", "پیشنهادها", "Packages", "بسته‌ها"),
        ("Won", "برنده", "Launched", "منتشرشده"),
        ("Offer", "پیشنهاد", "Package", "بسته"),
        ("Compare offers", "مقایسه پیشنهادها", "Compare packages", "مقایسه بسته‌ها"),
        ("Review selected offer", "بررسی پیشنهاد منتخب", "Review selected package", "بررسی بسته منتخب"),
        ("Duplicate configuration", "کپی پیکربندی", "Duplicate package", "کپی بسته"),
        ("Configuration copied.", "پیکربندی کپی شد.", "Package copied.", "بسته کپی شد."),
        ("Configuration", "پیکربندی", "Package", "بسته"),
    ],
}


ARTIST = {
    "file": "artist-studio.html",
    "title": "Artist Studio space · interactive mockup",
    "description": "Interactive mockup of an Artist Studio space. Invented sample records. Not a live product — the space is not built yet.",
    "short": "Artist Studio",
    "short_fa": "استودیوی هنری",
    "workspace_label": ("Artist Studio · Back office", "استودیوی هنری · فضای کار"),
    "workspace_title": ("Keep the studio moving.", "استودیو را در حرکت نگه دارید."),
    "workspace_purpose": (
        "Mockup, not built yet. Invented sample records. Draft quotes, follow commissions, and let a person approve anything sent in their name.",
        "پیش‌نمایش؛ هنوز ساخته نشده. رکوردها ساختگی‌اند. پیش‌فاکتور بنویسید، سفارش‌ها را دنبال کنید و هر پیام را به تأیید انسان بگذارید.",
    ),
    "customer_title": "Client desk",
    "dock": ("Studio tools", "ابزارهای استودیو"),
    "process": ("Commission review", "بررسی سفارش"),
    "helpers": [
        ["bid", "Quote Writer", "نویسندهٔ پیش‌فاکتور",
         "Draft a quote from the sample rates set in this preview.",
         "از نرخ‌های نمونهٔ این پیش‌نمایش یک پیش‌فاکتور بنویس."],
        ["market", "Inquiry Scout", "پژوهشگر درخواست‌ها",
         "Explain how a change in the sample demand index would affect the works under review.",
         "تأثیر تغییر شاخص نمونه درخواست را بر آثار در حال بررسی توضیح بده."],
        ["sourcing", "Archive Steward", "نگهبان آرشیو",
         "Compare the listed works using their notes and available estimate.",
         "آثار فهرست را با یادداشت و برآورد موجود مقایسه کن."],
        ["solutions", "Portfolio Keeper", "نگهبان پورتفولیو",
         "Combine compatible works and explain the trade-offs between quote packages.",
         "آثار سازگار را ترکیب کن و تفاوت بسته‌های پیش‌فاکتور را توضیح بده."],
        ["margin", "Rate Analyst", "تحلیلگر نرخ",
         "Explain how quantities, studio cost and quoted price affect the studio margin.",
         "اثر تعداد، هزینه استودیو و قیمت پیشنهادی را بر حاشیه سود استودیو توضیح بده."],
        ["sales", "Studio Lead", "راهبر استودیو",
         "Help the user move from a commission brief to a clear, reviewable quote.",
         "به کاربر کمک کن تا از بریف سفارش به پیش‌فاکتوری روشن و قابل بررسی برسد."],
        ["delivery", "Commission Tracker", "پیگیر سفارش",
         "Summarize due dates and details to confirm before the work is promised.",
         "موعدها و جزئیاتی را که پیش از تعهد باید تأیید شوند خلاصه کن."],
        ["coach", "Client Liaison", "رابط مشتری",
         "Draft a client message and highlight what a person must approve before it is sent.",
         "پیام مشتری را پیش‌نویس کن و آنچه را که پیش از ارسال باید انسان تأیید کند نشان بده."],
    ] + shared_circle_roles(
        "Studio Circle Lead", "راهبر حلقه استودیو",
        "Help the team choose which open commission to handle first.",
        "به تیم کمک کن تا اولویت سفارش‌های باز را مشخص کند.",
    ),
    "shortNames": ["Quote Writer", "Inquiry", "Archive", "Portfolio", "Rates", "Studio Lead", "Tracker", "Liaison", "Circle Lead", "Facilitator", "Rep Link", "Secretary"],
    "shortFa": ["پیش‌فاکتور", "درخواست", "آرشیو", "پورتفولیو", "نرخ", "راهبر استودیو", "پیگیری", "رابط", "راهبر حلقه", "تسهیل‌گر", "نماینده", "دبیر"],
    "tools": {
        "hpx": ["Studio pulse", "نبض استودیو", "market", "Studio signals", "نشانه‌های استودیو"],
        "families": ["Collections", "مجموعه‌ها", "solutions", "Catalog", "کاتالوگ"],
        "parts": ["Archive", "آرشیو", "sourcing", "Catalog", "کاتالوگ"],
        "tenders": ["Commissions", "سفارش‌ها", "bid", "Quote preparation", "آماده‌سازی پیش‌فاکتور"],
        "lom": ["Quote builder", "سازنده پیش‌فاکتور", "solutions", "Quote preparation", "آماده‌سازی پیش‌فاکتور"],
        "performance": ["Performance", "عملکرد", "margin", "Studio operations", "عملیات استودیو"],
        "requester": ["Client view", "نمای سفارش‌دهنده", "sales", "Service catalog", "کاتالوگ خدمات"],
    },
    "cards": [
        ["tenders", "Harbor Room mural", "دیوارنگاره اتاق بندر",
         "A mural and two studies for Lumen Hall, due within 18 days. Invented sample.",
         "یک دیوارنگاره و دو اتود برای لومن‌هال، با مهلت هجده روز. نمونهٔ ساختگی."],
        ["lom", "Quote comparison", "مقایسه پیش‌فاکتور",
         "Adjust quantities and compare two studio quotes side by side.",
         "تعداد را تنظیم کنید و دو پیش‌فاکتور را کنار هم بسنجید."],
        ["performance", "Studio performance", "عملکرد استودیو",
         "Read the sample delivery and margin indicators together.",
         "شاخص‌های نمونهٔ تحویل و حاشیه را کنار هم ببینید."],
        ["families", "Series and collections", "سری‌ها و مجموعه‌ها",
         "Explore the sample collections in the archive.",
         "مجموعه‌های نمونهٔ آرشیو را مرور کنید."],
        ["parts", "Works archive", "آرشیو آثار",
         "Filter the archive and inspect a sample estimate.",
         "آرشیو را فیلتر و یک برآورد نمونه را بررسی کنید."],
        ["hpx", "Studio signals", "نشانه‌های استودیو",
         "Explore a sample index. This is invented data, not market demand.",
         "یک شاخص نمونه را ببینید. این داده ساختگی است، نه تقاضای بازار."],
    ],
    "steps": [
        ["tenders", "Requirements", "نیازمندی‌ها"],
        ["parts", "Research", "پژوهش"],
        ["lom", "Configuration", "پیکربندی"],
        ["lom", "Review", "بازبینی"],
    ],
    "fixtures": {
        "partSeeds": [
            {"id": "M01", "name": ["Harbor mural, site work", "دیوارنگاره بندر، اجرای محل"], "family": "mural", "maker": "Atelier Wren (sample)", "unit": 1800, "days": 12, "quality": 92, "scope": "ours"},
            {"id": "M02", "name": ["Harbor mural, assistant install", "دیوارنگاره بندر، نصب کمکی"], "family": "mural", "maker": "Linden Works (sample)", "unit": 960, "days": 21, "quality": 84, "scope": "global"},
            {"id": "S11", "name": ["Harbor study, charcoal", "اتود بندر، زغالی"], "family": "study", "maker": "Atelier Wren (sample)", "unit": 320, "days": 8, "quality": 93, "scope": "ours"},
            {"id": "S12", "name": ["Harbor study, colour wash", "اتود بندر، رنگ‌رقیق"], "family": "study", "maker": "Vale Atelier (sample)", "unit": 280, "days": 10, "quality": 88, "scope": "global"},
            {"id": "P05", "name": ["Edition print set", "مجموعه چاپ نسخه‌دار"], "family": "print", "maker": "Atelier Wren (sample)", "unit": 160, "days": 6, "quality": 90, "scope": "ours"},
        ],
        "families": {"mural": ["Murals", "دیوارنگاره‌ها"], "study": ["Studies", "اتودها"], "print": ["Prints", "چاپ‌ها"]},
        "sample": {
            "id": "CM-118",
            "company": "Lumen Hall (mockup)",
            "title": ["Harbor Room mural", "دیوارنگاره اتاق بندر"],
            "text": [
                "Commission a site mural for the Harbor Room and two preparatory studies. Deliver within 18 days. Invented commission for this mockup.",
                "یک دیوارنگاره برای اتاق بندر و دو اتود مقدماتی سفارش دهید. تحویل ظرف ۱۸ روز. سفارش ساختگی برای این پیش‌نمایش.",
            ],
            "service": "commission",
            "file": "Lumen-hall-harbor-brief.pdf",
        },
        "options": [
            {"id": "balanced", "name": ["Studio mural package", "بسته دیوارنگاره استودیو"], "price": 2440, "lines": [["M01", 1], ["S11", 2]]},
            {"id": "economy", "name": ["Assisted alternative", "گزینه با کمک بیرونی"], "price": 1520, "lines": [["M02", 1], ["S12", 2]]},
        ],
        "requirements": [
            ["One site mural for the Harbor Room", "یک دیوارنگاره در اتاق بندر", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["Two preparatory studies", "دو اتود مقدماتی", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["Surface and palette to match the hall", "سطح و پالت هماهنگ با سالن", "Page 2, §1", "صفحهٔ ۲، بخش ۱"],
            ["Delivery within 18 days", "تحویل ظرف ۱۸ روز", "Page 2, §3", "صفحهٔ ۲، بخش ۳"],
        ],
        "checkSeeds": [
            ["Scope", "دامنه", "One room, one mural, two studies", "یک اتاق، یک دیوارنگاره، دو اتود"],
            ["Quantities", "تعداد", "One mural and two studies", "یک دیوارنگاره و دو اتود"],
            ["Surface", "سطح", "Existing plaster, hall palette", "گچ موجود، پالت سالن"],
            ["Studies", "اتودها", "Two preparatory works", "دو اثر مقدماتی"],
            ["Installation", "نصب", "Studio installs the mural", "استودیو دیوارنگاره را نصب می‌کند"],
            ["Delivery", "تحویل", "18-day limit", "حداکثر ۱۸ روز"],
            ["Rights", "حقوق", "Hall display rights, studio keeps studies", "حق نمایش سالن؛ اتودها نزد استودیو"],
            ["Alternatives", "جایگزین‌ها", "Equivalent studies accepted", "اتود هم‌ارز پذیرفته می‌شود"],
            ["Evaluation", "ارزیابی", "Fit, quality and timing", "تناسب، کیفیت و زمان"],
            ["Acceptance", "پذیرش", "Confirm the viewing window with the hall", "زمان بازدید با سالن مشخص شود"],
        ],
        "services": {
            "commission": ["Commissioned work", "اثر سفارشی"],
            "portfolio": ["Portfolio update", "به‌روزرسانی پورتفولیو"],
            "quote": ["Studio quote", "پیش‌فاکتور استودیو"],
        },
        "trends": {"mural": [100, 101, 98, 97, 99, 96, 94, 95, 92, 91, 93, 90], "study": [100, 100, 102, 104, 103, 101, 104, 106, 108, 107, 108, 110], "print": [100, 98, 98, 100, 101, 101, 103, 101, 100, 102, 100, 99]},
    },
    "metrics": (1, 2),
    "pairs": [
        ("HPX Radar", "رادار بازار", "Studio pulse", "نبض استودیو"),
        ("Product Families", "خانواده‌های محصول", "Collections", "مجموعه‌ها"),
        ("View related parts", "مشاهده قطعات مرتبط", "View related works", "مشاهده آثار مرتبط"),
        ("View parts", "مشاهده قطعات", "View works", "مشاهده آثار"),
        ("All parts", "همه قطعات", "All works", "همه آثار"),
        ("Search parts", "جست‌وجوی قطعه", "Search the archive", "جست‌وجوی آرشیو"),
        ("No parts match these filters.", "قطعه‌ای با این فیلترها پیدا نشد.", "No works match these filters.", "اثری با این فیلترها پیدا نشد."),
        ("Add catalog parts to build this configuration.", "برای ساخت این پیکربندی قطعات را اضافه کنید.", "Add archive works to build this quote.", "برای ساخت این پیش‌فاکتور آثار آرشیو را اضافه کنید."),
        ("Parts Research", "پژوهش قطعات", "Archive research", "پژوهش آرشیو"),
        ("Start parts research", "آغاز پژوهش قطعات", "Start archive research", "آغاز پژوهش آرشیو"),
        ("This request is available for manual parts research. Its attachment has not been read.", "این درخواست برای پژوهش دستی قطعات آماده است. محتوای پیوست خوانده نشده است.", "This commission is available for manual archive research. Its attachment has not been read.", "این سفارش برای پژوهش دستی آرشیو آماده است. محتوای پیوست خوانده نشده است."),
        ("Parts cost", "هزینه قطعات", "Studio cost", "هزینه استودیو"),
        ("Matching parts, spares and compatible replacements.", "قطعات منطبق، لوازم یدکی و جایگزین‌های سازگار.", "Matching studies, prints and compatible earlier work.", "اتود، چاپ و آثار قبلی سازگار."),
        ("Research matching parts and compare an offer.", "قطعات سازگار را بررسی و پیشنهاد را مقایسه کنید.", "Research matching works and compare a quote.", "آثار سازگار را بررسی و یک پیش‌فاکتور را مقایسه کنید."),
        ("Open the brief in the tender workspace.", "شرح نیاز را در میز مناقصه باز کنید.", "Open the brief in the commission workspace.", "شرح نیاز را در میز سفارش باز کنید."),
        ("Keep this reference to find the request in Tenders.", "با این شناسه می‌توانید درخواست را در میز مناقصه پیدا کنید.", "Keep this reference to find the request in Commissions.", "با این شناسه می‌توانید درخواست را در میز سفارش پیدا کنید."),
        ("View request in Tenders", "مشاهده درخواست در مناقصه‌ها", "View request in Commissions", "مشاهده درخواست در سفارش‌ها"),
        ("Tender assessment", "ارزیابی مناقصه", "Commission assessment", "ارزیابی سفارش"),
        ("Tender view", "نمای مناقصه", "Commission view", "نمای سفارش"),
        ("Tenders", "مناقصه‌ها", "Commissions", "سفارش‌ها"),
        ("Tender or RFQ", "مناقصه یا استعلام", "Commission or inquiry", "سفارش یا استعلام"),
        ("Tender", "مناقصه", "Commission", "سفارش"),
        ("LOM Builder", "سازنده فهرست مواد", "Quote builder", "سازنده پیش‌فاکتور"),
        ("Add to LOM", "افزودن به فهرست", "Add to quote", "افزودن به پیش‌فاکتور"),
        ("Open LOM Builder", "بازکردن سازنده فهرست", "Open quote builder", "بازکردن سازنده پیش‌فاکتور"),
        ("Required switches", "سوئیچ‌های موردنیاز", "Required mural", "دیوارنگاره موردنیاز"),
        ("Optical links", "لینک‌های نوری", "Preparatory studies", "اتودهای مقدماتی"),
        ("This configuration exceeds the 18-day delivery limit.", "این پیکربندی از مهلت تحویل ۱۸ روزه عبور می‌کند.", "This quote exceeds the 18-day delivery limit.", "این پیش‌فاکتور از مهلت تحویل ۱۸ روزه عبور می‌کند."),
        ("This configuration meets the 18-day delivery limit.", "این پیکربندی در مهلت ۱۸ روزه تحویل می‌شود.", "This quote meets the 18-day delivery limit.", "این پیش‌فاکتور در مهلت ۱۸ روزه تحویل می‌شود."),
        ("Manufacturer", "سازنده", "Studio", "استودیو"),
        ("All manufacturers", "همه سازندگان", "All studios", "همه استودیوها"),
        ("Platforms and families", "پلتفرم‌ها و خانواده‌ها", "Series and collections", "سری‌ها و مجموعه‌ها"),
        ("Family", "خانواده", "Collection", "مجموعه"),
        ("All families", "همه خانواده‌ها", "All collections", "همه مجموعه‌ها"),
        ("Part name", "نام قطعه", "Work name", "نام اثر"),
        ("Part number", "شماره قطعه", "Work number", "شماره اثر"),
        ("Save part", "ذخیره قطعه", "Save work", "ذخیره اثر"),
        ("Part removed.", "قطعه حذف شد.", "Work removed.", "اثر حذف شد."),
        ("Custom part saved.", "قطعه سفارشی ذخیره شد.", "Custom work saved.", "اثر سفارشی ذخیره شد."),
        ("Custom item", "قطعه سفارشی", "Custom work", "اثر سفارشی"),
        ("New custom item", "قطعه سفارشی جدید", "New custom work", "اثر سفارشی جدید"),
        ("Add part", "افزودن قطعه", "Add work", "افزودن اثر"),
        ("Candidate part", "قطعه پیشنهادی", "Candidate work", "اثر پیشنهادی"),
        ("Enter a unique part number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید.", "Enter a unique work number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید."),
        ("Unit price · USD", "بهای واحد · دلار", "Studio rate · USD (sample)", "نرخ استودیو · دلار (نمونه)"),
        ("Offer price · USD", "قیمت پیشنهاد · دلار", "Quote · USD (sample)", "پیش‌فاکتور · دلار (نمونه)"),
        ("Price index", "شاخص قیمت", "Sample inquiry index", "شاخص نمونه درخواست"),
        ("Weekly price index", "شاخص هفتگی قیمت", "Weekly sample index", "شاخص هفتگی نمونه"),
        ("Week 1 = 100 · Sample quote basket", "هفته ۱ = ۱۰۰ · سبد نمونه قیمت‌ها", "Week 1 = 100 · Sample works basket (invented)", "هفته ۱ = ۱۰۰ · سبد نمونه آثار (ساختگی)"),
        ("Changes in parts prices over time.", "تغییر قیمت قطعات در طول زمان.", "Changes in the sample inquiry index over time.", "تغییر شاخص نمونه درخواست در طول زمان."),
        ("Quoted prices and lead times for catalog parts.", "قیمت پیشنهادی و زمان تأمین قطعات کاتالوگ.", "Sample rates and lead times for archive works.", "نرخ نمونه و زمان تهیه آثار آرشیو."),
        ("Supplier quotes", "قیمت‌های پیشنهادی تأمین‌کنندگان", "Studio rates", "نرخ‌های استودیو"),
        ("Sample price index", "شاخص نمونهٔ قیمت", "Sample inquiry index", "شاخص نمونه درخواست"),
        ("Market", "بازار", "Pulse", "نبض"),
        ("Parts", "قطعات", "Archive", "آرشیو"),
        ("Part", "قطعه", "Work", "اثر"),
        ("Selected configuration for ", "پیکربندی انتخاب‌شده برای ", "Selected quote for ", "پیش‌فاکتور انتخاب‌شده برای "),
        ("A complete equipment configuration with a materials list.", "پیکربندی کامل تجهیزات همراه با فهرست اقلام.", "A complete studio quote with a list of works.", "پیش‌فاکتور کامل استودیو همراه با فهرست آثار."),
        ("A response to your specification, schedule and evaluation criteria.", "پاسخ به مشخصات، زمان‌بندی و معیارهای ارزیابی شما.", "A response to your brief, schedule and evaluation criteria.", "پاسخ به بریف، زمان‌بندی و معیارهای ارزیابی شما."),
        ("Equipment sourcing and tender response", "تأمین تجهیزات و پاسخ به مناقصه", "Commission and studio quote", "سفارش و پیش‌فاکتور استودیو"),
        ("Get the right equipment for the job.", "تجهیزات مناسب کارتان را پیدا کنید.", "Get the right studio quote for the commission.", "پیش‌فاکتور مناسب سفارش را پیدا کنید."),
        ("Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.",
         "با شماره قطعه، مشخصات سامانه یا یک مناقصه شروع کنید. قطعات، تعداد و شرایط تحویل را در یک درخواست ثبت کنید.",
         "Start with a work number, a room note or a commission brief. Put the works, quantities and delivery date together in one request.",
         "با شماره اثر، یادداشت فضا یا بریف سفارش شروع کنید. آثار، تعداد و تاریخ تحویل را در یک درخواست ثبت کنید."),
        ("Describe your requirement or choose a tender PDF. Include your delivery date if you have one.",
         "شرح نیاز را بنویسید یا یک فایل PDF انتخاب کنید. اگر مهلت تحویل دارید، تاریخ آن را وارد کنید.",
         "Describe your commission or choose a PDF. Include your delivery date if you have one.",
         "شرح سفارش را بنویسید یا یک فایل PDF انتخاب کنید. اگر مهلت تحویل دارید، تاریخ آن را وارد کنید."),
        ("Sample sales pipeline", "مسیر فروش نمونه", "Sample commission pipeline", "مسیر سفارش نمونه"),
        ("Orders won", "سفارش‌های موفق", "Commissions accepted", "سفارش‌های پذیرفته"),
        ("Proposal win rate", "نرخ موفقیت پیشنهاد", "Quote acceptance rate", "نرخ پذیرش پیش‌فاکتور"),
        ("Revenue · USD", "درآمد · دلار", "Sample value · USD", "ارزش نمونه · دلار"),
        ("Revenue · USD thousands", "درآمد · هزار دلار", "Sample value · USD thousands", "ارزش نمونه · هزار دلار"),
        ("Six period revenue trend in thousands of dollars", "روند درآمد شش دوره به هزار دلار", "Six-period sample value trend in thousands of dollars", "روند ارزش نمونه در شش دوره به هزار دلار"),
        ("SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.",
         "دستیار فروش · پیش‌نمایش محلی. فقط نام پیوست استفاده می‌شود. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود.",
         "Artist Studio · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.",
         "استودیوی هنری · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود."),
        ("Offer review", "بررسی پیشنهاد", "Commission review", "بررسی سفارش"),
        ("Qualified", "واجد شرایط", "In review", "در بررسی"),
        ("Proposals", "پیشنهادها", "Quotes", "پیش‌فاکتورها"),
        ("Won", "برنده", "Accepted", "پذیرفته"),
        ("Offer", "پیشنهاد", "Quote", "پیش‌فاکتور"),
        ("Compare offers", "مقایسه پیشنهادها", "Compare quotes", "مقایسه پیش‌فاکتورها"),
        ("Review selected offer", "بررسی پیشنهاد منتخب", "Review selected quote", "بررسی پیش‌فاکتور منتخب"),
        ("Duplicate configuration", "کپی پیکربندی", "Duplicate quote", "کپی پیش‌فاکتور"),
        ("Configuration copied.", "پیکربندی کپی شد.", "Quote copied.", "پیش‌فاکتور کپی شد."),
        ("Configuration", "پیکربندی", "Quote", "پیش‌فاکتور"),
        ("Catalog", "کاتالوگ", "Archive", "آرشیو"),
    ],
}


SUPPORT = {
    "file": "customer-support.html",
    "title": "Customer Support desk · interactive mockup",
    "description": "Interactive mockup of a Customer Support desk space. Invented sample records. Not a live product — the space is not built yet.",
    "short": "Support desk",
    "short_fa": "میز پشتیبانی",
    "workspace_label": ("Support desk · Back office", "میز پشتیبانی · فضای کار"),
    "workspace_title": ("Answer clearly, hand off what is unclear.", "روشن پاسخ دهید، مبهم را بسپارید."),
    "workspace_purpose": (
        "Mockup, not built yet. Invented sample records. Triage, draft a reply from your own helpdesk data, and let a person approve anything that would go out.",
        "پیش‌نمایش؛ هنوز ساخته نشده. رکوردها ساختگی‌اند. غربال کنید، از دادهٔ میز خود پاسخ پیش‌نویس کنید و ارسال را به تأیید انسان بگذارید.",
    ),
    "customer_title": "Customer desk",
    "dock": ("Support tools", "ابزارهای پشتیبانی"),
    "process": ("Ticket review", "بررسی تیکت"),
    "helpers": [
        ["bid", "Triage Agent", "عامل غربال",
         "Sort the incoming request by urgency and type, and point out anything unclear.",
         "درخواست ورودی را بر اساس فوریت و نوع مرتب کن و موارد مبهم را نشان بده."],
        ["market", "Sentiment Watch", "دیده‌بان لحن",
         "Explain how a change in the sample volume index relates to the tickets under review.",
         "ارتباط تغییر شاخص نمونه حجم را با تیکت‌های در حال بررسی توضیح بده."],
        ["sourcing", "Knowledge Finder", "جویندهٔ دانش",
         "Find a matching article or an earlier ticket already held in this preview.",
         "مقاله یا تیکت قبلی موجود در این پیش‌نمایش را پیدا کن."],
        ["solutions", "Case Planner", "برنامه‌ریز پرونده",
         "Combine compatible articles and explain the trade-offs between reply packages.",
         "مقاله‌های سازگار را ترکیب کن و تفاوت بسته‌های پاسخ را توضیح بده."],
        ["margin", "SLA Analyst", "تحلیلگر توافق سطح خدمت",
         "Explain how quantities, handling effort and the sample SLA window affect the case.",
         "اثر تعداد، تلاش رسیدگی و پنجرهٔ نمونه توافق را بر پرونده توضیح بده."],
        ["sales", "Draft Replier", "نویسندهٔ پاسخ",
         "Draft a reply from the helpdesk data in this preview, for a person to send.",
         "از دادهٔ میز این پیش‌نمایش پاسخی پیش‌نویس کن تا انسان بفرستد."],
        ["delivery", "Escalation Steward", "هماهنگ‌کننده ارجاع",
         "Hand unclear cases to a person, with the context attached.",
         "موارد مبهم را با زمینهٔ پیوست به یک انسان بسپار."],
        ["coach", "Quality Coach", "مربی کیفیت",
         "Summarize the alternatives and highlight the decision that needs a reviewer.",
         "گزینه‌ها را خلاصه کن و تصمیمی را که به بازبین نیاز دارد نشان بده."],
    ] + shared_circle_roles(
        "Desk Lead", "راهبر میز",
        "Help the team choose which open ticket to handle first.",
        "به تیم کمک کن تا اولویت تیکت‌های باز را مشخص کند.",
        rec_en="Desk Secretary", rec_fa="دبیر میز",
    ),
    "shortNames": ["Triage", "Sentiment", "Knowledge", "Planner", "SLA", "Replier", "Escalation", "Coach", "Desk Lead", "Facilitator", "Rep Link", "Secretary"],
    "shortFa": ["غربال", "لحن", "دانش", "برنامه", "توافق", "پاسخ", "ارجاع", "مربی", "راهبر میز", "تسهیل‌گر", "نماینده", "دبیر"],
    "tools": {
        "hpx": ["Ticket pulse", "نبض تیکت‌ها", "market", "Desk signals", "نشانه‌های میز"],
        "families": ["Topics", "موضوع‌ها", "solutions", "Catalog", "کاتالوگ"],
        "parts": ["Knowledge", "دانشنامه", "sourcing", "Catalog", "کاتالوگ"],
        "tenders": ["Tickets", "تیکت‌ها", "bid", "Reply preparation", "آماده‌سازی پاسخ"],
        "lom": ["Reply builder", "سازنده پاسخ", "solutions", "Reply preparation", "آماده‌سازی پاسخ"],
        "performance": ["Performance", "عملکرد", "margin", "Desk operations", "عملیات میز"],
        "requester": ["Customer view", "نمای مشتری", "sales", "Service catalog", "کاتالوگ خدمات"],
    },
    "cards": [
        ["tenders", "Portal access question", "پرسش دسترسی به پورتال",
         "An invented ticket about the studio portal, due within 18 days. Not a customer record.",
         "تیکت ساختگی دربارهٔ پورتال استودیو، با مهلت هجده روز. رکورد مشتری نیست."],
        ["lom", "Reply comparison", "مقایسه پاسخ",
         "Adjust the articles used and compare two draft replies side by side.",
         "مقاله‌ها را تنظیم کنید و دو پیش‌نویس پاسخ را کنار هم بسنجید."],
        ["performance", "Desk performance", "عملکرد میز",
         "Read the sample resolution and effort indicators together.",
         "شاخص‌های نمونهٔ حل پرونده و تلاش را کنار هم ببینید."],
        ["families", "Topics and categories", "موضوع‌ها و دسته‌ها",
         "Explore the sample topics in the knowledge base.",
         "موضوع‌های نمونهٔ دانشنامه را مرور کنید."],
        ["parts", "Knowledge articles", "مقاله‌های دانشنامه",
         "Filter the articles and inspect a sample handling estimate.",
         "مقاله‌ها را فیلتر و یک برآورد نمونه رسیدگی را بررسی کنید."],
        ["hpx", "Desk signals", "نشانه‌های میز",
         "Explore a sample volume index. This is invented data, not live traffic.",
         "یک شاخص نمونه حجم را ببینید. این داده ساختگی است، نه ترافیک زنده."],
    ],
    "steps": [
        ["tenders", "Requirements", "نیازمندی‌ها"],
        ["parts", "Research", "پژوهش"],
        ["lom", "Configuration", "پیکربندی"],
        ["lom", "Review", "بازبینی"],
    ],
    "fixtures": {
        "partSeeds": [
            {"id": "KA01", "name": ["Reset studio portal access", "بازنشانی دسترسی پورتال استودیو"], "family": "access", "maker": "Cedar Docs (sample)", "unit": 40, "days": 2, "quality": 94, "scope": "ours"},
            {"id": "KA02", "name": ["Password reset, short guide", "راهنمای کوتاه بازنشانی گذرواژه"], "family": "access", "maker": "Vale Help (sample)", "unit": 20, "days": 1, "quality": 86, "scope": "global"},
            {"id": "KA03", "name": ["Shipping window article", "مقاله پنجره ارسال"], "family": "shipping", "maker": "Cedar Docs (sample)", "unit": 35, "days": 3, "quality": 91, "scope": "ours"},
            {"id": "KA04", "name": ["Delivery exception note", "یادداشت استثنای تحویل"], "family": "shipping", "maker": "Harbour Desk (sample)", "unit": 55, "days": 21, "quality": 84, "scope": "global"},
            {"id": "KA05", "name": ["Invoice copy request", "درخواست رونوشت صورتحساب"], "family": "billing", "maker": "Cedar Docs (sample)", "unit": 25, "days": 2, "quality": 90, "scope": "ours"},
        ],
        "families": {"access": ["Access", "دسترسی"], "shipping": ["Shipping", "ارسال"], "billing": ["Billing", "صورتحساب"]},
        "sample": {
            "id": "TK-441",
            "company": "Cedar Workshop (mockup)",
            "title": ["Portal access question", "پرسش دسترسی به پورتال"],
            "text": [
                "A workshop contact cannot open the studio portal and has asked for a written answer within 18 days. Invented ticket for this mockup. Not a customer record.",
                "مخاطب کارگاه نمی‌تواند پورتال استودیو را باز کند و پاسخ کتبی ظرف ۱۸ روز خواسته است. تیکت ساختگی برای این پیش‌نمایش. رکورد مشتری نیست.",
            ],
            "service": "access",
            "file": "Cedar-workshop-portal-ticket.pdf",
        },
        "options": [
            {"id": "balanced", "name": ["Access reset package", "بسته بازنشانی دسترسی"], "price": 75, "lines": [["KA01", 1], ["KA02", 1]]},
            {"id": "economy", "name": ["Short-guide alternative", "گزینه راهنمای کوتاه"], "price": 75, "lines": [["KA02", 1], ["KA04", 1]]},
        ],
        "requirements": [
            ["Restore portal access for one contact", "بازگردانی دسترسی پورتال برای یک مخاطب", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["Written steps the customer can follow", "مراحل کتبی قابل پیگیری برای مشتری", "Page 1, §2", "صفحهٔ ۱، بخش ۲"],
            ["Confirm whether a password reset is enough", "تأیید اینکه بازنشانی گذرواژه کافی است یا نه", "Page 2, §1", "صفحهٔ ۲، بخش ۱"],
            ["Written answer within 18 days", "پاسخ کتبی ظرف ۱۸ روز", "Page 2, §3", "صفحهٔ ۲، بخش ۳"],
        ],
        "checkSeeds": [
            ["Scope", "دامنه", "One contact, one portal account", "یک مخاطب، یک حساب پورتال"],
            ["Quantities", "تعداد", "One access reset, one written guide", "یک بازنشانی دسترسی، یک راهنمای کتبی"],
            ["Identity", "هویت", "Confirm the contact before resetting", "پیش از بازنشانی هویت مخاطب تأیید شود"],
            ["Access", "دسترسی", "Studio portal sign-in", "ورود به پورتال استودیو"],
            ["Escalation", "ارجاع", "A person sends anything unclear", "انسان موارد مبهم را می‌فرستد"],
            ["Delivery", "تحویل", "18-day written-answer limit", "مهلت پاسخ کتبی ۱۸ روز"],
            ["Privacy", "حریم خصوصی", "Use only helpdesk data already held", "فقط از داده موجود میز پشتیبانی استفاده شود"],
            ["Alternatives", "جایگزین‌ها", "Equivalent articles accepted", "مقاله هم‌ارز پذیرفته می‌شود"],
            ["Evaluation", "ارزیابی", "Clarity, correctness and timing", "شفافیت، صحت و زمان"],
            ["Acceptance", "پذیرش", "Confirm the customer can sign in", "تأیید شود مشتری می‌تواند وارد شود"],
        ],
        "services": {
            "access": ["Access support", "پشتیبانی دسترسی"],
            "shipping": ["Shipping question", "پرسش ارسال"],
            "billing": ["Billing question", "پرسش صورتحساب"],
        },
        "trends": {"access": [100, 101, 98, 97, 99, 96, 94, 95, 92, 91, 93, 90], "shipping": [100, 100, 102, 104, 103, 101, 104, 106, 108, 107, 108, 110], "billing": [100, 98, 98, 100, 101, 101, 103, 101, 100, 102, 100, 99]},
    },
    "metrics": (1, 1),
    "pairs": [
        ("HPX Radar", "رادار بازار", "Ticket pulse", "نبض تیکت‌ها"),
        ("Product Families", "خانواده‌های محصول", "Topics", "موضوع‌ها"),
        ("View related parts", "مشاهده قطعات مرتبط", "View related articles", "مشاهده مقاله‌های مرتبط"),
        ("View parts", "مشاهده قطعات", "View articles", "مشاهده مقاله‌ها"),
        ("All parts", "همه قطعات", "All articles", "همه مقاله‌ها"),
        ("Search parts", "جست‌وجوی قطعه", "Search articles", "جست‌وجوی مقاله"),
        ("No parts match these filters.", "قطعه‌ای با این فیلترها پیدا نشد.", "No articles match these filters.", "مقاله‌ای با این فیلترها پیدا نشد."),
        ("Add catalog parts to build this configuration.", "برای ساخت این پیکربندی قطعات را اضافه کنید.", "Add knowledge articles to build this reply.", "برای ساخت این پاسخ مقاله‌های دانشنامه را اضافه کنید."),
        ("Parts Research", "پژوهش قطعات", "Knowledge research", "پژوهش دانشنامه"),
        ("Start parts research", "آغاز پژوهش قطعات", "Start knowledge research", "آغاز پژوهش دانشنامه"),
        ("This request is available for manual parts research. Its attachment has not been read.", "این درخواست برای پژوهش دستی قطعات آماده است. محتوای پیوست خوانده نشده است.", "This ticket is available for manual knowledge research. Its attachment has not been read.", "این تیکت برای پژوهش دستی دانشنامه آماده است. محتوای پیوست خوانده نشده است."),
        ("Parts cost", "هزینه قطعات", "Handling effort", "تلاش رسیدگی"),
        ("Matching parts, spares and compatible replacements.", "قطعات منطبق، لوازم یدکی و جایگزین‌های سازگار.", "Matching articles and earlier tickets already on file.", "مقاله‌ها و تیکت‌های قبلی موجود در پرونده."),
        ("Research matching parts and compare an offer.", "قطعات سازگار را بررسی و پیشنهاد را مقایسه کنید.", "Research matching articles and compare a draft reply.", "مقاله‌های سازگار را بررسی و یک پیش‌نویس پاسخ را مقایسه کنید."),
        ("Open the brief in the tender workspace.", "شرح نیاز را در میز مناقصه باز کنید.", "Open the ticket in the support workspace.", "تیکت را در میز پشتیبانی باز کنید."),
        ("Keep this reference to find the request in Tenders.", "با این شناسه می‌توانید درخواست را در میز مناقصه پیدا کنید.", "Keep this reference to find the request in Tickets.", "با این شناسه می‌توانید درخواست را در میز تیکت پیدا کنید."),
        ("View request in Tenders", "مشاهده درخواست در مناقصه‌ها", "View request in Tickets", "مشاهده درخواست در تیکت‌ها"),
        ("Tender assessment", "ارزیابی مناقصه", "Ticket assessment", "ارزیابی تیکت"),
        ("Tender view", "نمای مناقصه", "Ticket view", "نمای تیکت"),
        ("Tenders", "مناقصه‌ها", "Tickets", "تیکت‌ها"),
        ("Tender or RFQ", "مناقصه یا استعلام", "Ticket or question", "تیکت یا پرسش"),
        ("Tender", "مناقصه", "Ticket", "تیکت"),
        ("LOM Builder", "سازنده فهرست مواد", "Reply builder", "سازنده پاسخ"),
        ("Add to LOM", "افزودن به فهرست", "Add to reply", "افزودن به پاسخ"),
        ("Open LOM Builder", "بازکردن سازنده فهرست", "Open reply builder", "بازکردن سازنده پاسخ"),
        ("Required switches", "سوئیچ‌های موردنیاز", "Required access article", "مقاله دسترسی موردنیاز"),
        ("Optical links", "لینک‌های نوری", "Written steps", "مراحل کتبی"),
        ("Delivery limit", "مهلت تحویل", "Answer limit", "مهلت پاسخ"),
        ("This configuration exceeds the 18-day delivery limit.", "این پیکربندی از مهلت تحویل ۱۸ روزه عبور می‌کند.", "This reply package exceeds the 18-day answer limit.", "این بسته پاسخ از مهلت ۱۸ روزه عبور می‌کند."),
        ("This configuration meets the 18-day delivery limit.", "این پیکربندی در مهلت ۱۸ روزه تحویل می‌شود.", "This reply package meets the 18-day answer limit.", "این بسته پاسخ در مهلت ۱۸ روزه است."),
        ("Manufacturer", "سازنده", "Source", "منبع"),
        ("All manufacturers", "همه سازندگان", "All sources", "همه منابع"),
        ("Platforms and families", "پلتفرم‌ها و خانواده‌ها", "Topics and categories", "موضوع‌ها و دسته‌ها"),
        ("Family", "خانواده", "Topic", "موضوع"),
        ("All families", "همه خانواده‌ها", "All topics", "همه موضوع‌ها"),
        ("Part name", "نام قطعه", "Article name", "نام مقاله"),
        ("Part number", "شماره قطعه", "Article number", "شماره مقاله"),
        ("Save part", "ذخیره قطعه", "Save article", "ذخیره مقاله"),
        ("Part removed.", "قطعه حذف شد.", "Article removed.", "مقاله حذف شد."),
        ("Custom part saved.", "قطعه سفارشی ذخیره شد.", "Custom article saved.", "مقاله سفارشی ذخیره شد."),
        ("Custom item", "قطعه سفارشی", "Custom article", "مقاله سفارشی"),
        ("New custom item", "قطعه سفارشی جدید", "New custom article", "مقاله سفارشی جدید"),
        ("Add part", "افزودن قطعه", "Add article", "افزودن مقاله"),
        ("Candidate part", "قطعه پیشنهادی", "Candidate article", "مقاله پیشنهادی"),
        ("Enter a unique part number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید.", "Enter a unique article number using letters, digits, hyphens or periods.", "یک شماره یکتا با حروف لاتین، عدد، خط تیره یا نقطه وارد کنید."),
        ("Unit price · USD", "بهای واحد · دلار", "Effort · sample units", "تلاش · واحد نمونه"),
        ("Offer price · USD", "قیمت پیشنهاد · دلار", "Effort total · sample units", "جمع تلاش · واحد نمونه"),
        ("Price index", "شاخص قیمت", "Sample volume index", "شاخص نمونه حجم"),
        ("Weekly price index", "شاخص هفتگی قیمت", "Weekly sample volume", "حجم هفتگی نمونه"),
        ("Week 1 = 100 · Sample quote basket", "هفته ۱ = ۱۰۰ · سبد نمونه قیمت‌ها", "Week 1 = 100 · Sample ticket basket (invented)", "هفته ۱ = ۱۰۰ · سبد نمونه تیکت (ساختگی)"),
        ("Changes in parts prices over time.", "تغییر قیمت قطعات در طول زمان.", "Changes in the sample ticket-volume index over time.", "تغییر شاخص نمونه حجم تیکت در طول زمان."),
        ("Quoted prices and lead times for catalog parts.", "قیمت پیشنهادی و زمان تأمین قطعات کاتالوگ.", "Sample effort and handling times for knowledge articles.", "تلاش نمونه و زمان رسیدگی مقاله‌های دانشنامه."),
        ("Supplier quotes", "قیمت‌های پیشنهادی تأمین‌کنندگان", "Article estimates", "برآورد مقاله‌ها"),
        ("Sample price index", "شاخص نمونهٔ قیمت", "Sample volume index", "شاخص نمونه حجم"),
        ("Market", "بازار", "Pulse", "نبض"),
        ("Parts", "قطعات", "Knowledge", "دانشنامه"),
        ("Part", "قطعه", "Article", "مقاله"),
        ("Selected configuration for ", "پیکربندی انتخاب‌شده برای ", "Selected reply for ", "پاسخ انتخاب‌شده برای "),
        ("A complete equipment configuration with a materials list.", "پیکربندی کامل تجهیزات همراه با فهرست اقلام.", "A complete draft reply with a list of articles.", "پیش‌نویس کامل پاسخ همراه با فهرست مقاله‌ها."),
        ("A response to your specification, schedule and evaluation criteria.", "پاسخ به مشخصات، زمان‌بندی و معیارهای ارزیابی شما.", "A response to your question, schedule and evaluation criteria.", "پاسخ به پرسش، زمان‌بندی و معیارهای ارزیابی شما."),
        ("Equipment sourcing and tender response", "تأمین تجهیزات و پاسخ به مناقصه", "Support question and ticket", "پرسش پشتیبانی و تیکت"),
        ("Get the right equipment for the job.", "تجهیزات مناسب کارتان را پیدا کنید.", "Get a clear written answer to the question.", "پاسخ کتبی روشن برای پرسش دریافت کنید."),
        ("Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.",
         "با شماره قطعه، مشخصات سامانه یا یک مناقصه شروع کنید. قطعات، تعداد و شرایط تحویل را در یک درخواست ثبت کنید.",
         "Start with an article number, a short question or a ticket. Put the details and the date you need an answer together in one request.",
         "با شماره مقاله، پرسش کوتاه یا یک تیکت شروع کنید. جزئیات و تاریخ نیاز به پاسخ را در یک درخواست ثبت کنید."),
        ("Describe your requirement or choose a tender PDF. Include your delivery date if you have one.",
         "شرح نیاز را بنویسید یا یک فایل PDF انتخاب کنید. اگر مهلت تحویل دارید، تاریخ آن را وارد کنید.",
         "Describe your question or choose a PDF. Include the date you need an answer if you have one.",
         "شرح پرسش را بنویسید یا یک فایل PDF انتخاب کنید. اگر تاریخ نیاز به پاسخ دارید، آن را وارد کنید."),
        ("Requested delivery", "تحویل درخواستی", "Requested answer", "پاسخ درخواستی"),
        ("Requested delivery date", "تاریخ تحویل درخواستی", "Requested answer date", "تاریخ پاسخ درخواستی"),
        ("Sample sales pipeline", "مسیر فروش نمونه", "Sample ticket pipeline", "مسیر تیکت نمونه"),
        ("Orders won", "سفارش‌های موفق", "Tickets resolved", "تیکت‌های حل‌شده"),
        ("Proposal win rate", "نرخ موفقیت پیشنهاد", "Resolution rate", "نرخ حل پرونده"),
        ("Revenue · USD", "درآمد · دلار", "Sample effort units", "واحد تلاش نمونه"),
        ("Revenue · USD thousands", "درآمد · هزار دلار", "Sample effort · thousands", "تلاش نمونه · هزار"),
        ("Six period revenue trend in thousands of dollars", "روند درآمد شش دوره به هزار دلار", "Six-period sample effort trend", "روند تلاش نمونه در شش دوره"),
        ("SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.",
         "دستیار فروش · پیش‌نمایش محلی. فقط نام پیوست استفاده می‌شود. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود.",
         "Support desk · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.",
         "میز پشتیبانی · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد صفحه، اطلاعات پاک می‌شود."),
        ("Offer review", "بررسی پیشنهاد", "Ticket review", "بررسی تیکت"),
        ("Qualified", "واجد شرایط", "In review", "در بررسی"),
        ("Proposals", "پیشنهادها", "Draft replies", "پیش‌نویس پاسخ"),
        ("Won", "برنده", "Resolved", "حل‌شده"),
        ("Offer", "پیشنهاد", "Reply", "پاسخ"),
        ("Compare offers", "مقایسه پیشنهادها", "Compare replies", "مقایسه پاسخ‌ها"),
        ("Review selected offer", "بررسی پیشنهاد منتخب", "Review selected reply", "بررسی پاسخ منتخب"),
        ("Duplicate configuration", "کپی پیکربندی", "Duplicate reply", "کپی پاسخ"),
        ("Configuration copied.", "پیکربندی کپی شد.", "Reply copied.", "پاسخ کپی شد."),
        ("Configuration", "پیکربندی", "Reply", "پاسخ"),
        ("Catalog", "کاتالوگ", "Knowledge", "دانشنامه"),
        ("Gross margin", "حاشیه سود", "Effort margin", "حاشیه تلاش"),
        ("Margin", "حاشیه سود", "Effort", "تلاش"),
        ("Cost", "هزینه", "Effort", "تلاش"),
    ],
}


def apply_vertical(html: str, cfg: dict) -> str:
    html = html.replace(
        "<title>SalesMate · Interface reference</title>",
        f"<title>{cfg['title']}</title>",
        1,
    )
    html = html.replace(
        'content="Salesmate Design System. An interactive, offline interface reference."',
        f'content="{cfg["description"]}"',
        1,
    )
    html = html.replace(
        "<body>",
        "<!-- Interactive mockup. Invented sample records. Not a live product. -->\n<body>",
        1,
    )
    html = html.replace(
        '<h2 id="menu-title">SalesMate</h2>',
        f'<h2 id="menu-title">{cfg["short"]}</h2>',
        1,
    )

    scripts = list(re.finditer(r"(<script>)(.*?)(</script>)", html, re.S))
    if len(scripts) != 5:
        raise SystemExit(f"expected 5 scripts, found {len(scripts)}")

    def patch_script(index: int, fn):
        nonlocal html
        scripts_now = list(re.finditer(r"(<script>)(.*?)(</script>)", html, re.S))
        m = scripts_now[index]
        body = fn(m.group(2))
        html = html[: m.start()] + m.group(1) + body + m.group(3) + html[m.end() :]

    def patch_s2(js: str) -> str:
        js = replace_const(js, "partSeeds", "")  # placeholder, do block replace
        return js

    # Replace fixture block as one unit (partSeeds through trends)
    s2 = scripts[1].group(2)
    start = s2.find("const partSeeds")
    end = s2.find("const localCopy")
    if start < 0 or end < 0:
        raise SystemExit("fixture block missing in script 2")
    s2 = s2[:start] + fixtures_js(cfg["fixtures"]) + "\n  " + s2[end:]
    fx = cfg["fixtures"]
    rid = fx["sample"]["id"]
    research = [part["id"] for part in fx["partSeeds"][:3]]
    fam0 = next(iter(fx["families"]))
    old_fresh = (
        'const fresh=()=>({parts:localCopy(partSeeds),requests:[localCopy(sample)],currentRequest:"RQ-104",\n'
        '    desks:{"RQ-104":{read:true,research:["Q24","R24","L10"],section:"overview",source:""}},\n'
        '    bids:{"RQ-104":{options:localCopy(options),selected:"balanced",section:"edit",revision:1,review:null}},\n'
        '    chartFamily:"network",chartRange:12,family:"all",maker:"all",partsScope:"all",partsQuery:"",\n'
        '    custom:false,receipt:"",quarter:"q2"});'
    )
    new_fresh = (
        "const fresh=()=>({parts:localCopy(partSeeds),requests:[localCopy(sample)],currentRequest:" + js_str(rid) + ",\n"
        "    desks:{" + js_str(rid) + ":{read:true,research:" + json.dumps(research) + ",section:\"overview\",source:\"\"}},\n"
        "    bids:{" + js_str(rid) + ":{options:localCopy(options),selected:\"balanced\",section:\"edit\",revision:1,review:null}},\n"
        "    chartFamily:" + js_str(fam0) + ",chartRange:12,family:\"all\",maker:\"all\",partsScope:\"all\",partsQuery:\"\",\n"
        "    custom:false,receipt:\"\",quarter:\"q2\"});"
    )
    if old_fresh not in s2:
        raise SystemExit("fresh() block missing after fixture replace")
    s2 = s2.replace(old_fresh, new_fresh, 1)
    s2 = s2.replace('select("family",familyOptions.slice(1),"network")',
                    f'select("family",familyOptions.slice(1),{js_str(fam0)})', 1)
    a, b = cfg["metrics"]
    old_metrics = "metric(w(\"Required switches\",\"سوئیچ‌های موردنیاز\"),num(4))}${metric(w(\"Optical links\",\"لینک‌های نوری\"),num(8))"
    # numbers only — labels already swapped or not yet. Replace the raw original numbers in this unique snippet.
    if "num(4))}${metric(" not in s2:
        raise SystemExit("overview metrics snippet missing")
    s2 = s2.replace("num(4))}${metric(", f"num({a}))}}${{metric(", 1)
    # careful: after first replace the second num(8) still there; do unique
    s2 = s2.replace('),num(8))}${metric(w("Delivery limit"', f'),num({b}))}}${{metric(w("Delivery limit"', 1)
    if f'),num({b})}}' not in s2 and f'),num({b})' not in s2:
        # try after swap? we haven't swapped yet. Delivery limit is original here.
        pass

    s2 = swap_pairs(s2, cfg["pairs"])
    html = html[: scripts[1].start()] + scripts[1].group(1) + s2 + scripts[1].group(3) + html[scripts[1].end() :]

    scripts = list(re.finditer(r"(<script>)(.*?)(</script>)", html, re.S))
    s4 = swap_pairs(scripts[3].group(2), cfg["pairs"])
    html = html[: scripts[3].start()] + scripts[3].group(1) + s4 + scripts[3].group(3) + html[scripts[3].end() :]

    scripts = list(re.finditer(r"(<script>)(.*?)(</script>)", html, re.S))
    s5 = scripts[4].group(2)
    s5 = replace_const(s5, "helpers", helpers_js(cfg["helpers"]))
    s5 = replace_const(s5, "shortNames", "const shortNames=" + json.dumps(cfg["shortNames"], ensure_ascii=False) + ";")
    s5 = replace_const(s5, "shortFa", "const shortFa=" + json.dumps(cfg["shortFa"], ensure_ascii=False) + ";")
    s5 = replace_const(s5, "tools", tools_js(cfg["tools"]))
    s5 = replace_const(s5, "cards", cards_js(cfg["cards"]))
    s5 = replace_const(s5, "steps", steps_js(cfg["steps"]))
    s5 = replace_once(
        s5,
        "$('workspace-label').textContent=customerOffice?pick('Customer office','دفتر مشتری'):pick('SalesMate · Back office','دستیار فروش · فضای کار');",
        "$('workspace-label').textContent=customerOffice?pick('Customer office','دفتر مشتری'):pick("
        + js_str(cfg["workspace_label"][0])
        + ","
        + js_str(cfg["workspace_label"][1])
        + ");",
        "workspace-label",
    )
    s5 = replace_once(
        s5,
        "$('workspace-title').textContent=customerOffice?'SalesMate':pick('Build the offer that wins.','پیشنهاد برنده را بسازید.');",
        "$('workspace-title').textContent=customerOffice?"
        + js_str(cfg["customer_title"])
        + ":pick("
        + js_str(cfg["workspace_title"][0])
        + ","
        + js_str(cfg["workspace_title"][1])
        + ");",
        "workspace-title",
    )
    s5 = replace_once(
        s5,
        "$('workspace-purpose').textContent=pick('Meet the tender, compete on quality and price, and deliver at the intended margin.','نیاز مناقصه را پاسخ دهید، در کیفیت و قیمت رقابت کنید و با حاشیه سود هدف تحویل دهید.');",
        "$('workspace-purpose').textContent=pick("
        + js_str(cfg["workspace_purpose"][0])
        + ","
        + js_str(cfg["workspace_purpose"][1])
        + ");",
        "workspace-purpose",
    )
    s5 = replace_once(
        s5,
        "$('dock').setAttribute('aria-label',pick('SalesMate tools','ابزارهای فروش'));",
        "$('dock').setAttribute('aria-label',pick("
        + js_str(cfg["dock"][0])
        + ","
        + js_str(cfg["dock"][1])
        + "));",
        "dock label",
    )
    s5 = replace_once(
        s5,
        "$('process-title').textContent=pick('Offer review','بررسی پیشنهاد');",
        "$('process-title').textContent=pick("
        + js_str(cfg["process"][0])
        + ","
        + js_str(cfg["process"][1])
        + ");",
        "process-title",
    )
    s5 = swap_pairs(s5, cfg["pairs"])
    s5 = s5.replace("'RQ-104'", js_str(cfg["fixtures"]["sample"]["id"]))
    html = html[: scripts[4].start()] + scripts[4].group(1) + s5 + scripts[4].group(3) + html[scripts[4].end() :]
    return html




# Colour tonalities for mockups (same tokens as the landing pages, plus transparent-canvas stage hues).
MOCKUP_TONES = {
    "marketing-branding.html": ("mb", """
:root[data-page=mb] {
  --ink:#f7f1f4; --muted:#d0b8c4; --accent:#ff9b7c; --solid:#3a1540;
  --ground:radial-gradient(75vmax 62vmax at 90% 4%,rgba(200,60,140,.42),transparent 62%),
    radial-gradient(70vmax 70vmax at -10% 60%,rgba(80,20,90,.58),transparent 62%),
    linear-gradient(180deg,#5c1d58 0%,#3a1540 55%,#1c0a22 100%);
  --panel:rgba(244,228,236,.13); --panel-2:rgba(244,228,236,.07);
  --pan:rgba(244,228,236,.17); --pan-2:rgba(244,228,236,.10);
  --surface:linear-gradient(145deg,rgba(244,228,236,.22),rgba(244,228,236,.08));
  --surface-raised:linear-gradient(145deg,rgba(90,40,100,.94),rgba(40,12,50,.91));
  --sheet:linear-gradient(145deg,color-mix(in srgb,var(--solid) 85%,#d4b0c4),color-mix(in srgb,var(--solid) 92%,transparent));
  --chip-surface:rgba(244,228,236,.17);
  --chat-surface:linear-gradient(150deg,rgba(244,228,236,.17),rgba(244,228,236,.08));
  --silver:linear-gradient(180deg,#fdf6f8,#e4c9d2 55%,#f3e4ea); --on-silver:#2a1028;
  --positive:#ff9b7c;
}
:root[data-page=mb][data-theme=paper] {
  --ink:#2a1228; --muted:#5c4454; --accent:#8b2458; --solid:#f8efe8;
  --ground:linear-gradient(100deg,#f0b8a8 0%,#e8c0c8 40%,#d5b8d0 100%);
  --panel:rgba(248,239,232,.88); --panel-2:rgba(239,220,214,.68); --pan:var(--panel); --pan-2:var(--panel-2);
  --surface:linear-gradient(145deg,rgba(248,239,232,.92),rgba(248,239,232,.78));
  --surface-raised:var(--panel); --chat-surface:var(--solid);
  --line:rgba(42,18,40,.28); --soft:rgba(42,18,40,.12);
  --silver:linear-gradient(180deg,#7a1e4e,#5a1840); --on-silver:#f8efe8;
  --positive:#9a2e4a;
}
:root[data-page=mb][data-canvas=transparent] {
  --ground:transparent; --stage-ink:#2a1228; --stage-muted:#5c4454; --stage-selected:#f3dce8;
  --pan:rgba(58,21,64,.96);
  --surface:linear-gradient(145deg,rgba(90,40,100,.96),rgba(40,12,50,.95));
  --chip-surface:#5a2a58; --pan-2:rgba(70,28,80,.88);
  --chat-surface:linear-gradient(145deg,#5a2a58,#3a1540);
  color-scheme:light;
}
:root[data-page=mb][data-canvas=transparent][data-theme=paper] {
  --stage-ink:#2a1228; --stage-muted:#5c4454; --stage-selected:#f3e4ea;
  --pan:var(--solid); --surface:var(--solid); --surface-raised:var(--solid); --chip-surface:#f0e2dc;
  --pan-2:#f0e2dc; --chat-surface:var(--solid);
}
"""),
    "artist-studio.html": ("as", """
:root[data-page=as] {
  --ink:#f6f1e8; --muted:#d0bb9e; --accent:#f0c15a; --solid:#3b2212;
  --ground:radial-gradient(75vmax 62vmax at 90% 4%,rgba(210,110,40,.40),transparent 62%),
    radial-gradient(70vmax 70vmax at -10% 60%,rgba(90,40,16,.56),transparent 62%),
    linear-gradient(180deg,#6a3a18 0%,#3b2212 55%,#1c110a 100%);
  --panel:rgba(244,236,220,.13); --panel-2:rgba(244,236,220,.07);
  --pan:rgba(244,236,220,.17); --pan-2:rgba(244,236,220,.10);
  --surface:linear-gradient(145deg,rgba(244,236,220,.22),rgba(244,236,220,.08));
  --surface-raised:linear-gradient(145deg,rgba(98,58,28,.94),rgba(40,20,10,.91));
  --sheet:linear-gradient(145deg,color-mix(in srgb,var(--solid) 85%,#d4b890),color-mix(in srgb,var(--solid) 92%,transparent));
  --chip-surface:rgba(244,236,220,.17);
  --chat-surface:linear-gradient(150deg,rgba(244,236,220,.17),rgba(244,236,220,.08));
  --silver:linear-gradient(180deg,#fbf6ea,#e2cba6 55%,#f0e4cc); --on-silver:#2a180c;
  --positive:#f0c15a;
}
:root[data-page=as][data-theme=paper] {
  --ink:#2a1a10; --muted:#5c4a38; --accent:#8f3d18; --solid:#f7f0e2;
  --ground:linear-gradient(100deg,#ebc38a 0%,#e0b88a 40%,#e8c9a8 100%);
  --panel:rgba(247,240,226,.88); --panel-2:rgba(236,224,200,.68); --pan:var(--panel); --pan-2:var(--panel-2);
  --surface:linear-gradient(145deg,rgba(247,240,226,.92),rgba(247,240,226,.78));
  --surface-raised:var(--panel); --chat-surface:var(--solid);
  --line:rgba(42,26,16,.28); --soft:rgba(42,26,16,.12);
  --silver:linear-gradient(180deg,#8f3d18,#6a2c12); --on-silver:#f7f0e2;
  --positive:#8a5a10;
}
:root[data-page=as][data-canvas=transparent] {
  --ground:transparent; --stage-ink:#2a1a10; --stage-muted:#5c4a38; --stage-selected:#f3e6d0;
  --pan:rgba(59,34,18,.96);
  --surface:linear-gradient(145deg,rgba(98,58,28,.96),rgba(40,20,10,.95));
  --chip-surface:#5a3418; --pan-2:rgba(70,40,18,.88);
  --chat-surface:linear-gradient(145deg,#5a3418,#3b2212);
  color-scheme:light;
}
:root[data-page=as][data-canvas=transparent][data-theme=paper] {
  --stage-ink:#2a1a10; --stage-muted:#5c4a38; --stage-selected:#f0e4d0;
  --pan:var(--solid); --surface:var(--solid); --surface-raised:var(--solid); --chip-surface:#f0e4d0;
  --pan-2:#f0e4d0; --chat-surface:var(--solid);
}
"""),
    "customer-support.html": ("cs", """
:root[data-page=cs] {
  --ink:#eef7f1; --muted:#a9c8b6; --accent:#c6e85a; --solid:#0f332e;
  --ground:radial-gradient(75vmax 62vmax at 90% 4%,rgba(40,160,120,.38),transparent 62%),
    radial-gradient(70vmax 70vmax at -10% 60%,rgba(10,70,55,.56),transparent 62%),
    linear-gradient(180deg,#165a4a 0%,#0f332e 55%,#071c18 100%);
  --panel:rgba(228,244,236,.13); --panel-2:rgba(228,244,236,.07);
  --pan:rgba(228,244,236,.17); --pan-2:rgba(228,244,236,.10);
  --surface:linear-gradient(145deg,rgba(228,244,236,.22),rgba(228,244,236,.08));
  --surface-raised:linear-gradient(145deg,rgba(28,80,70,.94),rgba(10,36,32,.91));
  --sheet:linear-gradient(145deg,color-mix(in srgb,var(--solid) 85%,#a8d0c0),color-mix(in srgb,var(--solid) 92%,transparent));
  --chip-surface:rgba(228,244,236,.17);
  --chat-surface:linear-gradient(150deg,rgba(228,244,236,.17),rgba(228,244,236,.08));
  --silver:linear-gradient(180deg,#f4fbf6,#c5ddd0 55%,#e4f0e8); --on-silver:#08201c;
  --positive:#c6e85a;
}
:root[data-page=cs][data-theme=paper] {
  --ink:#10241f; --muted:#3f564c; --accent:#1a5c45; --solid:#eef6ef;
  --ground:linear-gradient(100deg,#cfe8c8 0%,#c5ddd0 40%,#d4e8c8 100%);
  --panel:rgba(238,246,239,.88); --panel-2:rgba(220,236,224,.68); --pan:var(--panel); --pan-2:var(--panel-2);
  --surface:linear-gradient(145deg,rgba(238,246,239,.92),rgba(238,246,239,.78));
  --surface-raised:var(--panel); --chat-surface:var(--solid);
  --line:rgba(16,36,31,.28); --soft:rgba(16,36,31,.12);
  --silver:linear-gradient(180deg,#1a5c45,#134636); --on-silver:#eef6ef;
  --positive:#1b6a40;
}
:root[data-page=cs][data-canvas=transparent] {
  --ground:transparent; --stage-ink:#10241f; --stage-muted:#3f564c; --stage-selected:#dceee6;
  --pan:rgba(15,51,46,.96);
  --surface:linear-gradient(145deg,rgba(28,80,70,.96),rgba(10,36,32,.95));
  --chip-surface:#1a4a42; --pan-2:rgba(18,58,52,.88);
  --chat-surface:linear-gradient(145deg,#1a4a42,#0f332e);
  color-scheme:light;
}
:root[data-page=cs][data-canvas=transparent][data-theme=paper] {
  --stage-ink:#10241f; --stage-muted:#3f564c; --stage-selected:#e4f0e8;
  --pan:var(--solid); --surface:var(--solid); --surface-raised:var(--solid); --chip-surface:#e4f0e8;
  --pan-2:#e4f0e8; --chat-surface:var(--solid);
}
"""),
}


def apply_page_tones(html: str, page: str, css: str | None) -> str:
    old = '<html lang="en" dir="ltr" data-theme="emerald">'
    new = f'<html lang="en" dir="ltr" data-theme="emerald" data-page="{page}">'
    if old not in html:
        raise SystemExit("html root missing for tone inject")
    html = html.replace(old, new, 1)
    if css:
        needle = '</style>'
        i = html.find(needle)
        if i < 0:
            raise SystemExit("style end missing")
        html = html[:i] + needle + f'\n<style id="space-tonality">\n{css.strip()}\n</style>' + html[i + len(needle) :]
    return html


def build() -> None:
    if not SRC.is_file():
        raise SystemExit(f"missing template {SRC}")
    OUT.mkdir(parents=True, exist_ok=True)
    raw = SRC.read_text(encoding="utf-8")
    salesmate = OUT / "salesmate.html"
    shutil.copyfile(SRC, salesmate)
    salesmate.write_text(apply_page_tones(salesmate.read_text(encoding="utf-8"), "sm", None), encoding="utf-8")
    print("copied", salesmate, "bytes", salesmate.stat().st_size)
    for cfg in (MARKETING, ARTIST, SUPPORT):
        out = OUT / cfg["file"]
        html = apply_vertical(raw, cfg)
        page, css = MOCKUP_TONES[cfg["file"]]
        html = apply_page_tones(html, page, css)
        out.write_text(html, encoding="utf-8")
        print("wrote", out, "bytes", out.stat().st_size)


if __name__ == "__main__":
    build()

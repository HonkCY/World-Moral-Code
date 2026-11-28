"""Minimal wikitext → plain text for zh.wikisource transcriptions (no characters are added).

Templates are resolved innermost-first.  Character templates keep their displayed character:
  {{另|A|B}}  → A   (A is the reading shown; B is an alternative reading, "一作B", in a tooltip)
  {{!|A|B}}   → A   (A is the character; B describes its components)
  {{yw|X}}    → X   (經文 in the 禮記正義 transcription)
Every other template (headers, licence tags, notes, {{*|…}} small text) is removed unless the
caller asks to keep it.  <ref>…</ref> notes, HTML comments and tags, -{…}- conversion markers,
[[link|label]] syntax and bold/italic quotes are removed, keeping the visible text.
"""
from __future__ import annotations

import re
import unicodedata

_INNER = re.compile(r"\{\{([^{}]*)\}\}")
KEEP_FIRST = {"另", "!", "yw"}


def resolve_templates(text: str, handler=None) -> str:
    """Resolve templates innermost-first.  handler(name, args) -> str | None overrides the
    default (None = use the default)."""
    def repl(m: re.Match) -> str:
        body = m.group(1)
        parts = body.split("|")
        name = parts[0].strip()
        args = parts[1:]
        if handler is not None:
            out = handler(name, args)
            if out is not None:
                return out
        if name in KEEP_FIRST and args:
            return args[0]
        return ""
    prev = None
    while prev != text:
        prev = text
        text = _INNER.sub(repl, text)
    return text


def _conversion(m: re.Match) -> str:
    """-{…}- language-conversion markup: the zh-hant (Traditional) form if variants are given,
    otherwise the protected text itself (flags such as "A|" dropped)."""
    body = m.group(1)
    if re.search(r"zh-[a-z]+\s*:", body):
        variants = dict((k.strip(), v.strip()) for k, v in
                        (part.split(":", 1) for part in body.split(";") if ":" in part))
        for key in ("zh-hant", "zh-tw", "zh-hk", "zh"):
            if key in variants:
                return variants[key]
        return next(iter(variants.values()))
    return re.sub(r"^[A-Za-z;\s]+\|", "", body)


def strip_markup(text: str) -> str:
    """Remove non-template markup, keeping the visible text."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<ref[^>/]*/>", "", text)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"-\{(.*?)\}-", _conversion, text)
    text = re.sub(r"\[\[(?:Category|分類|分类):[^\]]*\]\]", "", text)
    text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[https?://\S+\s+([^\]]*)\]", r"\1", text)
    text = re.sub(r"'''?", "", text)
    text = re.sub(r"</?(?:onlyinclude|noinclude|includeonly|small|big|poem|center|span|div|sup|sub)[^>]*>", "", text)
    return text


def only_included(text: str) -> str:
    """The <onlyinclude> body if the page has one, else the whole page."""
    m = re.search(r"<onlyinclude>(.*?)</onlyinclude>", text, flags=re.S)
    return m.group(1) if m else text


# --------------------------------------------------------------------- matching
# Character variants folded *only for locating text across transcriptions* (never applied to
# stored text).  Each group lists interchangeable graphs; the first one is the canonical form.
VARIANT_GROUPS = """
為爲 說説 別别 眾衆 教敎 即卽 既旣 並竝并 偽僞 爭争 產産 戶户 內内 黃黄 呂吕 稅税 讎讐 冊册 吳呉
晉晋 總揔緫摠搃縂 線綫 衛衞 關闗 館舘 敘叙敍 啟啓 雞鷄 劍劒劔釼 告吿 清淸 青靑 真眞 黑黒 淫滛婬
怪恠 回囘廻迴 宜冝 年秊 遍徧 群羣 嘗甞 鬥鬬鬭鬪 略畧 畝畮畞 陰隂 暨曁 恆恒 皋皐臯 勢埶 卻却郤
蓋葢盖 舉擧 筭算 況况 涼凉 減减 沖冲 準凖 淨净 涉渉 步歩 恥耻 汙污汚 冀兾 曹曺 圖啚圗 寧寜甯寕寗
暖煖㬉 器噐 廄廐廏厩 椁槨 綠緑 跡蹟迹 葬塟 喪䘮丧 法灋 粗麤觕麄 面靣 歡讙懽驩 款欵 乃迺廼
愧媿 偷媮偸 棄弃 輝煇暉 恤卹 尪尫 丐匃匄 亡亾兦 疏疎踈 暫蹔 爐鑪 酬酧醻 盞醆 喧諠 雕鵰彫 災菑灾烖
裡裏 褒襃 臥卧 稿稾槀稁 俟竢 歲嵗歳 昔㫺 驅敺駈駆 疊叠曡 屨屦 隸隷 巖嵒喦 和咊龢 鄰隣 鳳鳯
雁鴈 雍雝廱 啼嗁 呼謼 虛虚 德徳悳惪 惠恵 慚慙 怯㥘 劫刧刦刼 脈脉衇 啖噉啗 餐飡湌 狸貍 犁犂
剝剥 碗椀盌 棋碁棊 綿緜 諂讇謟 備俻偹 貌㒵皃 羨羡 懶嬾 創剏剙刱 窺闚 祇衹秖 學斈 禮礼 處処䖏
鬱欝 冢塚 糧粮 掃埽 參叅㕘 牆墻廧 狀状 匹疋 鋤鉏耡 畎甽 咒呪 庶庻 鼓鼔皷 寶寳 策筴䇿筞 笄筓
菹葅 齏韲 灑洒 冰氷 函凾 稚稺穉 釐氂 逾踰 姊姉 浚濬 溯遡 毆敺 嬀媯 秘祕 個箇 巨鉅 邪衺
於于 無无 鐘鍾 鄉鄕 嘆歎 修脩 衰縗 從从 罪辠 叫嘂 決决 吊弔 兔兎 異异 兒児 沒没 拔抜
尸屍 后後 踊踴 宫宮 蜡蠟 象像 温溫 己已 大太 惕愓 髮髪 摰摯 吴吳 顔顏 躃躄 皡皥 簇蔟 嗜耆 倮裸
殽餚肴 姦奸 氾汜 裏裡 句鉤 系繫係 嘗嚐 凶兇 杰傑 斗鬥 升昇 采採 布佈 豆荳 云雲 余餘 志誌 制製 胡鬍
廩廪 絕絶 詠咏 荅答 茲兹 朴樸 舍捨 卷捲 床牀 涂塗 咸鹹 冬鼕 欲慾 才纔 准凖 致緻 托託 回迴 周週 只隻 范範 谷穀 丑醜 千韆
征徵 党黨 吁籲 克剋 历曆歷 历歷 卜蔔 干乾幹 了瞭 姜薑 弦絃 拐柺 彩綵 并併 獲穫 适適 郁鬱 游遊
"""

def _build_canon(groups: str) -> dict[str, str]:
    """Union-find over the groups; each class is represented by its smallest code point."""
    parent: dict[str, str] = {}

    def find(c: str) -> str:
        while parent.setdefault(c, c) != c:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c

    for group in groups.split():
        chars = list(dict.fromkeys(group))
        for c in chars[1:]:
            a, b = find(chars[0]), find(c)
            if a != b:
                parent[max(a, b)] = min(a, b)
    return {c: find(c) for c in list(parent)}


_CANON = _build_canon(VARIANT_GROUPS)


def is_han(ch: str) -> bool:
    o = ord(ch)
    return (0x3400 <= o <= 0x4DBF or 0x4E00 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF
            or 0x20000 <= o <= 0x3134F or ch == "□")


def fold(ch: str) -> str:
    ch = unicodedata.normalize("NFKC", ch) if 0xF900 <= ord(ch) <= 0xFAFF else ch
    return _CANON.get(ch, ch)


def norm_index(text: str) -> tuple[str, list[int]]:
    """Han characters only, variant-folded, with the index of each in `text`."""
    chars, idx = [], []
    for i, ch in enumerate(text):
        if is_han(ch):
            chars.append(fold(ch))
            idx.append(i)
    return "".join(chars), idx

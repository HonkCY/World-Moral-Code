"""Phase-3 registry additions (idempotent). Run: python3 curation/phase3/registry_phase3.py

Adds the comparison systems (比較單位) and the traditions / branches / schools they belong to.
A *comparison system* is the unit used in statistics and cross-tradition comparison; it is a
registry entity of kind tradition, branch or school with "comparison_system": true.
Buddhism is deliberately NOT a comparison system: Theravāda, East-Asian Mahāyāna and Tibetan
Buddhism are separate systems (user instruction, 2026-11-17).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "data" / "registry.json"

S = True  # comparison system
ENTITIES = [
    # ---------------------------------------------------------------- traditions
    {"id": "buddhism", "kind": "tradition", "name_zh": "佛教", "name_en": "Buddhism",
     "note": "Not a comparison unit: Theravāda, East-Asian Mahāyāna and Tibetan Buddhism are compared separately."},
    {"id": "confucianism", "comparison_system": S, "sort": 2},
    {"id": "christianity", "comparison_system": S, "sort": 10},
    {"id": "judaism", "kind": "tradition", "name_zh": "猶太教", "name_en": "Judaism", "comparison_system": S, "sort": 11,
     "note": "Includes the Hebrew Bible (Tanakh) read as Jewish scripture and rabbinic literature. Christianity shares the Hebrew Bible as its Old Testament; Christian readings of it appear through Christian works."},
    {"id": "islam", "kind": "tradition", "name_zh": "伊斯蘭教", "name_en": "Islam", "comparison_system": S, "sort": 12},
    {"id": "hinduism", "kind": "tradition", "name_zh": "印度教（婆羅門教傳統）", "name_en": "Hindu traditions", "comparison_system": S, "sort": 20,
     "note": "An umbrella for several schools (dharmaśāstra, Yoga, Vedānta, bhakti); school is recorded per work."},
    {"id": "jainism", "kind": "tradition", "name_zh": "耆那教", "name_en": "Jainism", "comparison_system": S, "sort": 21},
    {"id": "sikhism", "kind": "tradition", "name_zh": "錫克教", "name_en": "Sikhism", "comparison_system": S, "sort": 22},
    {"id": "zoroastrianism", "kind": "tradition", "name_zh": "瑣羅亞斯德教（祆教）", "name_en": "Zoroastrianism", "comparison_system": S, "sort": 23},
    {"id": "daoism", "kind": "tradition", "name_zh": "道家與道教", "name_en": "Daoist traditions",
     "note": "Philosophical Daoism (道家) and religious Daoism (道教) are compared separately."},
    {"id": "mohism", "kind": "tradition", "name_zh": "墨家", "name_en": "Mohism", "comparison_system": S, "sort": 5},
    {"id": "legalism", "kind": "tradition", "name_zh": "法家", "name_en": "Legalism (Fajia)", "comparison_system": S, "sort": 6},
    {"id": "greco-roman-philosophy", "kind": "tradition", "name_zh": "古希臘羅馬哲學", "name_en": "Greco-Roman philosophy"},
    {"id": "modern-western-philosophy", "kind": "tradition", "name_zh": "近代西方倫理學", "name_en": "Modern Western moral philosophy"},
    {"id": "ancient-egypt", "kind": "tradition", "name_zh": "古埃及宗教與智慧文學", "name_en": "Ancient Egyptian religion and wisdom literature", "comparison_system": S, "sort": 40},
    {"id": "mesopotamia", "kind": "tradition", "name_zh": "古代美索不達米亞", "name_en": "Ancient Mesopotamia", "comparison_system": S, "sort": 41},
    {"id": "tamil-classical", "kind": "tradition", "name_zh": "泰米爾古典倫理（《古臘箴言》）", "name_en": "Classical Tamil ethics (Tirukkuṟaḷ)", "comparison_system": S, "sort": 24,
     "note": "The Tirukkuṟaḷ is claimed by several religious communities; treated as its own system."},
    {"id": "modern-secular", "kind": "tradition", "name_zh": "現代世俗宣言與專業倫理", "name_en": "Modern secular declarations and professional ethics"},
    {"id": "public-health", "kind": "tradition", "name_zh": "現代公共衛生與健康指引", "name_en": "Modern public-health and lifestyle guidelines", "comparison_system": S, "sort": 60,
     "note": "Guidelines describe population-level risk; they are not moral obligations (concept doc 12.2). Kept as a separate kind of normative knowledge."},
    # ----------------------------------------------------- branches / schools
    {"id": "theravada", "kind": "branch", "part_of": "buddhism", "name_zh": "南傳上座部佛教", "name_en": "Theravāda Buddhism", "comparison_system": S, "sort": 1},
    {"id": "east-asian-mahayana", "kind": "branch", "part_of": "buddhism", "name_zh": "漢傳大乘佛教", "name_en": "East-Asian Mahāyāna Buddhism", "comparison_system": S, "sort": 3},
    {"id": "tibetan-buddhism", "kind": "branch", "part_of": "buddhism", "name_zh": "藏傳佛教", "name_en": "Tibetan Buddhism", "comparison_system": S, "sort": 4},
    {"id": "daojia", "kind": "branch", "part_of": "daoism", "name_zh": "道家（老莊）", "name_en": "Philosophical Daoism (Laozi, Zhuangzi)", "comparison_system": S, "sort": 7},
    {"id": "daojiao", "kind": "branch", "part_of": "daoism", "name_zh": "道教善書傳統", "name_en": "Religious Daoism (morality books)", "comparison_system": S, "sort": 8},
    {"id": "stoicism", "kind": "school", "part_of": "greco-roman-philosophy", "name_zh": "斯多葛學派", "name_en": "Stoicism", "comparison_system": S, "sort": 30},
    {"id": "epicureanism", "kind": "school", "part_of": "greco-roman-philosophy", "name_zh": "伊比鳩魯學派", "name_en": "Epicureanism", "comparison_system": S, "sort": 31},
    {"id": "aristotelianism", "kind": "school", "part_of": "greco-roman-philosophy", "name_zh": "亞里斯多德倫理學", "name_en": "Aristotelian ethics", "comparison_system": S, "sort": 32},
    {"id": "platonism", "kind": "school", "part_of": "greco-roman-philosophy", "name_zh": "蘇格拉底與柏拉圖", "name_en": "Socratic–Platonic ethics", "comparison_system": S, "sort": 33},
    {"id": "pythagoreanism", "kind": "school", "part_of": "greco-roman-philosophy", "name_zh": "畢達哥拉斯學派", "name_en": "Pythagoreanism", "comparison_system": S, "sort": 34},
    {"id": "kantian-ethics", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "康德倫理學", "name_en": "Kantian ethics", "comparison_system": S, "sort": 50},
    {"id": "utilitarianism", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "效益主義", "name_en": "Utilitarianism", "comparison_system": S, "sort": 51},
    {"id": "moral-sentimentalism", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "道德情感論（休謨、斯密）", "name_en": "Moral sentimentalism (Hume, Smith)", "comparison_system": S, "sort": 52},
    {"id": "spinozism", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "斯賓諾莎倫理學", "name_en": "Spinoza's ethics", "comparison_system": S, "sort": 53},
    {"id": "ethical-intuitionism", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "倫理直覺主義（Ross 等）", "name_en": "Ethical intuitionism (Ross et al.)", "comparison_system": S, "sort": 54},
    {"id": "nietzschean", "kind": "school", "part_of": "modern-western-philosophy", "name_zh": "尼采的道德批判", "name_en": "Nietzsche's critique of morality", "comparison_system": S, "sort": 55},
    {"id": "human-rights", "kind": "branch", "part_of": "modern-secular", "name_zh": "國際人權宣言", "name_en": "International human-rights declarations", "comparison_system": S, "sort": 56},
    {"id": "medical-ethics", "kind": "branch", "part_of": "modern-secular", "name_zh": "醫學與研究倫理", "name_en": "Medical and research ethics codes", "comparison_system": S, "sort": 57},
    {"id": "secular-humanism", "kind": "branch", "part_of": "modern-secular", "name_zh": "世俗人文主義", "name_en": "Secular humanism", "comparison_system": S, "sort": 58},
    # Christianity branches (communities are added by the works that need them)
    {"id": "orthodoxy", "kind": "branch", "part_of": "christianity", "name_zh": "東正教", "name_en": "Eastern Orthodoxy"},
    {"id": "reformed", "kind": "branch", "part_of": "christianity", "name_zh": "改革宗（長老會）", "name_en": "Reformed (Presbyterian) tradition"},
    {"id": "early-church", "kind": "branch", "part_of": "christianity", "name_zh": "早期教會（大公教會分裂前）", "name_en": "Early Church (before the East–West schism)"},
    {"id": "rabbinic-judaism", "kind": "branch", "part_of": "judaism", "name_zh": "拉比猶太教", "name_en": "Rabbinic Judaism"},
    {"id": "sunni-islam", "kind": "branch", "part_of": "islam", "name_zh": "遜尼派", "name_en": "Sunni Islam"},
    {"id": "mahavihara", "kind": "school", "part_of": "buddhism", "name_zh": "大寺派（上座部注釋傳統）", "name_en": "Mahāvihāra commentarial tradition"},
    {"id": "yangming", "kind": "school", "part_of": "confucianism", "name_zh": "陽明心學", "name_en": "Wang Yangming's learning of the mind"},
    {"id": "pre-qin-confucian", "kind": "school", "part_of": "confucianism", "name_zh": "先秦儒家", "name_en": "Pre-Qin Confucians"},
    {"id": "classical-confucian-ritual", "kind": "school", "part_of": "confucianism", "name_zh": "禮學（《禮記》等）", "name_en": "Confucian ritual learning (Liji etc.)"},
    # Interpretive communities & interpreters used by phase-3 commentary layers
    {"id": "ic-mahavihara-atthakatha", "kind": "interpretive_community", "school": "mahavihara", "name_zh": "上座部注釋書（覺音、法護等，大寺派）", "name_en": "Theravāda commentaries (Buddhaghosa, Dhammapāla; Mahāvihāra)"},
    {"id": "buddhaghosa", "kind": "interpreter", "community": "ic-mahavihara-atthakatha", "name_zh": "覺音（Buddhaghosa，5 世紀）"},
    {"id": "dhammapala", "kind": "interpreter", "community": "ic-mahavihara-atthakatha", "name_zh": "法護（Dhammapāla，約 6 世紀）"},
    {"id": "atthakatha-anon", "kind": "interpreter", "community": "ic-mahavihara-atthakatha", "name_zh": "上座部注釋書（作者歸屬未定）"},
    {"id": "ic-yangming", "kind": "interpretive_community", "school": "yangming", "name_zh": "王陽明及其門人（《傳習錄》）", "name_en": "Wang Yangming and his disciples (Chuanxilu)"},
    {"id": "wang-yangming", "kind": "interpreter", "community": "ic-yangming", "name_zh": "王守仁（陽明，1472–1529）"},
    {"id": "ic-wangbi", "kind": "interpretive_community", "name_zh": "王弼《老子注》（魏晉玄學）", "name_en": "Wang Bi's commentary on the Laozi"},
    {"id": "wang-bi", "kind": "interpreter", "community": "ic-wangbi", "name_zh": "王弼（226–249）"},
    {"id": "ic-heshanggong", "kind": "interpretive_community", "name_zh": "河上公《老子章句》（養生與治國讀法）", "name_en": "Heshang Gong commentary on the Laozi"},
    {"id": "heshanggong", "kind": "interpreter", "community": "ic-heshanggong", "name_zh": "河上公（傳說人物；注成書約東漢）"},
    {"id": "ic-guoxiang", "kind": "interpretive_community", "name_zh": "郭象《莊子注》", "name_en": "Guo Xiang's commentary on the Zhuangzi"},
    {"id": "guo-xiang", "kind": "interpreter", "community": "ic-guoxiang", "name_zh": "郭象（約 252–312）"},
    {"id": "ic-yangliang", "kind": "interpretive_community", "name_zh": "楊倞《荀子注》（唐）", "name_en": "Yang Liang's commentary on the Xunzi"},
    {"id": "yang-liang", "kind": "interpreter", "community": "ic-yangliang", "name_zh": "楊倞（唐）"},
    {"id": "ic-zhengxuan", "kind": "interpretive_community", "school": "hanwei-guzhu", "name_zh": "鄭玄注（東漢）", "name_en": "Zheng Xuan's commentaries"},
    {"id": "zheng-xuan", "kind": "interpreter", "community": "ic-zhengxuan", "name_zh": "鄭玄（127–200）"},
    {"id": "ic-vyasa-yogabhasya", "kind": "interpretive_community", "name_zh": "《瑜伽經》毘耶娑注（Yogabhāṣya）", "name_en": "Vyāsa's Yogabhāṣya"},
    {"id": "vyasa", "kind": "interpreter", "community": "ic-vyasa-yogabhasya", "name_zh": "毘耶娑（Vyāsa，《瑜伽經注》作者，約 4–5 世紀）"},
    {"id": "ic-westminster", "kind": "interpretive_community", "branch": "reformed", "name_zh": "西敏信仰準則（1647–48，改革宗／長老會）", "name_en": "Westminster Standards (Reformed/Presbyterian)"},
    {"id": "westminster-assembly", "kind": "interpreter", "community": "ic-westminster", "name_zh": "西敏會議（Westminster Assembly）"},
    {"id": "ic-luther-catechism", "kind": "interpretive_community", "branch": "lutheranism", "name_zh": "路德《小教理問答》（1529）", "name_en": "Luther's Small Catechism"},
    {"id": "luther-sc", "kind": "interpreter", "community": "ic-luther-catechism", "name_zh": "馬丁・路德《小教理問答》"},
    {"id": "ic-trent-catechism", "kind": "interpretive_community", "branch": "catholicism", "name_zh": "《特利騰大公會議教理》（羅馬教理，1566）", "name_en": "Roman Catechism (Council of Trent)"},
    {"id": "trent-catechism", "kind": "interpreter", "community": "ic-trent-catechism", "name_zh": "《羅馬教理》（特利騰大公會議）"},
    {"id": "ic-didache", "kind": "interpretive_community", "branch": "early-church", "name_zh": "《十二使徒遺訓》（約 1–2 世紀）", "name_en": "Didache community"},
    {"id": "didache-author", "kind": "interpreter", "community": "ic-didache", "name_zh": "《十二使徒遺訓》作者（不詳）"},
    {"id": "ic-chrysostom", "kind": "interpretive_community", "branch": "early-church", "name_zh": "金口若望（安提阿釋經傳統）", "name_en": "John Chrysostom (Antiochene exegesis)"},
    {"id": "chrysostom", "kind": "interpreter", "community": "ic-chrysostom", "name_zh": "金口若望（約 347–407）"},
    {"id": "ic-wesleyan", "kind": "interpretive_community", "name_zh": "衛斯理循道運動（《總規則》1743）", "name_en": "Wesleyan Methodism (General Rules)"},
    {"id": "john-wesley", "kind": "interpreter", "community": "ic-wesleyan", "name_zh": "約翰・衛斯理（1703–1791）"},
    {"id": "ic-xiaojing-yuzhu", "kind": "interpretive_community", "name_zh": "唐玄宗《孝經》御注", "name_en": "Tang Xuanzong's imperial commentary on the Xiaojing"},
    {"id": "tang-xuanzong", "kind": "interpreter", "community": "ic-xiaojing-yuzhu", "name_zh": "唐玄宗（685–762）"},
]


def main():
    doc = json.loads(REG.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in doc["entities"]}
    added = updated = 0
    for ent in ENTITIES:
        if ent["id"] in by_id:
            cur = by_id[ent["id"]]
            for k, v in ent.items():
                if k not in cur or (k in ("comparison_system", "sort") and cur[k] != v):
                    cur[k] = v
                    updated += 1
        else:
            doc["entities"].append(dict(ent))
            by_id[ent["id"]] = doc["entities"][-1]
            added += 1
    doc["note"] = (doc["note"].split(" Phase 3:")[0] +
                   " Phase 3: entities with comparison_system=true are the units used for cross-tradition statistics and comparison.")
    REG.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added {added}, updated {updated} fields; {len(doc['entities'])} entities")


if __name__ == "__main__":
    main()

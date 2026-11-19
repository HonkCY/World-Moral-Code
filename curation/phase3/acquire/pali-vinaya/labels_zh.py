"""Traditional-Chinese navigation labels for the Pali Vinaya works (phase 3, group pali-vinaya).

These are curator-written labels (metadata, not text).  Rule names describe the content of each
Pali rule (from its final-ruling wording, the Pali title and Brahmali's English title); usual
Chinese Vinaya terms are used where they exist (波羅夷、僧殘、捨墮、波逸提、悔過、眾學、滅諍,
別住、摩那埵、羯磨 …).  Khandhaka gists summarise the section heading (Pali title, or the
translator's English heading where the Pali has none).
"""

DIV_ZH = {"bu": "比丘戒", "bi": "比丘尼戒"}
WORK_ZH = {"bu": "比丘分別", "bi": "比丘尼分別"}
CLASS_ZH = {"pj": "波羅夷", "ss": "僧殘", "ay": "不定", "np": "捨墮", "pc": "波逸提",
            "pd": "悔過", "sk": "眾學", "as": "滅諍"}
FUNC_ZH = {"origin": "制戒因緣", "rule": "戒條", "analysis": "語釋與犯相", "nonoffence": "不犯",
           "cases": "判例"}

KD_ZH = {1: "大犍度", 2: "布薩犍度", 3: "入雨安居犍度", 4: "自恣犍度", 5: "皮革犍度", 6: "藥犍度",
         7: "迦絺那衣犍度", 8: "衣犍度", 9: "瞻波犍度", 10: "拘睒彌犍度", 11: "羯磨犍度",
         12: "別住犍度", 13: "集犍度", 14: "滅諍犍度", 15: "小事犍度", 16: "臥坐具犍度",
         17: "破僧犍度", 18: "儀法犍度", 19: "遮說戒犍度", 20: "比丘尼犍度", 21: "五百結集犍度",
         22: "七百結集犍度"}

# division class number(s) name
_RULES = """
bu pj 01 不淨行
bu pj 02 不與取
bu pj 03 斷人命
bu pj 04 大妄語（妄稱上人法）
bu ss 01 故出精
bu ss 02 與女人身相觸
bu ss 03 對女人說粗惡語
bu ss 04 向女人讚歎以身供養
bu ss 05 媒合
bu ss 06 無主自乞作小房過量
bu ss 07 有主作大房不令僧指處
bu ss 08 無根波羅夷謗
bu ss 09 假根波羅夷謗
bu ss 10 破僧
bu ss 11 助破僧
bu ss 12 惡性拒諫
bu ss 13 污家擯謗
bu ay 01 屏處與女人坐（不定）
bu ay 02 露處與女人獨坐（不定）
bu np 01 畜長衣過十日
bu np 02 離衣宿
bu np 03 畜非時衣待足過一月
bu np 04 使非親里比丘尼浣故衣
bu np 05 從非親里比丘尼取衣
bu np 06 從非親里居士乞衣
bu np 07 失衣時過量取衣
bu np 08 勸增衣價
bu np 09 勸二家合增衣價
bu np 10 過限催索衣價
bu np 11 雜蠶絲作敷具
bu np 12 純黑羊毛作敷具
bu np 13 黑羊毛過分作敷具
bu np 14 敷具未滿六年更作
bu np 15 作新坐具不貼舊者
bu np 16 自擔羊毛過三由旬
bu np 17 使非親里比丘尼浣染羊毛
bu np 18 受取金銀錢
bu np 19 以金錢交易
bu np 20 種種販賣
bu np 21 畜長鉢過十日
bu np 22 鉢未滿五綴更乞新鉢
bu np 23 畜五種藥過七日
bu np 24 非時求作雨浴衣
bu np 25 與衣後瞋恚奪回
bu np 26 自乞縷使非親里織師織衣
bu np 27 勸織師增好衣
bu np 28 急施衣過時畜
bu np 29 阿蘭若有難處離衣過六夜
bu np 30 迴僧物入己
bu pc 01 妄語
bu pc 02 罵詈
bu pc 03 兩舌
bu pc 04 與未受具者逐句誦法
bu pc 05 與未受具者同宿過限
bu pc 06 與女人同宿
bu pc 07 為女人說法過限
bu pc 08 向未受具者說實得上人法
bu pc 09 向未受具者說比丘粗罪
bu pc 10 掘地
bu pc 11 傷害草木
bu pc 12 異語迴避
bu pc 13 譏嫌僧差執事
bu pc 14 僧物敷露地不收
bu pc 15 房中敷僧臥具不收
bu pc 16 強擠他比丘臥處
bu pc 17 瞋恚牽出比丘
bu pc 18 閣上坐脫腳床
bu pc 19 作大房覆苫過度
bu pc 20 以有蟲水澆灌
bu pc 21 未受僧差教誡比丘尼
bu pc 22 日沒後教誡比丘尼
bu pc 23 至比丘尼住處教誡
bu pc 24 謗教誡比丘為利養
bu pc 25 與非親里比丘尼衣
bu pc 26 為非親里比丘尼縫衣
bu pc 27 與比丘尼約同道行
bu pc 28 與比丘尼約同乘船
bu pc 29 食比丘尼勸化所得食
bu pc 30 與比丘尼獨坐
bu pc 31 施一食處過受
bu pc 32 別眾食
bu pc 33 展轉食
bu pc 34 受糕餅過三鉢
bu pc 35 足食後更食
bu pc 36 勸足食比丘更食
bu pc 37 非時食
bu pc 38 食殘宿食
bu pc 39 無病乞美食
bu pc 40 食未受食
bu pc 41 親手與外道食
bu pc 42 驅遣他比丘
bu pc 43 入夫婦家強坐
bu pc 44 與女人屏處坐
bu pc 45 與女人獨坐
bu pc 46 食前食後不囑授而訪俗家
bu pc 47 過受四月藥請
bu pc 48 往觀軍陣
bu pc 49 軍中宿過三夜
bu pc 50 觀軍隊演戰
bu pc 51 飲酒
bu pc 52 以指擊攊
bu pc 53 水中嬉戲
bu pc 54 不恭敬
bu pc 55 恐嚇比丘
bu pc 56 無病為取暖然火
bu pc 57 半月內過浴
bu pc 58 新衣不作壞色點淨
bu pc 59 淨施衣未捨而用
bu pc 60 藏他比丘衣鉢
bu pc 61 故斷畜生命
bu pc 62 受用有蟲水
bu pc 63 重翻已滅諍事
bu pc 64 覆藏他比丘粗罪
bu pc 65 為未滿二十歲者授具足戒
bu pc 66 與賊伴約同行
bu pc 67 與女人約同道行
bu pc 68 惡見不捨（阿梨吒）
bu pc 69 與被舉比丘共住
bu pc 70 收容被擯惡見沙彌
bu pc 71 如法諫時推託不受
bu pc 72 輕毀學處
bu pc 73 誦戒時佯作不知
bu pc 74 瞋打比丘
bu pc 75 瞋恚舉手擬打比丘
bu pc 76 無根僧殘謗
bu pc 77 故令比丘生疑悔
bu pc 78 竊聽諍論比丘
bu pc 79 與欲後呵羯磨
bu pc 80 僧斷事時不與欲而去
bu pc 81 同羯磨分衣後譏嫌
bu pc 82 迴僧物與個人
bu pc 83 未通報入王宮
bu pc 84 捉持寶物
bu pc 85 非時入村不囑授
bu pc 86 以骨牙角作針筒
bu pc 87 作床座足過量
bu pc 88 以綿絮貯床座
bu pc 89 作坐具過量
bu pc 90 作覆瘡衣過量
bu pc 91 作雨浴衣過量
bu pc 92 作衣與佛衣等量
bu pd 01 在俗家從非親里比丘尼受食
bu pd 02 食時比丘尼指授而不呵止
bu pd 03 於學家受食
bu pd 04 阿蘭若有難處受食
bu sk 01 齊整著下衣
bu sk 02 齊整披上衣
bu sk 03 善覆身行於俗家
bu sk 04 善覆身坐於俗家
bu sk 05 善攝威儀行於俗家
bu sk 06 善攝威儀坐於俗家
bu sk 07 低目行於俗家
bu sk 08 低目坐於俗家
bu sk 09 不掀衣行於俗家
bu sk 10 不掀衣坐於俗家
bu sk 11 不高聲笑行於俗家
bu sk 12 不高聲笑坐於俗家
bu sk 13 低聲行於俗家
bu sk 14 低聲坐於俗家
bu sk 15 不搖身行於俗家
bu sk 16 不搖身坐於俗家
bu sk 17 不掉臂行於俗家
bu sk 18 不掉臂坐於俗家
bu sk 19 不搖頭行於俗家
bu sk 20 不搖頭坐於俗家
bu sk 21 不叉腰行於俗家
bu sk 22 不叉腰坐於俗家
bu sk 23 不覆頭行於俗家
bu sk 24 不覆頭坐於俗家
bu sk 25 不蹲踞行於俗家
bu sk 26 不抱膝坐於俗家
bu sk 27 恭敬受食
bu sk 28 注意鉢受食
bu sk 29 受食羹飯相稱
bu sk 30 受食平鉢
bu sk 31 恭敬食
bu sk 32 注意鉢食
bu sk 33 次第食
bu sk 34 羹飯相稱食
bu sk 35 不從頂上壓取飯食
bu sk 36 不以飯覆羹希更得
bu sk 37 無病不為己索羹飯
bu sk 38 不嫌視他人鉢
bu sk 39 不作過大飯摶
bu sk 40 作圓整飯摶
bu sk 41 飯摶未至不張口
bu sk 42 食時不以全手入口
bu sk 43 口含食不語
bu sk 44 不拋擲飯摶食
bu sk 45 不咬斷飯摶食
bu sk 46 不脹頰食
bu sk 47 不振手食
bu sk 48 不散落飯粒食
bu sk 49 不吐舌食
bu sk 50 不作咀嚼聲食
bu sk 51 不作吸食聲
bu sk 52 不舐手食
bu sk 53 不舐鉢食
bu sk 54 不舐唇食
bu sk 55 不以污手受水瓶
bu sk 56 不於俗家棄有飯粒之洗鉢水
bu sk 57 不為持傘者說法
bu sk 58 不為持杖者說法
bu sk 59 不為持刀者說法
bu sk 60 不為持兵器者說法
bu sk 61 不為著屐者說法
bu sk 62 不為著鞋者說法
bu sk 63 不為乘車者說法
bu sk 64 不為臥者說法
bu sk 65 不為抱膝坐者說法
bu sk 66 不為纏頭者說法
bu sk 67 不為覆頭者說法
bu sk 68 己坐地不為坐座者說法
bu sk 69 己坐低座不為坐高座者說法
bu sk 70 己立不為坐者說法
bu sk 71 己在後行不為前行者說法
bu sk 72 己行道旁不為行道中者說法
bu sk 73 無病不立大小便
bu sk 74 無病不於青草上大小便涕唾
bu sk 75 無病不於水中大小便涕唾
bu as 01-07 七滅諍法
bi pj 05 與男子摩觸
bi pj 06 覆藏他比丘尼重罪
bi pj 07 隨順被舉比丘
bi pj 08 八事成重
bi ss 01 與人訴訟
bi ss 02 度女賊出家
bi ss 03 獨行獨宿
bi ss 04 未經僧許為被舉尼解罪
bi ss 05 從染心男子受食
bi ss 06 勸他尼受染心男子食
bi ss 10 瞋恚揚言捨三寶與學處
bi ss 11 諍事後謗僧有偏
bi ss 12 比丘尼相親近覆罪
bi ss 13 勸比丘尼相親近住
bi np 01 積蓄鉢
bi np 02 非時衣作時衣分
bi np 03 貿易衣後奪回
bi np 04 索此更索彼
bi np 05 易此更易彼
bi np 06 迴換僧之指定物
bi np 07 迴換僧之指定物（乞得者）
bi np 08 迴換眾之指定物
bi np 09 迴換眾之指定物（乞得者）
bi np 10 迴換個人指定物（乞得者）
bi np 11 換取貴重厚披衣過價
bi np 12 換取貴重薄披衣過價
bi pc 01 食蒜
bi pc 02 剃除隱處毛
bi pc 03 拍擊隱處
bi pc 04 用樹膠生支
bi pc 05 洗淨過二指節
bi pc 06 比丘食時持水扇侍候
bi pc 07 乞生穀
bi pc 08 牆外棄不淨物
bi pc 09 青草上棄不淨物
bi pc 10 觀歌舞伎樂
bi pc 11 夜暗中與男子獨立共語
bi pc 12 屏處與男子獨立共語
bi pc 13 露處與男子獨立共語
bi pc 14 街巷與男子耳語並遣伴
bi pc 15 食前入俗家不辭而去
bi pc 16 食後入俗家不請而坐臥
bi pc 17 不請主人而敷臥具
bi pc 18 誤解不審而嫌責他人
bi pc 19 以地獄或梵行咒己咒他
bi pc 20 自打啼哭
bi pc 21 裸身洗浴
bi pc 22 作浴衣過量
bi pc 23 拆衣不縫過限
bi pc 24 過五日不晾曬衣
bi pc 25 著借來之衣
bi pc 26 障礙僧眾得衣
bi pc 27 遮如法分衣
bi pc 28 以沙門衣與俗人外道
bi pc 29 因不確定之望令衣時空過
bi pc 30 遮如法捨迦絺那衣
bi pc 31 二尼同床臥
bi pc 32 二尼同褥共被臥
bi pc 33 故令比丘尼不安
bi pc 34 弟子病不看護
bi pc 35 瞋恚逐比丘尼出房
bi pc 36 與俗人相親近不捨
bi pc 37 國內有難處無伴遊行
bi pc 38 國外有難處無伴遊行
bi pc 39 雨安居中遊行
bi pc 40 安居竟不遊行
bi pc 41 往觀王宮園林
bi pc 42 用高廣大床
bi pc 43 紡線
bi pc 44 為俗人作事
bi pc 45 受請滅諍而不滅
bi pc 46 親手以食與俗人外道
bi pc 47 不捨公用衣
bi pc 48 不捨住處而遊行
bi pc 49 學習世俗技藝
bi pc 50 教授世俗技藝
bi pc 51 不白而入比丘寺
bi pc 52 罵詈比丘
bi pc 53 瞋罵尼眾
bi pc 54 受請足食後更食
bi pc 55 慳護施主家
bi pc 56 無比丘處安居
bi pc 57 安居竟不於二部僧中自恣
bi pc 58 不往受教誡及僧集
bi pc 59 半月不請問布薩與教誡
bi pc 60 隱處瘡癤使男子治
bi pc 61 度懷孕婦女受具
bi pc 62 度哺乳婦女受具
bi pc 63 度未學六法式叉摩那受具
bi pc 64 度僧未許之式叉摩那受具
bi pc 65 度未滿十二歲已嫁女受具
bi pc 66 度未學六法已嫁女受具
bi pc 67 度僧未許之已嫁女受具
bi pc 68 度弟子後二年不教導
bi pc 69 不隨侍和尚尼二年
bi pc 70 度弟子後不令遠離
bi pc 71 度未滿二十歲童女受具
bi pc 72 度未學六法童女受具
bi pc 73 度僧未許之童女受具
bi pc 74 未滿十二夏度人
bi pc 75 滿十二夏未經僧許度人
bi pc 76 受止度人後譏嫌
bi pc 77 許度式叉摩那而不度
bi pc 78 受式叉摩那侍奉後不度
bi pc 79 度與男子交往難共住者
bi pc 80 未得父母夫主許可而度
bi pc 81 所與之欲失效後度人
bi pc 82 每年度人
bi pc 83 一年度二人
bi pc 84 無病用傘與鞋
bi pc 85 無病乘車
bi pc 86 著腰飾
bi pc 87 著女人飾物
bi pc 88 以香料顏料沐浴
bi pc 89 以香胡麻渣沐浴
bi pc 90 使比丘尼按摩
bi pc 91-93 使式叉摩那、沙彌尼、俗女按摩
bi pc 94 未請許而坐於比丘前
bi pc 95 未得許可而問比丘
bi pc 96 不著覆胸衣入村
bi pd 01 乞酥食
bi pd 02-08 乞油、蜜、糖、魚、肉、乳、酪食
bi sk 01 齊整著下衣
bi sk 75 無病不於水中大小便涕唾
bi as 01-07 七滅諍法
"""

RULES: dict[tuple[str, str, str], str] = {}
for _ln in _RULES.strip().splitlines():
    _d, _c, _n, _name = _ln.split(" ", 3)
    RULES[(_d, _c, _n)] = _name

# Khandhaka number | heading as printed in the text (Pali, or the translator's English heading) | gist
_KD = """
1|1. Bodhikathā|菩提樹下
1|2. Ajapālakathā|阿闍波羅榕樹下
1|3. Mucalindakathā|目真鄰陀樹下
1|4. Rājāyatanakathā|羅闍耶他那樹下
1|5. Brahmayācanakathā|梵天勸請
1|6. Pañcavaggiyakathā|五比丘（初轉法輪）
1|7. Pabbajjākathā|出家
1|8. Mārakathā|魔羅
1|9. Pabbajjūpasampadākathā|出家與受具足戒
1|10. Dutiyamārakathā|第二次魔羅
1|11. Bhaddavaggiyavatthu|賢群青年
1|12. Uruvelapāṭihāriyakathā|優樓頻螺的神變
1|13. Bimbisārasamāgamakathā|會見頻婆娑羅王
1|14. Sāriputtamoggallānapabbajjākathā|舍利弗、目犍連出家
1|14.1. Abhiññātānaṁpabbajjā|知名者出家
1|15. Upajjhāyavattakathā|對和尚的儀法
1|16. Saddhivihārikavattakathā|對共住弟子的儀法
1|17. Paṇāmitakathā|驅出弟子
1|18. Ācariyavattakathā|對阿闍梨的儀法
1|Meals and almsround|飲食與托鉢
1|19. Antevāsikavattakathā|對近住弟子的儀法
1|20. Paṇāmanākhamāpanā|被驅出者請求原諒
1|21. Bālaabyattavatthu|愚昧無能者
1|22. Nissayapaṭippassaddhikathā|依止的解除
1|24. Upasampādetabbachakka|授具足戒者應具六法
1|25. Aññatitthiyapubbakathā|曾為外道者
1|26. Pañcābādhavatthu|五種病者
1|27. Rājabhaṭavatthu|王臣
1|28. Aṅgulimālacoravatthu|盜賊鴦掘摩羅
1|29. Kārabhedakacoravatthu|越獄之賊
1|30. Likhitakacoravatthu|被通緝之賊
1|31. Kasāhatavatthu|受鞭刑者
1|32. Lakkhaṇāhatavatthu|受烙印者
1|33. Iṇāyikavatthu|負債者
1|34. Dāsavatthu|奴隸
1|35. Kammārabhaṇḍuvatthu|禿頭鐵匠
1|36. Upālidārakavatthu|童子優波離
1|37. Ahivātakarogavatthu|瘟疫
1|38. Kaṇṭakavatthu|犍陀迦
1|39. Āhundarikavatthu|地方無比丘遊化
1|41. Rāhulavatthu|羅睺羅
1|42. Sikkhāpadakathā|沙彌學處
1|43. Daṇḍakammavatthu|處罰沙彌
1|44. Anāpucchāvaraṇavatthu|未問和尚而禁約沙彌
1|45. Apalāḷanavatthu|誘走他人弟子
1|46. Kaṇṭakasāmaṇeravatthu|沙彌犍陀迦
1|47. Paṇḍakavatthu|黃門（般荼迦）
1|48. Theyyasaṁvāsakavatthu|賊住（冒充比丘）
1|49. Tiracchānagatavatthu|畜生（龍）
1|50. Mātughātakavatthu|殺母者
1|51. Pitughātakavatthu|殺父者
1|52. Arahantaghātakavatthu|殺阿羅漢者
1|53. Bhikkhunidūsakavatthu|污比丘尼者
1|54. Ubhatobyañjanakavatthu|二形人
1|55. Anupajjhāyakādivatthu|無和尚者等
1|56. Apattakādivatthu|無鉢者等
1|57. Napabbājetabbadvattiṁsavāra|不應度出家三十二種人
1|58. Alajjīnissayavatthu|依止無慚者
1|59. Gamikādinissayavatthu|旅行者等的依止
1|60. Gottenaanussāvanānujānana|許以姓氏唱說
1|62. Gabbhavīsūpasampadānujānana|許以入胎起算滿二十受具
1|63. Upasampadāvidhi|受具足戒的程序
1|64. Cattāronissaya|四依
1|65. Cattāriakaraṇīya|四不應作
1|66. Āpattiyāadassaneukkhittakavatthu|不見罪被舉者
2|1. Sannipātānujānana|許集會
2|2. Pātimokkhuddesānujānana|許誦波羅提木叉
2|3. Mahākappinavatthu|摩訶劫賓那
2|4. Sīmānujānana|許結界
2|5. Uposathāgārakathā|布薩堂
2|6. Uposathappamukhānujānana|許布薩堂前庭
2|7. Avippavāsasīmānujānana|許不離衣界
2|9. Gāmasīmādi|村落界等
2|10. Uposathabhedādi|布薩的種類等
2|11. Saṅkhittena pātimokkhuddesādi|略誦波羅提木叉等
2|14. Codanākathā|舉罪
2|16. Pātimokkhuddesakaajjhesanādi|請誦戒者等
2|17. Pakkhagaṇanādiuggahaṇānujānana|許學習計算半月日數等
2|18. Pubbakaraṇānujānana|許布薩前的準備事務
2|19. Disaṅgamikādivatthu|往他方者等
2|20. Pārisuddhidānakathā|與清淨
2|21. Chandadānakathā|與欲
2|22. Ñātakādiggahaṇakathā|被親族等拘留
2|23. Ummattakasammuti|癲狂者的同意羯磨
2|24. Saṅghuposathādippabheda|僧布薩等的種類
2|25. Āpattipaṭikammavidhi|懺罪的程序
2|28. Anāpattipannarasaka|無犯十五事
2|29. Vaggāvaggasaññipannarasaka|知別眾而行十五事
2|30. Vematikapannarasaka|有疑十五事
2|31. Kukkuccapakatapannarasaka|有悔十五事
2|32. Bhedapurekkhārapannarasaka|意圖破僧十五事
2|33. Sīmokkantikapeyyāla|入界的反覆系列
2|34. Liṅgādidassana|見常住比丘之跡象等
2|36. Nagantabbavāra|布薩日不應前往之處
2|38. Vajjanīyapuggalasandassana|應迴避之人
3|1. Vassūpanāyikānujānana|許入雨安居
3|2. Vassānecārikāpaṭikkhepādi|禁止雨季遊行等
3|3. Sattāhakaraṇīyānujānana|許因事外出七日
3|4. Pañcannaṁappahitepianujānana|許未受請亦往五種人處
3|5. Sattannaṁappahitepianujānana|許未受請亦往七種人處
3|6. Pahiteyevaanujānana|許受請方往
3|7. Antarāyeanāpattivassacchedavāra|有難時中斷安居無犯
3|8. Saṅghabhedeanāpattivassacchedavāra|僧破時中斷安居無犯
3|9. Vajādīsuvassūpagamana|於牧牛處等入安居
3|11. Adhammikakatikā|非法約定
3|12. Paṭissavadukkaṭāpatti|違背承諾的惡作罪
4|1. Aphāsukavihāra|不安樂住（默然安居）
4|2. Pavāraṇābheda|自恣的種類
4|4. Ñātakādiggahaṇakathā|被親族等拘留
4|5. Saṅghapavāraṇādippabheda|僧自恣等的種類
4|6. Āpattipaṭikammavidhi|懺罪的程序
4|9. Anāpattipannarasaka|無犯十五事
4|10. Vaggāvaggasaññipannarasaka|知別眾而行十五事
4|11. Vematikapannarasaka|有疑十五事
4|12. Kukkuccapakatapannarasaka|有悔十五事
4|13. Bhedapurekkhārapannarasaka|意圖破僧十五事
4|14. Sīmokkantikapeyyāla|入界的反覆系列
4|15. Divasanānatta|日期不同
4|20. Vajjanīyapuggalasandassana|應迴避之人
4|21. Dvevācikādipavāraṇā|二語自恣等
4|22. Pavāraṇāṭhapana|遮自恣
4|25. Bhaṇḍanakārakavatthu|鬥諍者
4|26. Pavāraṇāsaṅgaha|延後自恣的約定
5|1. Soṇakoḷivisavatthu|二十億耳
5|3. Sabbanīlikādipaṭikkhepa|禁止全藍色的鞋等
5|4. Omukkaguṇaṅguṇūpāhanānujānana|許穿舊的多層底鞋
5|5. Ajjhārāmeupāhanapaṭikkhepa|禁止寺內穿鞋
5|6. Kaṭṭhapādukādipaṭikkhepa|禁止木屐等
5|7. Yānādipaṭikkhepa|禁止乘車等
5|8. Uccāsayanamahāsayanapaṭikkhepa|禁止高廣大床
5|10. Gihivikatānuññātādi|許用俗人所設之物等
5|11. Soṇakuṭikaṇṇavatthu|億耳
6|1. Pañcabhesajjakathā|五種藥
6|2. Mūlādibhesajjakathā|根藥等
6|Allowable medical equipment and more|可用的醫療器具等
6|Allowable medical treatments and more|可用的療法等
6|3. Pilindavacchavatthu|畢陵伽婆蹉
6|4. Guḷādianujānana|許糖等
6|5. Antovuṭṭhādipaṭikkhepakathā|禁止室內貯藏等
6|6. Uggahitapaṭiggahaṇa|自取之物再受
6|7. Paṭiggahitādianujānana|許已受之物等
6|8. Satthakammapaṭikkhepakathā|禁止外科手術
6|9. Manussamaṁsapaṭikkhepakathā|禁食人肉等
6|11. Yāgumadhugoḷakānujānana|許粥與蜜丸
6|12. Taruṇapasannamahāmattavatthu|新信大臣
6|13. Belaṭṭhakaccānavatthu|毘羅吒迦旃延
6|14. Pāṭaligāmavatthu|波吒釐村
6|16. Koṭigāmesaccakathā|拘利村說四聖諦
6|17. Ambapālīvatthu|菴婆波利與離車族
6|19. Sīhasenāpativatthu|師子將軍
6|20. Kappiyabhūmianujānana|許淨地（食物貯存處）
6|21. Meṇḍakagahapativatthu|門達迦居士
6|23. Keṇiyajaṭilavatthu|結髮行者計尼耶
6|24. Rojamallavatthu|末羅族盧闍
6|25. Vuḍḍhapabbajitavatthu|老年出家者
6|26. Catumahāpadesakathā|四大教法（判定可否的原則）
7|1. Kathinānujānana|許迦絺那衣
7|2. Ādāyasattaka|持衣離寺七事
7|3. Samādāyasattaka|攜衣離寺七事
7|4. Ādāyachakka|持衣離寺六事
7|5. Samādāyachakka|攜衣離寺六事
7|6. Ādāyapannarasaka|持衣離寺十五事
7|7. Samādāyapannarasakādi|攜衣離寺十五事等
7|9. Anāsādoḷasaka|得衣不如所期十二事
7|10. Āsādoḷasaka|得衣如所期十二事
7|11. Karaṇīyadoḷasaka|因事離寺十二事
7|12. Apavilāyananavaka|未分得衣九事
7|13. Phāsuvihārapañcaka|為安樂住離寺五事
7|14. Palibodhāpalibodhakathā|障礙與障礙的解除
8|1. Jīvakavatthu|耆婆
8|10. Kambalānujānanādikathā|許毛毯等
8|11. Paṁsukūlapariyesanakathā|尋求糞掃衣
8|12. Cīvarapaṭiggāhakasammutikathā|差受衣人
8|13. Bhaṇḍāgārasammutiādikathā|差庫房等
8|The distribution of robe-cloth|分衣
8|14. Cīvararajanakathā|染衣
8|15. Chinnakacīvarānujānana|許割截衣
8|16. Ticīvarānujānana|許三衣
8|17. Atirekacīvarakathā|長衣
8|18. Visākhāvatthu|毘舍佉
8|19. Nisīdanādianujānana|許坐具等
8|20. Pacchimavikappanupagacīvarādikathā|可作淨施的最小衣量等
8|21. Saṅghikacīvaruppādakathā|施僧之衣
8|22. Upanandasakyaputtavatthu|釋子優波難陀
8|23. Gilānavatthukathā|病比丘
8|24. Matasantakakathā|亡比丘的遺物
8|25. Naggiyapaṭikkhepakathā|禁止裸形
8|27. Sabbanīlakādipaṭikkhepakathā|禁止全藍色衣等
8|28. Vassaṁvuṭṭhānaṁanuppannacīvarakathā|安居後尚未得到的衣
8|30. Duggahitasuggahitādikathā|誤取與正取等
8|31. Aṭṭhacīvaramātikā|施衣八事
9|1. Kassapagottabhikkhuvatthu|迦葉姓比丘
9|2. Adhammenavaggādikammakathā|非法別眾等羯磨
9|3. Ñattivipannakammādikathā|白不具足的羯磨等
9|4. Catuvaggakaraṇādikathā|四人眾所能作的羯磨等
9|7. Adhammakammādikathā|非法羯磨等
9|8. Upālipucchākathā|優波離問
9|9. Tajjanīyakammakathā|呵責羯磨
10|1. Kosambakavivādakathā|拘睒彌諍事
10|2. Dīghāvuvatthu|長生王子
10|3. Bālakaloṇakagamanakathā|往婆羅迦樓那迦村
10|6. Aṭṭhārasavatthukathā|十八事
10|9. Upālisaṅghasāmaggīpucchā|優波離問僧和合
11|1. Tajjanīyakamma|呵責羯磨
11|1.1. Adhammakammadvādasaka|非法羯磨十二事
11|1.2. Dhammakammadvādasaka|如法羯磨十二事
11|1.3. Ākaṅkhamānachakka|「若欲」六事
11|1.4. Aṭṭhārasavatta|十八種應行儀法
11|1.5. Nappaṭippassambhetabbaaṭṭhārasaka|不應解除十八事
11|1.6. Paṭippassambhetabbaaṭṭhārasaka|應解除十八事
11|2. Niyassakamma|依止羯磨
11|2.1. Adhammakammadvādasaka|非法羯磨十二事
11|2.5. Nappaṭippassambhetabbaaṭṭhārasaka|不應解除十八事
11|3. Pabbājanīyakamma|驅出羯磨
11|3.1. Adhammakammadvādasaka|非法羯磨十二事
11|3.4. Aṭṭhārasavatta|十八種應行儀法
11|3.5. Nappaṭippassambhetabbaaṭṭhārasaka|不應解除十八事
11|4. Paṭisāraṇīyakamma|下意羯磨（向俗人和解）
11|4.1. Adhammakammadvādasaka|非法羯磨十二事
11|4.3. Ākaṅkhamānacatukka|「若欲」四事
11|4.4. Aṭṭhārasavatta|十八種應行儀法
11|4.5. Nappaṭippassambhetabbaaṭṭhārasaka|不應解除十八事
11|5. Āpattiyāadassaneukkhepanīyakamma|不見罪舉罪羯磨
11|5.1. Adhammakammadvādasaka|非法羯磨十二事
11|5.4. Tecattālīsavatta|四十三種應行儀法
11|5.5. Nappaṭippassambhetabbatecattālīsaka|不應解除四十三事
11|5.6. Paṭippassambhetabbatecattālīsaka|應解除四十三事
11|6. Āpattiyāappaṭikammeukkhepanīyakamma|不懺罪舉罪羯磨
11|7. Pāpikāyadiṭṭhiyāappaṭinissagge ukkhepanīyakamma|惡見不捨舉罪羯磨
11|7.1. Adhammakammadvādasaka|非法羯磨十二事
11|7.5. Nappaṭippassambhetabbatecattālīsaka|不應解除四十三事
12|1. Pārivāsikavatta|別住者的儀法
12|Further regulations for probation|別住的其他規定
12|2. Mūlāyapaṭikassanārahavatta|應本日治者的儀法
12|3. Mānattārahavatta|應摩那埵者的儀法
12|4. Mānattacārikavatta|行摩那埵者的儀法
12|Further regulations for the trial period|摩那埵的其他規定
12|5. Abbhānārahavatta|應出罪者的儀法
13|1. Sukkavissaṭṭhi|故出精（僧殘罪的處理）
13|1.2. Appaṭicchannaabbhāna|未覆藏罪的出罪
13|1.3. Ekāhappaṭicchannaparivāsa|覆藏一日的別住
13|1.4. Ekāhappaṭicchannamānatta|覆藏一日的摩那埵
13|1.5. Ekāhappaṭicchannaabbhāna|覆藏一日的出罪
13|1.6. Pañcāhappaṭicchannaparivāsa|覆藏五日的別住
13|1.7. Pārivāsikamūlāyapaṭikassanā|別住者的本日治
13|1.8. Mānattārahamūlāyapaṭikassanā|應摩那埵者的本日治
13|1.9. Tikāpattimānatta|三罪的摩那埵
13|1.10. Mānattacārikamūlāyapaṭikassanā|行摩那埵者的本日治
13|1.11. Abbhānārahamūlāyapaṭikassanā|應出罪者的本日治
13|1.12. Mūlāyapaṭikassitaabbhāna|本日治者的出罪
13|1.13. Pakkhappaṭicchannaparivāsa|覆藏半月的別住
13|1.14. Pakkhapārivāsikamūlāyapaṭikassana|半月別住者的本日治
13|1.16. Mānattārahamūlāyapaṭikassanādi|應摩那埵者的本日治等
13|1.17. Tikāpattimānatta|三罪的摩那埵
13|1.18. Mānattacārikamūlāyapaṭikassanādi|行摩那埵者的本日治等
13|1.19. Abbhānārahamūlāyapaṭikassanādi|應出罪者的本日治等
13|1.20. Pakkhappaṭicchannaabbhāna|覆藏半月的出罪
13|2. Parivāsa|別住
13|2.2. Sabbacirappaṭicchannaagghasamodhāna|依最長覆藏日數合併別住
13|2.3. Dvemāsaparivāsa|兩個月的別住
13|2.4. Dvemāsāparivasitabbavidhi|兩個月別住的程序
13|2.5. Suddhantaparivāsa|清淨邊別住
13|3. Cattālīsaka|四十事
13|4. Chattiṁsaka|三十六事
13|5. Mānattasata|摩那埵百事
13|6. Samūlāyasamodhānaparivāsacatussata|本日治合併別住四百事
13|7. Parimāṇādivāraaṭṭhaka|「有限量」等八事
13|8. Dvebhikkhuvāraekādasaka|二比丘十一事
13|9. Mūlāyaavisuddhinavaka|本日治未清淨九事
13|10. Dutiyanavaka|第二九事
14|1. Sammukhāvinaya|現前毘尼
14|1.1. Kaṇhapakkhanavaka|黑分九事
14|1.2. Sukkapakkhanavaka|白分九事
14|2. Sativinaya|憶念毘尼
14|3. Amūḷhavinaya|不癡毘尼
14|4. Paṭiññātakaraṇa|自言治
14|5. Yebhuyyasikā|多人語（多數決）
14|6. Tassapāpiyasikā|覓罪相
14|6.1. Adhammakammadvādasaka|非法羯磨十二事
14|7. Tiṇavatthāraka|草覆地
14|8. Adhikaraṇa|四種諍事
15|Bathing|洗浴
15|Personal beautification|裝飾打扮
15|Entertainment, etc.|娛樂等
15|Fruit|果實
15|Protection|護身（對蛇族修慈心等）
15|Bowls|鉢
15|Robe making|作衣
15|Various allowable requisites|各種可用資具
15|Buildings|建築
15|Wells|井
15|Other structures|其他設施
15|Various regulations on proper conduct and allowable requisites|各種儀法與資具規定
15|Overturning the bowl|覆鉢（拒受供養）
15|Stepping on cloth|踐踏布
15|More regulations on proper conduct and allowable requisites.|更多儀法與資具規定
15|Carrying nets and staffs, etc.|攜網袋與杖等
15|Personal grooming|修飾身體
15|More regulations on proper conduct and allowable requisites|更多儀法與資具規定
15|Teaching, etc.|說法的語言等
15|Restrooms|廁所
15|Even more regulations on proper conduct and allowable requisites|再補儀法與資具規定
16|1.1. Vihārānujānana|許住處
16|1.2. Mañcapīṭhādianujānana|許床座等
16|1.3. Setavaṇṇādianujānana|許白色塗壁等
16|2.1. Anāthapiṇḍikavatthu|給孤獨長者
16|2.2. Navakammadāna|委派營造
16|2.3. Aggāsanādianujānana|最上座等
16|2.5. Āsanappaṭibāhanapaṭikkhepa|禁止預佔座位
16|2.6. Gihivikataanujānana|許用俗人所設之物
16|2.7. Jetavanavihārānumodanā|祇園精舍的隨喜
16|2.8. Āsanappaṭibāhanādi|預佔座位等
16|2.9. Senāsanaggāhāpakasammuti|差分配臥坐具人
16|The third section for recitation|第三誦分
16|3.1. Avissajjiyavatthu|不可捨之物
16|3.2. Avebhaṅgiyavatthu|不可分之物
16|3.3. Navakammadānakathā|委派營造
16|3.4. Aññatraparibhogapaṭikkhepādi|禁止移作他處使用等
16|3.5. Saṅghabhattādianujānana|許僧食等
17|1.1 Chasakyapabbajjākathā|六釋子出家
17|1.2. Devadattavatthu|提婆達多
17|2.1. Pakāsanīyakamma|公告羯磨
17|3.1. Saṅghabhedakathā|破僧
17|3.2. Upālipañhā|優波離問
18|1. Āgantukavattakathā|客比丘的儀法
18|2. Āvāsikavattakathā|常住比丘的儀法
18|3. Gamikavattakathā|遠行比丘的儀法
18|4. Anumodanavattakathā|隨喜的儀法
18|6. Piṇḍacārikavattakathā|托鉢者的儀法
18|7. Āraññikavattakathā|阿蘭若住者的儀法
18|8. Senāsanavattakathā|臥坐具的儀法
18|9. Jantāgharavattakathā|浴室的儀法
18|10. Vaccakuṭivattakathā|廁所的儀法
18|11. Upajjhāyavattakathā|對和尚的儀法
18|12. Saddhivihārikavattakathā|對共住弟子的儀法
19|1. Pātimokkhuddesayācana|請誦波羅提木叉
19|4. Pātimokkhasavanāraha|應聽波羅提木叉者
19|5. Dhammikādhammikapātimokkhaṭṭhapana|如法與非法的遮說戒
19|7. Attādānaaṅga|提起諍事應具的條件
19|8. Codakenapaccavekkhitabbadhamma|舉罪者應自省之法
20|1. Mahāpajāpatigotamīvatthu|摩訶波闍波提瞿曇彌
20|3. Bhikkhunīupasampadānujānana|許比丘尼受具足戒
20|Regulations on the instruction|教誡的規定
20|Beautification and indulgence|裝飾與放逸
20|Various rules|各種規定
20|Requisites|資具
20|The ordination ceremony|受具足戒儀式
20|Invitation|自恣
20|Mutual authority between monks and nuns|比丘與比丘尼的相互權限
20|Ordination by messenger|遣使受具足戒
20|Various regulations for nuns|比丘尼的各種規定
21|1. Saṅgītinidāna|結集緣起
22|Why monastics should not accept gold, silver, or money|出家人不應受金銀錢
22|Both sides gathering supporters|雙方召集支持者
"""

KD_GIST: dict[tuple[int, str], str] = {}
for _ln in _KD.strip().splitlines():
    _n, _k, _g = _ln.split("|")
    KD_GIST[(int(_n), _k)] = _g


def rule_name(div: str, cls: str, code: str) -> str:
    try:
        return RULES[(div, cls, code)]
    except KeyError:
        raise KeyError(f"no Chinese rule name for {div} {cls} {code}") from None


def kd_gist(n: int, heading: str) -> str | None:
    return KD_GIST.get((n, heading))

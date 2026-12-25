# My Gospel ｜ 用 Python 讀「道成了肉身」

《培你靈修》 · 2026 年 12 月 25 日 · [約翰福音 1：9–18](https://www.bible.com/zh-TW/bible/46/JHN.1.9-18.CUNP-神)

> 道成了肉身，住在我們中間，充充滿滿地有恩典有真理。我們也見過他的榮光，正是父獨生子的榮光。
>
> —— 約翰福音 1：14（和合本神版）

以前讀到「道成了肉身」，我總是卡在「成了」這兩個字。道（Logos）怎麼會成為一個人？

有一天，我對著麥克風說出想法，AI 就把程式寫好了。按下執行，剛剛只存在腦海裡的東西，竟然出現在螢幕上。我好像懂了一點「神說，要有光，就有了光」。

但讀到約翰福音第一章，這個比喻就遇到了難題。假如我用語音寫出一個世界，我還坐在螢幕前。約翰卻說，**那位創造世界的，竟然也在這個世界裡生活過。**

如果用 Python 寫下這件事，我最想留下這兩行。

```python
from gospel import Human, Logos

logos = Logos()
logos.create("世界")
divinity = logos.divine_nature

jesus = logos.become_flesh()
assert jesus is logos
```

**怎麼跑？** 安裝 [uv](https://docs.astral.sh/uv/getting-started/installation/) 後，依序執行以下指令。[主程式](gospel.py) 和測試只使用 Python 3.9 以上版本的標準函式庫。

```bash
git clone https://github.com/stzengpx/mygospel.git
cd mygospel
uv run gospel.py
uv run python -m unittest -v
```

## 1. 我最喜歡的一行是 `return self`

起初，我想到的寫法是 `jesus = convert_to_human(god)`。可是「轉型」很容易讓我以為，聖子變成人以後，原本的神性就消失了。

再看一次 [`Logos.become_flesh()`](gospel.py) 的實作。

```python
def become_flesh(self) -> "Logos":
    """約 1：14。取了人性，仍是同一位。"""
    self._require(Stage.BEFORE_INCARNATION)
    self.human_nature = HumanNature()
    self.stage = Stage.INCARNATED
    return self
```

這個方法只建立了 `HumanNature`。最後一行把呼叫這個方法的那一位傳回來。現在，`logos` 和 `jesus` 兩個名字指向同一個物件。

| Python 寫法 | 問的是什麼？ |
| --- | --- |
| `a == b` | 按照這個型別的比較規則，兩者相等嗎？ |
| `a is b` | 兩個名字指向同一個物件嗎？ |

在這個模型裡，`Logos` 沒有自訂相等規則，所以兩種比較都會得到 `True`。我刻意選擇 `is`，因為我想問的是「祂還是原來那一位嗎？」

```python
assert jesus.divine_nature is divinity
assert jesus.human_nature is not None
assert jesus.human_nature.sinless
```

神學上說的「一個位格、神人二性」，可以從兩個問題入手。**「是誰？」** 一直是那位聖子。**「祂具有什麼本性？」** 道成肉身的基督有完整的神性，也有完整的人性。

## 2. 使人看見的耶穌，也流過淚

程式裡，`DivineNature` 記下永恆、聖潔、全知、全能、無所不在、愛、恩典與真理。可是，如果我只寫下這些屬性，就讀不到耶穌在井旁走累了，坐下來歇一歇的那一幕。

```python
jesus.hunger()       # 馬太福音 4：2
jesus.grow_tired()   # 約翰福音 4：6

man = Human("生來瞎眼的人", blind=True)
jesus.open_blind_eyes(man)
assert not man.blind
```

到了約翰福音第十一章，耶穌看見馬利亞和旁邊的人哭了。祂問他們把拉撒路安放在哪裡。接著，約翰只寫了四個字。

> 耶穌哭了。 —— 約翰福音 11：35

```python
lazarus = Human("拉撒路", alive=False)
jesus.weep()

assert jesus.human_nature.has_wept
assert not lazarus.alive

jesus.raise_the_dead(lazarus)
assert lazarus.alive
```

如果只為了讓最後一行測試通過，刪掉 `jesus.weep()` 也行。但這樣一來，我會錯過很重要的一件事。**那位有能力使拉撒路走出墳墓的主，也曾站在悲傷的人身旁，和他們一起哭。**

### 程式裡的七個神蹟

以下選自約翰福音和馬可福音。每個方法只記錄經文描述的結果。

| 神蹟 | 方法 | 經文 |
| --- | --- | --- |
| 迦拿婚宴，水變成酒 | `turn_water_into_wine()` | 約 2：1–11 |
| 醫治畢士大池旁的病人 | `heal(person)` | 約 5：1–9 |
| 平靜風浪 | `calm_the_storm()` | 可 4：35–41 |
| 五餅二魚，吃飽後還剩十二籃 | `feed_five_thousand()` | 約 6：1–13 |
| 在海面上行走 | `walk_on_water()` | 約 6：16–21 |
| 使生來瞎眼的人看見 | `open_blind_eyes(person)` | 約 9：1–7 |
| 使拉撒路從死裡復生 | `raise_the_dead(person)` | 約 11：38–44 |

## 3. 復活之後，釘痕還在

約翰福音 19：28–30 記載，耶穌在十字架上說「我渴了」，後來說「成了」，便低下頭，將靈魂交付神了。

```python
jesus.thirst()
print(jesus.die())  # 成了！

assert not jesus.human_nature.alive
assert jesus.divine_nature is divinity
```

第三日，耶穌復活了。後來祂向多馬顯現時，請多馬看祂的手，伸手探入祂的肋旁（約 20：24–29）。這讓我想把釘痕也留在程式裡。

```python
risen = jesus.resurrect()

assert risen is jesus is logos
assert risen.human_nature.alive
assert risen.human_nature.nail_marks
assert risen.human_nature.glorified

risen.ascend()  # 使徒行傳 1：9
assert risen.human_nature is not None
```

拉撒路回到原來會朽壞的生命。基督的復活卻指向不再死亡的生命（羅 6：9）。所以我用 `glorified` 標記這個差別，也在升天之後保留祂的人性。

```mermaid
flowchart TD
    A["太初有道"] --> B["道成肉身"]
    B --> C["與人同住，行神蹟"]
    C --> D["十字架上捨命"]
    D --> E["第三日復活，仍有釘痕"]
    E --> F["升天"]
    classDef eternal fill:#283593,color:#fff,stroke:#9fa8da
    classDef earthly fill:#15554a,color:#fff,stroke:#80cbc4
    classDef cross fill:#46344f,color:#fff,stroke:#ce93d8
    class A,E,F eternal
    class B,C earthly
    class D cross
```

圖上的箭頭表示故事的先後。從第一格到最後一格，主角始終是同一位。

## 4. 這個故事裡，還有一個人

約翰福音 1：9–11 說，真光來到世界，世界卻不認識祂，自己的人也不接待祂。讀到第 12 節，問題忽然落到我身上。**那我呢？**

> 凡接待他的，就是信他名的人，他就賜他們權柄作神的兒女。 —— 約翰福音 1：12

```python
me = Human("我", believes=True)
jesus.receive(me)

assert me.child_of_god  # 約 1：12–13
assert me.eternal_life  # 約 3：16
```

經文裡，是我接待祂，祂賜給我作神兒女的權柄。這裡的 `believes` 表達我的回應，`jesus.receive(me)` 描寫祂接納我。第 13 節提醒我，這個新生命的源頭在神。程式裡的一個布林值，當然無法替人信靠耶穌。

## 5. 恩上加恩

> 從他豐滿的恩典裡，我們都領受了，而且恩上加恩。 —— 約翰福音 1：16

```python
from math import inf

grace = jesus.divine_nature.grace
assert grace - 1 == inf
assert grace - 1_000_000 == inf
```

這裡借用浮點數的無限大，想像一件很安慰人的事。今天別人領受了恩典，輪到我的時候，會不會只剩下一點點？

約翰寫的是「我們都領受了」。

## 程式能說到哪裡？

`Logos()` 有執行的那一刻，約翰筆下的道卻在太初就已經存在。`return self` 可以表達身分的延續，卻無法解釋神如何成為人。測試能檢查程式有沒有照著故事走，信仰的問題仍要回到經文本身。

聖誕節這天，我從「道怎麼成了肉身？」開始，最後停在第 18 節。從來沒有人看見神，子卻將祂表明出來。現在再讀「耶穌哭了」，我多了一個可以慢慢想的問題。

**當我看見耶穌站在拉撒路的墳墓前流淚，我對神多認識了什麼？**

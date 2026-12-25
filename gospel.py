"""《培你靈修》用 Python 讀約翰福音 1：9–18。"""

from dataclasses import dataclass
from enum import Enum, auto
from math import inf
from typing import Optional


class Stage(Enum):
    """敘事進度。每個階段都指向同一位聖子。"""

    BEFORE_INCARNATION = auto()
    INCARNATED = auto()
    CRUCIFIED = auto()
    RESURRECTED = auto()
    ASCENDED = auto()


@dataclass(frozen=True)
class DivineNature:
    eternal: bool = True
    omnipotent: bool = True
    omniscient: bool = True
    omnipresent: bool = True
    holy: bool = True
    truth: bool = True
    love: float = inf
    grace: float = inf


@dataclass
class HumanNature:
    """只記錄故事中幾個片段，並未窮盡人性。"""

    sinless: bool = True
    alive: bool = True
    glorified: bool = False
    nail_marks: bool = False
    has_hungered: bool = False
    has_thirsted: bool = False
    has_grown_tired: bool = False
    has_wept: bool = False


@dataclass
class Human:
    name: str
    believes: bool = False
    child_of_god: bool = False
    eternal_life: bool = False
    blind: bool = False
    sick: bool = False
    alive: bool = True


class Logos:
    """約 1：1–3。程式有起點，永恆的道卻沒有起點。"""

    def __init__(self) -> None:
        self.divine_nature = DivineNature()
        self.human_nature: Optional[HumanNature] = None
        self.stage = Stage.BEFORE_INCARNATION
        self.creation: set[str] = set()

    def _require(self, stage: Stage) -> None:
        if self.stage is not stage:
            raise ValueError(f"Expected {stage.name}, got {self.stage.name}")

    def create(self, thing: str) -> None:
        self.creation.add(thing)

    def become_flesh(self) -> "Logos":
        """約 1：14。取了人性，仍是同一位。"""
        self._require(Stage.BEFORE_INCARNATION)
        self.human_nature = HumanNature()
        self.stage = Stage.INCARNATED
        return self

    def _earthly_life(self) -> HumanNature:
        self._require(Stage.INCARNATED)
        assert self.human_nature is not None
        return self.human_nature

    def hunger(self) -> None:
        self._earthly_life().has_hungered = True  # 太 4：2

    def thirst(self) -> None:
        self._earthly_life().has_thirsted = True  # 約 19：28

    def grow_tired(self) -> None:
        self._earthly_life().has_grown_tired = True  # 約 4：6

    def weep(self) -> None:
        self._earthly_life().has_wept = True  # 約 11：35

    def turn_water_into_wine(self) -> str:
        self._require(Stage.INCARNATED)
        return "酒"  # 約 2：1–11

    def heal(self, person: Human) -> None:
        self._require(Stage.INCARNATED)
        person.sick = False  # 約 5：1–9

    def calm_the_storm(self) -> str:
        self._require(Stage.INCARNATED)
        return "風平浪靜"  # 可 4：35–41

    def feed_five_thousand(self) -> dict[str, int]:
        """約 6：1–13。五餅二魚，男丁約五千。"""
        self._require(Stage.INCARNATED)
        return {"loaves": 5, "fish": 2, "about_men": 5000, "baskets": 12}

    def walk_on_water(self) -> str:
        self._require(Stage.INCARNATED)
        return "在海面上走"  # 約 6：16–21

    def open_blind_eyes(self, person: Human) -> None:
        self._require(Stage.INCARNATED)
        person.blind = False  # 約 9：1–7

    def raise_the_dead(self, person: Human) -> None:
        self._require(Stage.INCARNATED)
        person.alive = True  # 約 11：43–44

    def die(self) -> str:
        """約 19：30。耶穌在十字架上捨命。"""
        human = self._earthly_life()
        human.nail_marks = True
        human.alive = False
        self.stage = Stage.CRUCIFIED
        return "成了！"

    def resurrect(self) -> "Logos":
        """約 20：1–29。復活後仍有釘痕。"""
        self._require(Stage.CRUCIFIED)
        assert self.human_nature is not None
        self.human_nature.alive = True
        self.human_nature.glorified = True
        self.stage = Stage.RESURRECTED
        return self

    def ascend(self) -> "Logos":
        """徒 1：9。升天後仍保有人性。"""
        self._require(Stage.RESURRECTED)
        self.stage = Stage.ASCENDED
        return self

    def receive(self, person: Human) -> None:
        """約 1：12–13、3：16。描寫信靠主的人領受的應許。"""
        if person.believes:
            person.child_of_god = True
            person.eternal_life = True


def main() -> None:
    logos = Logos()
    logos.create("世界")
    jesus = logos.become_flesh()
    print("道成了肉身，住在我們中間。")
    print("jesus is logos →", jesus is logos)

    jesus.hunger()
    print("迦拿的婚宴，水變成了" + jesus.turn_water_into_wine() + "。")
    jesus.grow_tired()
    patient = Human("畢士大池旁的病人", sick=True)
    jesus.heal(patient)
    print(patient.name, "得了醫治。")
    print("耶穌斥責風和海，" + jesus.calm_the_storm() + "。")
    meal = jesus.feed_five_thousand()
    print(f"五餅二魚，眾人吃飽，還剩 {meal['baskets']} 籃。")
    print("門徒看見耶穌" + jesus.walk_on_water() + "。")
    man = Human("生來瞎眼的人", blind=True)
    jesus.open_blind_eyes(man)
    print(man.name, "看見了。")

    lazarus = Human("拉撒路", alive=False)
    jesus.weep()
    print("耶穌哭了。")
    jesus.raise_the_dead(lazarus)
    print("拉撒路從墳墓裡出來了。")

    jesus.thirst()
    print(jesus.die())
    risen = jesus.resurrect()
    print("第三日，耶穌復活了。")
    print("risen is logos →", risen is logos)
    risen.ascend()
    print("耶穌升天。")

    me = Human("我", believes=True)
    jesus.receive(me)
    print("我是神的兒女 →", me.child_of_god)
    print("我有永生 →", me.eternal_life)


if __name__ == "__main__":
    main()

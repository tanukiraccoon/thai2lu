from dataclasses import dataclass
from dataclasses import replace as dc_replace

from .constants import (
    CONSONANT_CLUSTERS,
    FINAL_CONSONANTS,
    INITIAL_CONSONANTS,
    PATTERN,
    TONES_MARK,
    VOWELS,
    ConsonantClass,
)


@dataclass(frozen=True, slots=True)
class IPAComponents:
    initial: str
    cluster: str
    vowel: str
    final: str
    tone: str

    @classmethod
    def parse(cls, ipa: str) -> "IPAComponents":
        match = PATTERN.fullmatch(ipa)

        if not match:
            raise ValueError(f"Unexpected IPA: {ipa}")

        initial, cluster, vowel, final, tone = match.groups()

        return cls(
            initial=initial,
            cluster=cluster or "",
            vowel=vowel,
            final=final or "",
            tone=tone,
        )


class ThaiIPA:
    __slots__ = ("_components", "_ipa")

    def __init__(self, ipa: str):
        self._ipa = ipa
        self._components = IPAComponents.parse(ipa)

    def replace(self, **kwargs) -> "ThaiIPA":
        components = dc_replace(self.components, **kwargs)

        ipa = (
            f"{components.initial}"
            f"{components.cluster}"
            f"{components.vowel}"
            f"{components.final}"
            f"{components.tone}"
        )

        return ThaiIPA(ipa)

    @property
    def ipa(self) -> str:
        return self._ipa

    @property
    def components(self) -> IPAComponents:
        return self._components

    @property
    def initial_en(self) -> str:
        return self.components.initial

    @property
    def cluster_en(self) -> str:
        return self.components.cluster

    @property
    def vowel_en(self) -> str:
        return self.components.vowel

    @property
    def final_en(self) -> str:
        return self.components.final

    @property
    def tone(self) -> str:
        return self.components.tone

    @property
    def is_long(self) -> bool:
        return "ː" in self.vowel_en

    @property
    def is_open(self) -> bool:
        return not self.final_en

    @property
    def is_dead(self) -> bool:
        return self.final_en in {"k", "p", "t", "s"} or (
            not self.is_long and self.is_open
        )

    @property
    def is_mid(self) -> bool:
        return ConsonantClass.MID in INITIAL_CONSONANTS[self.initial_en]

    @property
    def consonant_class(self) -> ConsonantClass:
        if self.is_mid:
            return ConsonantClass.MID

        tone_classes = {
            "1": ConsonantClass.LOW,
            "2": ConsonantClass.HIGH,
            "3": ConsonantClass.LOW,
            "4": ConsonantClass.LOW,
            "5": ConsonantClass.HIGH,
        }

        return tone_classes[self.tone]

    @property
    def initial_th(self) -> str:
        options = INITIAL_CONSONANTS[self.initial_en]
        consonant = options.get(self.consonant_class)

        if consonant is None:
            raise ValueError(f"Invalid initial mapping: {self.ipa}")

        return consonant.thai

    @property
    def cluster_th(self) -> str:
        if not self.cluster_en:
            return ""

        return CONSONANT_CLUSTERS[self.cluster_en].thai

    @property
    def vowel_th(self) -> str:
        if (self.vowel_en, self.final_en) == ("a", "w"):
            return "เอ?า"

        if (self.vowel_en, self.final_en) == ("ɤː", "j"):
            return "เอ?$"

        vowel = VOWELS[self.vowel_en]

        return vowel.open if self.is_open else vowel.closed

    @property
    def final_th(self) -> str:
        if (self.vowel_en, self.final_en) == ("a", "w"):
            return ""

        if not self.final_en:
            return ""

        return FINAL_CONSONANTS[self.final_en].thai

    @property
    def tone_mark(self) -> str:
        if self.is_mid:
            if self.is_dead and self.tone == "2":
                return TONES_MARK["1"]

            return TONES_MARK[self.tone]

        if self.tone == "1":
            return TONES_MARK["1"]

        if self.tone == "2":
            return TONES_MARK["1"] if self.is_dead else TONES_MARK[self.tone]

        if self.tone == "3":
            return TONES_MARK["1"] if self.is_dead and self.is_long else TONES_MARK["2"]

        if self.tone == "4":
            return (
                TONES_MARK["1"]
                if self.is_dead and not self.is_long
                else TONES_MARK["3"]
            )

        if self.tone == "5":
            return TONES_MARK[self.tone] if self.is_dead else TONES_MARK["1"]

        raise ValueError(f"Unexpected tone: {self.tone}")

    @property
    def thai(self) -> str:
        result = f"{self.initial_th}{self.cluster_th}"
        result = self.vowel_th.replace("อ", result, 1)
        result = result.replace("?", self.tone_mark)
        result = result.replace("$", self.final_th)
        return result

    def spell(self) -> str:
        return self.thai

    def __str__(self) -> str:
        return self.thai

    def __repr__(self) -> str:
        return f"ThaiIPA({self.ipa!r})"


from tltk import th2ipa


def th_to_ipa_syllables(text: str) -> list[str]:
    ipa = th2ipa(text)
    ipa = ipa.replace(" <s/>", " ")
    ipa = ipa.replace(".", " ")
    ipa = ipa.replace("-", "")
    return ipa.split()


# ipas = th_to_ipa_syllables(
#     "นายสังฆภัณฑ์ เฮงพิทักษ์ฝั่ง ผู้เฒ่าซึ่งมีอาชีพเป็นฅนขายฃวด ถูกตำรวจปฏิบัติการจับฟ้องศาล ฐานลักนาฬิกาคุณหญิงฉัตรชฎา ฌานสมาธิ"
# )
# for x in ipas:
#     ipa = ThaiIPA(x)

#     print(ipa.ipa)  # klaːn2
#     print(ipa.thai)  # ผลลัพธ์ภาษาไทย
#     print(ipa.spell())  # ผลลัพธ์ภาษาไทย
#     print(str(ipa))  # ผลลัพธ์ภาษาไทย

#     print(ipa.initial_en)
#     print(ipa.cluster_en)
#     print(ipa.vowel_en)
#     print(ipa.final_en)
#     print(ipa.tone)

#     print(ipa.initial_th)
#     print(ipa.cluster_th)
#     print(ipa.vowel_th)
#     print(ipa.final_th)
#     print(ipa.tone_mark)


# print(ipas)
# for x in ipas:
#     ipa1 = ThaiIPA(x)
#     if ipa1.initial_en in {"l", "r"}:
#         ipa1 = ipa1.replace(initial="s", cluster="")
#     else:
#         ipa1 = ipa1.replace(initial="l", cluster="")
#     ipa2 = ThaiIPA(x)
#     if ipa2.vowel_en in {"u", "uː"}:
#         ipa2 = ipa2.replace(vowel="iː") if ipa2.is_long else ipa2.replace(vowel="i")
#     else:
#         ipa2 = ipa2.replace(vowel="uː") if ipa2.is_long else ipa2.replace(vowel="u")
#     print(str(ipa1) + str(ipa2))

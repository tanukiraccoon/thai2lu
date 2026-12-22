import re
from dataclasses import dataclass
from enum import Enum


class ConsonantClass(Enum):
    HIGH = "high"
    MID = "mid"
    LOW = "low"


@dataclass(frozen=True, slots=True)
class Consonant:
    thai: str


@dataclass(frozen=True, slots=True)
class VowelType:
    open: str
    closed: str


INITIAL_CONSONANTS: dict[str, dict[ConsonantClass, Consonant]] = {
    "k": {
        ConsonantClass.MID: Consonant("ก"),
    },
    "c": {
        ConsonantClass.MID: Consonant("จ"),
    },
    "d": {
        ConsonantClass.MID: Consonant("ด"),
    },
    "t": {
        ConsonantClass.MID: Consonant("ต"),
    },
    "b": {
        ConsonantClass.MID: Consonant("บ"),
    },
    "p": {
        ConsonantClass.MID: Consonant("ป"),
    },
    "ʔ": {
        ConsonantClass.MID: Consonant("อ"),
    },
    "pʰ": {
        ConsonantClass.HIGH: Consonant("ผ"),
        ConsonantClass.LOW: Consonant("พ"),
    },
    "f": {
        ConsonantClass.HIGH: Consonant("ฝ"),
        ConsonantClass.LOW: Consonant("ฟ"),
    },
    "tʰ": {
        ConsonantClass.HIGH: Consonant("ถ"),
        ConsonantClass.LOW: Consonant("ท"),
    },
    "kʰ": {
        ConsonantClass.HIGH: Consonant("ข"),
        ConsonantClass.LOW: Consonant("ค"),
    },
    "s": {
        ConsonantClass.HIGH: Consonant("ส"),
        ConsonantClass.LOW: Consonant("ซ"),
    },
    "h": {
        ConsonantClass.HIGH: Consonant("ห"),
        ConsonantClass.LOW: Consonant("ฮ"),
    },
    "cʰ": {
        ConsonantClass.HIGH: Consonant("ฉ"),
        ConsonantClass.LOW: Consonant("ช"),
    },
    "ŋ": {
        ConsonantClass.HIGH: Consonant("หง"),
        ConsonantClass.LOW: Consonant("ง"),
    },
    "j": {
        ConsonantClass.HIGH: Consonant("หย"),
        ConsonantClass.LOW: Consonant("ย"),
    },
    "n": {
        ConsonantClass.HIGH: Consonant("หน"),
        ConsonantClass.LOW: Consonant("น"),
    },
    "w": {
        ConsonantClass.HIGH: Consonant("หว"),
        ConsonantClass.LOW: Consonant("ว"),
    },
    "m": {
        ConsonantClass.HIGH: Consonant("หม"),
        ConsonantClass.LOW: Consonant("ม"),
    },
    "r": {
        ConsonantClass.HIGH: Consonant("หร"),
        ConsonantClass.LOW: Consonant("ร"),
    },
    "l": {
        ConsonantClass.HIGH: Consonant("หล"),
        ConsonantClass.LOW: Consonant("ล"),
    },
}

CONSONANT_CLUSTERS: dict[str, Consonant] = {
    "l": Consonant("ล"),
    "r": Consonant("ร"),
    "w": Consonant("ว"),
}

FINAL_CONSONANTS: dict[str, Consonant] = {
    "j": Consonant("ย"),
    "k": Consonant("ก"),
    "m": Consonant("ม"),
    "n": Consonant("น"),
    "ŋ": Consonant("ง"),
    "p": Consonant("บ"),
    "t": Consonant("ด"),
    "w": Consonant("ว"),
    "ʔ": Consonant("อ"),
    "s": Consonant("ด"),
    "l": Consonant("ว"),
}


SHORT_VOWELS: dict[str, VowelType] = {
    "a": VowelType("อ?ะ", "อั?$"),
    "e": VowelType("เอ?ะ", "เอ็?$"),
    "ɛ": VowelType("แอ?ะ", "แอ็?$"),
    "i": VowelType("อิ?", "อิ?$"),
    "o": VowelType("โอ?ะ", "อ?$"),
    "ᴐ": VowelType("เอ?าะ", "อ็อ?$"),
    "u": VowelType("อุ?", "อุ?$"),
    "ɯ": VowelType("อึ?", "อึ?$"),
    "ɤ": VowelType("เอ?อะ", "เอิ?$"),
}
LONG_VOWELS: dict[str, VowelType] = {
    "aː": VowelType("อ?า", "อ?า$"),
    "eː": VowelType("เอ?", "เอ?$"),
    "ɛː": VowelType("แอ?", "แอ?$"),
    "iː": VowelType("อี?", "อี?$"),
    "oː": VowelType("โอ?", "โอ?$"),
    "ᴐː": VowelType("อ?อ", "อ?อ$"),
    "uː": VowelType("อู?", "อู?$"),
    "ɯː": VowelType("อื?อ", "อื?$"),
    "ɤː": VowelType("เอ?อ", "เอิ?$"),
}


DIPHTHONGS: dict[str, VowelType] = {
    "ia": VowelType("เอี?ยะ", "เอี?ย$"),  #  Not exist in the Thai language.
    "iːa": VowelType("เอี?ย", "เอี?ย$"),
    "ɯa": VowelType("เอื?อะ", "เอื?อ$"),  #  Not exist in the Thai language.
    "ɯːa": VowelType("เอื?อ", "เอื?อ$"),
    "ua": VowelType("อั?วะ", "อั?ว$"),  #  Not exist in the Thai language.
    "uːa": VowelType("อั?ว", "อ?ว$"),
}

TONES_MARK: dict[str, str] = {
    "1": "",
    "2": "\u0e48",  # ่
    "3": "\u0e49",  # ้
    "4": "\u0e4a",  # ๊
    "5": "\u0e4b",  # ๋
}

VOWELS: dict[str, VowelType] = {**SHORT_VOWELS, **LONG_VOWELS, **DIPHTHONGS}

VOWELS_SORTED = sorted(VOWELS.keys(), key=len, reverse=True)

INITIAL_CONSONANTS_SORTED = sorted(INITIAL_CONSONANTS.keys(), key=len, reverse=True)


def build_pattern(items: dict) -> str:
    return "|".join(items.keys())


PATTERN = re.compile(
    rf"({build_pattern(INITIAL_CONSONANTS)})"
    rf"({build_pattern(CONSONANT_CLUSTERS)})?"
    rf"({build_pattern(VOWELS)})"
    rf"({build_pattern(FINAL_CONSONANTS)})?"
    rf"([{build_pattern(TONES_MARK)}])"
)

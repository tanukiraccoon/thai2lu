from ipa_transcriber import ThaiIPA

from .utils import split_ipa


def generate_lu_first_syllable(obj: ThaiIPA) -> str:
    # คำที่มี ร หรือ ล จะถูกแทนด้วย ซ เช่น ลอง -> ซอง และ รัก -> ซัก
    if obj.initial_en in {"l", "r"}:
        obj = obj.replace(initial="s", cluster="")
    else:
        obj = obj.replace(initial="l", cluster="")

    return obj.spell()


def generate_lu_last_syllable(obj: ThaiIPA) -> str:
    # คำที่มีสระอุหรืออู ให้เติม 'สระอี' สำหรับเสียงยาว และ 'สระอิ' สำหรับเสียงสั้น
    # คำที่ไม่มีสระอุหรืออู ให้เติม 'สระอู' สำหรับเสียงยาว และ 'สระอุ' สำหรับเสียงสั้น
    if obj.vowel_en in {"u", "uː"}:
        obj = obj.replace(vowel="iː") if obj.is_long else obj.replace(vowel="i")
    else:
        obj = obj.replace(vowel="uː") if obj.is_long else obj.replace(vowel="u")

    return obj.spell()


def generate_lu_all_syllable(obj: ThaiIPA) -> str:
    return generate_lu_first_syllable(obj) + generate_lu_last_syllable(obj)


def convert_to_lu(txt: str) -> list[str]:
    results = []
    for ipa in split_ipa(txt):
        obj = ThaiIPA(ipa)
        result = generate_lu_all_syllable(obj)
        results.append(result)

    return results

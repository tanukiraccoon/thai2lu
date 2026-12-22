from tltk import th2ipa


def split_ipa(text: str) -> list[str]:
    ipa = th2ipa(text)
    ipa = ipa.replace(" <s/>", " ")
    ipa = ipa.replace(".", " ")
    ipa = ipa.replace("-", "")
    return ipa.split()

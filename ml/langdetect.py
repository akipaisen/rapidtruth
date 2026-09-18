# -*- coding: utf-8 -*-
"""Lightweight Malay/English language tagger for dataset rows.

No external deps — uses function-word frequency, which is reliable for the
short health claims in this dataset. Returns 'ms' (Malay), 'en' (English),
or 'mixed' when neither dominates (e.g. a Malay sentence quoting an English
product name).
"""
import re

_MS = re.compile(
    r"\b(yang|dengan|untuk|tidak|boleh|akan|adalah|dari|dalam|ini|itu|dan|atau|"
    r"kesihatan|ubat|penyakit|makan|minum|tolong|jangan|sangat|semua|orang|badan|"
    r"air|darah|setiap|hari|kanser|doktor|pesakit|mengurangkan|menyembuhkan|"
    r"boleh|perlu|kerana|juga|sudah|telah|akan|pada|oleh|ke|di|ialah|merupakan)\b",
    re.I,
)
_EN = re.compile(
    r"\b(the|and|for|with|this|that|health|disease|study|shows|can|will|from|which|"
    r"are|has|research|according|patients|reduces|prevent|treatment|risk|cancer|"
    r"doctors|recommend|found|people|blood|daily|help|body|water|every|day)\b",
    re.I,
)


# Malay morphological affixes — catches verbs/nouns the wordlist misses
# (mengandungi, menyebabkan, menggunakan, perlindungan, kebangsaan, ...)
_MS_AFFIX = re.compile(
    r"\b(me[nmng]\w{3,}|ber\w{3,}|ter\w{3,}|pe[nmr]\w{3,}|di\w{4,}|ke\w{3,}an)\b",
    re.I,
)


def detect(text: str) -> str:
    """Return 'ms', 'en', or 'mixed' for a piece of text."""
    ms = len(_MS.findall(text)) + len(_MS_AFFIX.findall(text))
    en = len(_EN.findall(text))
    if ms == 0 and en == 0:
        return "mixed"
    # require a clear majority (>60%) to commit to a language
    total = ms + en
    if ms / total >= 0.6:
        return "ms"
    if en / total >= 0.6:
        return "en"
    return "mixed"


if __name__ == "__main__":
    tests = [
        "Minum air lemon sembuhkan kanser setiap pagi.",
        "According to the WHO, exercise reduces heart disease risk.",
        "Vaksin COVID-19 mengandungi microchip Bill Gates.",
    ]
    for t in tests:
        print(f"{detect(t):6} | {t[:50]}")

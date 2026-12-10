import re

import regex as re2

from yasbd.rules.base import Rules


# fmt: off
class LaRules(Rules):

    TITLE_ABBRVS = Rules.TITLE_ABBRVS | {
        # Ecclesiastical titles
        "b", "card", "ep", "s", "ss",
    }

    REFERENCE_ABBRVS = Rules.REFERENCE_ABBRVS | {
        # Core scholarly, editorial, and citation abbreviations
        "al", "append", "c", "cap", "capp", "cf", "cit", "comm",
        "ed", "edd", "epist", "fasc", "ib", "id", "lib", "libb", 
        "loc", "n", "nn", "num", "op", "p", "pp", "pars", "praef",
        "prol", "sc", "scil", "tit", "tom", "v", "vid", "vol", "voll",
        "vs", "vv",
    }

    SECTION_MARKERS = Rules.SECTION_MARKERS | {
        "Liber", "Caput", "Epistula", "Pars", "Sectio", "Titulus",
        "Articulus", "Tomus", "Volumen", "Appendix", "Praefatio",
        "Prologus", "Cap.", "Epist.",
    }

    INLINE_ONLY_ABBRVS = (Rules.INLINE_ONLY_ABBRVS - {"sq"}) | {
        "ms", "mss", "cod", "codd",
    }

    DATE_ABBRVS = Rules.DATE_ABBRVS | {
        "ian", "febr", "mart", "mai", "iun", "iul",
    }

    COMMON_SENT_STARTERS = {
        # Pronouns & demonstratives
        "Alii", "Ego", "Haec", "Hi", "Hic", "Hoc", "Id", "Illa",
        "Ille", "Illi", "Illud", "Is", "Multi", "Nihil", "Nos",
        "Omnes", "Omnia", "Vos",

        # Interrogatives & relatives
        "Cur", "Quam", "Quando", "Quare", "Quem", "Qui", "Quid",
        "Quis", "Quo", "Quod", "Quomodo", "Ubi", "Unde",

        # Conjunctions, particles & adverbs
        "Ac", "Ad", "Adhuc", "At", "Atque", "Aut", "Cum", "De",
        "Deinde", "Denique", "Dum", "Ecce", "Eo", "Ergo", "Et",
        "Etiam", "Etsi", "Ex", "Hinc", "Hodie", "Iam", "Ibi",
        "Igitur", "In", "Inde", "Interea", "Ita", "Itaque", "Item",
        "Modo", "Mox", "Nam", "Namque", "Ne", "Nec", "Neque",
        "Nisi", "Non", "Nunc", "Post", "Postea", "Postremo",
        "Praeterea", "Primum", "Proinde", "Quamquam", "Quamvis",
        "Quasi", "Quia", "Quoniam", "Sed", "Si", "Sic", "Sicut",
        "Simul", "Sin", "Sive", "Statim", "Sub", "Tamen", "Tandem",
        "Tantum", "Tum", "Tunc", "Ut", "Vel", "Verum",
    }

    REPORTING_WORDS = {
        "inquit", "ait", "dixit", "respondit", "clamavit", "rogavit",
    }

    @classmethod
    def _compile_regex_dynamically(cls):
        """Override base regex compilation for Latin ellipses, sections, and Roman lists."""
        super()._compile_regex_dynamically()

        cls.MID_SENTENCE_FINDER_LST.extend([
            # Spaced three-dot ellipsis mid-thought (". . .")
            re.compile(r"(?<!\.)\.(?:\s\.){2}"),

            # Section sign + number (e.g., "§ 2. De syntaxi.")
            re.compile(r"§\s*[\dIVXLCDM]+\."),
        ])

        # Valid Roman numerals 1-39 (uppercase or lowercase) at line start
        roman_num = r"(?:(?=[IVX])X{0,3}(?:IX|IV|V?I{0,3})|(?=[ivx])x{0,3}(?:ix|iv|v?i{0,3}))"
        cls.ROMAN_VERTICAL_LIST_START_FINDER = re2.compile(
            rf"(?<=^\s*{roman_num}(?:{cls.DOT_LIKE_PATTERN}|\)))(?=\s)",
            re2.M,
        )

    # fmt: on
    def post_process_boundaries(
        self, sentence_boundaries: set[int], text: str
    ) -> None:
        super().post_process_boundaries(sentence_boundaries, text)

        # Vertical Roman lists (e.g., "I. Prima...\nII. Secunda...")
        sentence_boundaries.difference_update(
            m.end() for m in self.ROMAN_VERTICAL_LIST_START_FINDER.finditer(text)
        )
"""مولّد تلقائياً — مكتبة pysplashsurf لـ APL.

مكتبة pysplashsurf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysplashsurf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSPLASHSURF_FUNCS = {
    "بيسبلاشسورف_بيسبلاشسورف_بارناكل_ديسيماتيون": "pysplashsurf.pysplashsurf.barnacle_decimation",
    "بيسبلاشسورف_بيسبلاشسورف_تشيك_ميش_كونسيستينسي": "pysplashsurf.pysplashsurf.check_mesh_consistency",
    "بيسبلاشسورف_بيسبلاشسورف_ريكونستروكت_سورفاك": "pysplashsurf.pysplashsurf.reconstruct_surface",
    "بيسبلاشسورف_بيسبلاشسورف_ريكونستروكتيون_بيبيلين": "pysplashsurf.pysplashsurf.reconstruction_pipeline",
    "بيسبلاشسورف_بيسبلاشسورف_شغّل_سبلاشسورف": "pysplashsurf.pysplashsurf.run_splashsurf",
    "بيسبلاشسورف_بيسبلاشسورف_كونفيرت_تريس_إلى_كوادس": "pysplashsurf.pysplashsurf.convert_tris_to_quads",
    "بيسبلاشسورف_بيسبلاشسورف_لابلاسيان_سموثينج_باراليل": "pysplashsurf.pysplashsurf.laplacian_smoothing_parallel",
    "بيسبلاشسورف_بيسبلاشسورف_لابلاسيان_سموثينج_نورمالس_باراليل": "pysplashsurf.pysplashsurf.laplacian_smoothing_normals_parallel",
    "بيسبلاشسورف_بيسبلاشسورف_مارتشينج_كوبيس": "pysplashsurf.pysplashsurf.marching_cubes",
    "بيسبلاشسورف_بيسبلاشسورف_مارتشينج_كوبيس_كلينوب": "pysplashsurf.pysplashsurf.marching_cubes_cleanup",
    "بيسبلاشسورف_بيسبلاشسورف_نيغبورهود_سيرتش_سباتيال_هاشينج_باراليل": "pysplashsurf.pysplashsurf.neighborhood_search_spatial_hashing_parallel",
    "بيسبلاشسورف_شغّل_بيسبلاشسورف": "pysplashsurf.run_pysplashsurf",
}

PYSPLASHSURF_CONSTS = {
}

IMPORT_MODULES = ['pysplashsurf', 'pysplashsurf.pysplashsurf']
IMPORT_CHECK = r"(?<![\w.])(?:pysplashsurf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSPLASHSURF_HELP = [
    "# pysplashsurf - مكتبة pysplashsurf للغة APL",
]

_PYSPLASHSURF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysplashsurf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSPLASHSURF_CONSTS:
        return PYSPLASHSURF_CONSTS[word]
    if word in PYSPLASHSURF_FUNCS:
        return PYSPLASHSURF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSPLASHSURF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSPLASHSURF_TOKEN.sub(_pysplashsurf_replace, text)

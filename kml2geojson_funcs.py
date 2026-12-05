"""مولّد تلقائياً — مكتبة kml2geojson لـ APL.

مكتبة kml2geojson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kml2geojson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KML2GEOJSON_FUNCS = {
    "كمل_2_جيوجسون_مين_إلى_فيلينام": "kml2geojson.main.to_filename",
    "كمل_2_جيوجسون_مين_اتر": "kml2geojson.main.attr",
    "كمل_2_جيوجسون_مين_بويلد_جراوند_وفيرلي": "kml2geojson.main.build_ground_overlay",
    "كمل_2_جيوجسون_مين_بويلد_جيوميتري": "kml2geojson.main.build_geometry",
    "كمل_2_جيوجسون_مين_بويلد_رجب_اند_وباسيتي": "kml2geojson.main.build_rgb_and_opacity",
    "كمل_2_جيوجسون_مين_بويلد_ستشيما": "kml2geojson.main.build_schema",
    "كمل_2_جيوجسون_مين_بويلد_ستيل": "kml2geojson.main.build_style",
    "كمل_2_جيوجسون_مين_بويلد_سفج_ستيل": "kml2geojson.main.build_svg_style",
    "كمل_2_جيوجسون_مين_بويلد_فيتور": "kml2geojson.main.build_feature",
    "كمل_2_جيوجسون_مين_بويلد_فيتور_تري": "kml2geojson.main.build_feature_tree",
    "كمل_2_جيوجسون_مين_بويلد_فيتور_كوليكتيون": "kml2geojson.main.build_feature_collection",
    "كمل_2_جيوجسون_مين_بويلد_ليرس": "kml2geojson.main.build_layers",
    "كمل_2_جيوجسون_مين_بويلد_ليفليت_ستيل": "kml2geojson.main.build_leaflet_style",
    "كمل_2_جيوجسون_مين_بويلد_نيتورك_لينك": "kml2geojson.main.build_network_link",
    "كمل_2_جيوجسون_مين_جكس_كوردس": "kml2geojson.main.gx_coords",
    "كمل_2_جيوجسون_مين_جكس_كوردس_1": "kml2geojson.main.gx_coords1",
    "كمل_2_جيوجسون_مين_جلب": "kml2geojson.main.get",
    "كمل_2_جيوجسون_مين_جلب_1": "kml2geojson.main.get1",
    "كمل_2_جيوجسون_مين_ديسامبيجوات": "kml2geojson.main.disambiguate",
    "كمل_2_جيوجسون_مين_فال": "kml2geojson.main.val",
    "كمل_2_جيوجسون_مين_فالف": "kml2geojson.main.valf",
    "كمل_2_جيوجسون_مين_فيكس_رينج": "kml2geojson.main.fix_ring",
    "كمل_2_جيوجسون_مين_كوردس": "kml2geojson.main.coords",
    "كمل_2_جيوجسون_مين_كوردس_1": "kml2geojson.main.coords1",
    "كمل_2_جيوجسون_مين_كونفيرت": "kml2geojson.main.convert",
    "كمل_2_جيوجسون_مين_نوماري": "kml2geojson.main.numarray",
}

KML2GEOJSON_CONSTS = {
    "كمل_2_جيوجسون_مين_ديجريس_TO_راديانس": "kml2geojson.main.DEGREES_TO_RADIANS",
}

IMPORT_MODULES = ['kml2geojson', 'kml2geojson.main']
IMPORT_CHECK = r"(?<![\w.])(?:kml2geojson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KML2GEOJSON_HELP = [
    "# kml2geojson - مكتبة kml2geojson للغة APL",
]

_KML2GEOJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kml2geojson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KML2GEOJSON_CONSTS:
        return KML2GEOJSON_CONSTS[word]
    if word in KML2GEOJSON_FUNCS:
        return KML2GEOJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KML2GEOJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KML2GEOJSON_TOKEN.sub(_kml2geojson_replace, text)

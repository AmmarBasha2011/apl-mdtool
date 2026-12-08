"""مولّد تلقائياً — مكتبة mdtool لـ APL.

مكتبة mdtool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdtool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDTOOL_FUNCS = {
    "مدتول_وتيل_ارج_نوع_سيل_نوع": "mdtool.util.arg_type.CellType",
    "مدتول_وتيل_ارج_نوع_سيل_نوع_كونفيرت": "mdtool.util.arg_type.CellType.convert",
    "مدتول_وتيل_ارج_نوع_فرام_مدى_نوع": "mdtool.util.arg_type.FrameRangeType",
    "مدتول_وتيل_ارج_نوع_فرام_مدى_نوع_كونفيرت": "mdtool.util.arg_type.FrameRangeType.convert",
    "مدتول_وتيل_ستروكتور_بارسينج_اتوم_اسم_بارس": "mdtool.util.structure_parsing.atom_name_parse",
    "مدتول_وتيل_ستروكتور_بارسينج_اتوم_ماس_بارس": "mdtool.util.structure_parsing.atom_mass_parse",
    "مدتول_وتيل_ستروكتور_بارسينج_جراوبس_إلى_كسيز": "mdtool.util.structure_parsing.groups_to_xyz",
    "مدتول_وتيل_ستروكتور_بارسينج_جمّع_إلى_كسيز": "mdtool.util.structure_parsing.group_to_xyz",
    "مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_تشونكس": "mdtool.util.structure_parsing.xyz_to_chunks",
    "مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_جراوبس": "mdtool.util.structure_parsing.xyz_to_groups",
    "مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_سبيسيفيد_اري": "mdtool.util.structure_parsing.xyz_to_specified_array",
    "مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_سبيسيفيد_قائمة": "mdtool.util.structure_parsing.xyz_to_specified_list",
    "مدتول_وتيل_ستروكتور_بارسينج_كسيز_إلى_نبي": "mdtool.util.structure_parsing.xyz_to_npy",
    "مدتول_وتيل_ستروكتور_بارسينج_كورد_إلى_كسيز": "mdtool.util.structure_parsing.coord_to_xyz",
    "مدتول_وتيل_ستروكتور_بارسينج_مقطع_إلى_جراوبس": "mdtool.util.structure_parsing.chunk_to_groups",
    "مدتول_وتيل_فيج_وبيراتيون_سافيفيج": "mdtool.util.fig_operation.savefig",
    "مدتول_وتيل_فيج_وبيراتيون_سكاليد_فيجسيز": "mdtool.util.fig_operation.scaled_figsize",
    "مدتول_وتيل_كب_2_ك_ينبوت_بارسينج_بارس_سيل": "mdtool.util.cp2k_input_parsing.parse_cell",
    "مدتول_وتيل_نومبي_جيو_بلان": "mdtool.util.numpy_geo.plane",
    "مدتول_وتيل_نومبي_جيو_بوينت": "mdtool.util.numpy_geo.point",
    "مدتول_وتيل_نومبي_جيو_بوينت_بلان_ديستانك": "mdtool.util.numpy_geo.point_plane_distance",
    "مدتول_وتيل_نومبي_جيو_بوينت_بوينت_ديستانك": "mdtool.util.numpy_geo.point_point_distance",
    "مدتول_وتيل_نومبي_جيو_جد_سورفاك": "mdtool.util.numpy_geo.find_surface",
    "مدتول_وتيل_نومبي_جيو_سيل_إلى_وراب_كويفيسينتس": "mdtool.util.numpy_geo.cell_to_wrap_coefficients",
    "مدتول_وتيل_نومبي_جيو_فيكتور_بيتوين_تو_فيكتور": "mdtool.util.numpy_geo.vector_between_two_vector",
    "مدتول_وتيل_نومبي_جيو_فيكتور_فيكتور_انجل": "mdtool.util.numpy_geo.vector_vector_angle",
    "مدتول_وتيل_نومبي_جيو_ونوراب": "mdtool.util.numpy_geo.unwrap",
    "مدتول_وتيل_وس_وبيراتيون_احذف_تيمب_دير": "mdtool.util.os_operation.remove_temp_dir",
    "مدتول_وتيل_وس_وبيراتيون_افتراضي_ملف_اسم": "mdtool.util.os_operation.default_file_name",
    "مدتول_وتيل_وس_وبيراتيون_رتّب_كلمة_اند_رقم": "mdtool.util.os_operation.sort_word_and_number",
    "مدتول_وتيل_وس_وبيراتيون_ماك_تيمب_دير": "mdtool.util.os_operation.make_temp_dir",
    "مدتول_وتيل_ينكابسولاتيد_اس_اتومس_اقرأ_ويث_سيل": "mdtool.util.encapsulated_ase.atoms_read_with_cell",
    "مدتول_وتيل_ينكابسولاتيد_اس_اف_بوتينتيال": "mdtool.util.encapsulated_ase.ave_potential",
    "مدتول_وتيل_ينكابسولاتيد_اس_جريد": "mdtool.util.encapsulated_ase.jread",
    "مدتول_وتيل_ينكابسولاتيد_اس_ردف": "mdtool.util.encapsulated_ase.rdf",
    "مدتول_وتيل_ينكابسولاتيد_اس_وراب_إلى_سيل": "mdtool.util.encapsulated_ase.wrap_to_cell",
    "مدتول_وتيل_ينكابسولاتيد_مدا_حدّث_واتير": "mdtool.util.encapsulated_mda.update_water",
}

MDTOOL_CONSTS = {
}

IMPORT_MODULES = ['mdtool', 'mdtool.util.arg_type', 'mdtool.util.cp2k_input_parsing', 'mdtool.util.encapsulated_ase', 'mdtool.util.encapsulated_mda', 'mdtool.util.fig_operation', 'mdtool.util.numpy_geo', 'mdtool.util.os_operation', 'mdtool.util.structure_parsing']
IMPORT_CHECK = r"(?<![\w.])(?:mdtool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDTOOL_HELP = [
    "# mdtool - مكتبة mdtool للغة APL",
]

_MDTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdtool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDTOOL_CONSTS:
        return MDTOOL_CONSTS[word]
    if word in MDTOOL_FUNCS:
        return MDTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDTOOL_TOKEN.sub(_mdtool_replace, text)

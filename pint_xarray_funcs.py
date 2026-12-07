"""مولّد تلقائياً — مكتبة pint_xarray لـ APL.

مكتبة pint_xarray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pint_xarray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINT_XARRAY_FUNCS = {
    "بينت_كساري_اكسيسورس_اضمم_مابينجس": "pint_xarray.accessors.zip_mappings",
    "بينت_كساري_اكسيسورس_بيانات_اري_لوك_ينديكسير": "pint_xarray.accessors.DataArrayLocIndexer",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور": "pint_xarray.accessors.PintDataArrayAccessor",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_أسقط_سيل": "pint_xarray.accessors.PintDataArrayAccessor.drop_sel",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_إلى": "pint_xarray.accessors.PintDataArrayAccessor.to",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_بفيل": "pint_xarray.accessors.PintDataArrayAccessor.bfill",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_ديكوانتيفي": "pint_xarray.accessors.PintDataArrayAccessor.dequantify",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_رينديكس": "pint_xarray.accessors.PintDataArrayAccessor.reindex",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_رينديكس_ليك": "pint_xarray.accessors.PintDataArrayAccessor.reindex_like",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_سيل": "pint_xarray.accessors.PintDataArrayAccessor.sel",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_فيل": "pint_xarray.accessors.PintDataArrayAccessor.ffill",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_قدّر": "pint_xarray.accessors.PintDataArrayAccessor.quantify",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_مقطع": "pint_xarray.accessors.PintDataArrayAccessor.chunk",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_ينتيرب": "pint_xarray.accessors.PintDataArrayAccessor.interp",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_ينتيرب_ليك": "pint_xarray.accessors.PintDataArrayAccessor.interp_like",
    "بينت_كساري_اكسيسورس_بينت_بيانات_اري_اكسيسور_ينتيربولات_نا": "pint_xarray.accessors.PintDataArrayAccessor.interpolate_na",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور": "pint_xarray.accessors.PintDatasetAccessor",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_أسقط_سيل": "pint_xarray.accessors.PintDatasetAccessor.drop_sel",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_إلى": "pint_xarray.accessors.PintDatasetAccessor.to",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_بفيل": "pint_xarray.accessors.PintDatasetAccessor.bfill",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_ديكوانتيفي": "pint_xarray.accessors.PintDatasetAccessor.dequantify",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_رينديكس": "pint_xarray.accessors.PintDatasetAccessor.reindex",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_رينديكس_ليك": "pint_xarray.accessors.PintDatasetAccessor.reindex_like",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_سيل": "pint_xarray.accessors.PintDatasetAccessor.sel",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_فيل": "pint_xarray.accessors.PintDatasetAccessor.ffill",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_قدّر": "pint_xarray.accessors.PintDatasetAccessor.quantify",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_مقطع": "pint_xarray.accessors.PintDatasetAccessor.chunk",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_ينتيرب": "pint_xarray.accessors.PintDatasetAccessor.interp",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_ينتيرب_ليك": "pint_xarray.accessors.PintDatasetAccessor.interp_like",
    "بينت_كساري_اكسيسورس_بينت_داتاسيت_اكسيسور_ينتيربولات_نا": "pint_xarray.accessors.PintDatasetAccessor.interpolate_na",
    "بينت_كساري_اكسيسورس_جلب_ريجيستري": "pint_xarray.accessors.get_registry",
    "بينت_كساري_اكسيسورس_داتاسيت_لوك_ينديكسير": "pint_xarray.accessors.DatasetLocIndexer",
    "بينت_كساري_اكسيسورس_سيتوب_ريجيستري": "pint_xarray.accessors.setup_registry",
    "بينت_كساري_اكسيسورس_هل_قاموس_ليك": "pint_xarray.accessors.is_dict_like",
    "بينت_كساري_اكسيسورس_ونيتس_إلى_نص_ور_لاشيء": "pint_xarray.accessors.units_to_str_or_none",
    "بينت_كساري_اكسيسورس_يثير_قاموس_ور_كوارجس": "pint_xarray.accessors.either_dict_or_kwargs",
    "بينت_كساري_فهرس_بينت_فهرس": "pint_xarray.index.PintIndex",
    "بينت_كساري_فهرس_بينت_فهرس_إنشاء_فاريابليس": "pint_xarray.index.PintIndex.create_variables",
    "بينت_كساري_فهرس_بينت_فهرس_اربط": "pint_xarray.index.PintIndex.join",
    "بينت_كساري_فهرس_بينت_فهرس_رول": "pint_xarray.index.PintIndex.roll",
    "بينت_كساري_فهرس_بينت_فهرس_رينام": "pint_xarray.index.PintIndex.rename",
    "بينت_كساري_فهرس_بينت_فهرس_رينديكس_ليك": "pint_xarray.index.PintIndex.reindex_like",
    "بينت_كساري_فهرس_بينت_فهرس_ستاك": "pint_xarray.index.PintIndex.stack",
    "بينت_كساري_فهرس_بينت_فهرس_سيل": "pint_xarray.index.PintIndex.sel",
    "بينت_كساري_فهرس_بينت_فهرس_فروم_فاريابليس": "pint_xarray.index.PintIndex.from_variables",
    "بينت_كساري_فهرس_بينت_فهرس_كونكات": "pint_xarray.index.PintIndex.concat",
    "بينت_كساري_فهرس_بينت_فهرس_ونستاك": "pint_xarray.index.PintIndex.unstack",
    "بينت_كساري_فهرس_بينت_فهرس_يسيل": "pint_xarray.index.PintIndex.isel",
    "بينت_كساري_فهرس_بينت_فهرس_يكوالس": "pint_xarray.index.PintIndex.equals",
    "بينت_كساري_فورماتينج_آخر_ن_عناصر": "pint_xarray.formatting.last_n_items",
    "بينت_كساري_فورماتينج_أول_ن_عناصر": "pint_xarray.formatting.first_n_items",
    "بينت_كساري_فورماتينج_بريتي_برينت": "pint_xarray.formatting.pretty_print",
    "بينت_كساري_فورماتينج_سوماريز_اتر": "pint_xarray.formatting.summarize_attr",
    "بينت_كساري_فورماتينج_فورمات_اري_فلات": "pint_xarray.formatting.format_array_flat",
    "بينت_كساري_فورماتينج_فورمات_عناصر": "pint_xarray.formatting.format_items",
    "بينت_كساري_فورماتينج_فورمات_عنصر": "pint_xarray.formatting.format_item",
    "بينت_كساري_فورماتينج_ميب_ترونكات": "pint_xarray.formatting.maybe_truncate",
    "بينت_كساري_فورماتينج_ينلين_ريبر": "pint_xarray.formatting.inline_repr",
    "بينت_كساري_كومبات_استدعاء_عند_داتاسيت": "pint_xarray.compat.call_on_dataset",
    "بينت_كساري_كونفيرسيون_اتاتش_ونيت_اتريبوتيس": "pint_xarray.conversion.attach_unit_attributes",
    "بينت_كساري_كونفيرسيون_اتاتش_ونيتس": "pint_xarray.conversion.attach_units",
    "بينت_كساري_كونفيرسيون_اتاتش_ونيتس_داتاسيت": "pint_xarray.conversion.attach_units_dataset",
    "بينت_كساري_كونفيرسيون_اتاتش_ونيتس_فاريابل": "pint_xarray.conversion.attach_units_variable",
    "بينت_كساري_كونفيرسيون_اتاتش_ونيتس_فهرس": "pint_xarray.conversion.attach_units_index",
    "بينت_كساري_كونفيرسيون_اري_اتاتش_ونيتس": "pint_xarray.conversion.array_attach_units",
    "بينت_كساري_كونفيرسيون_اري_ستريب_ونيتس": "pint_xarray.conversion.array_strip_units",
    "بينت_كساري_كونفيرسيون_اري_كونفيرت_ونيتس": "pint_xarray.conversion.array_convert_units",
    "بينت_كساري_كونفيرسيون_اري_يكستراكت_ونيتس": "pint_xarray.conversion.array_extract_units",
    "بينت_كساري_كونفيرسيون_داتاسيت_فروم_فاريابليس": "pint_xarray.conversion.dataset_from_variables",
    "بينت_كساري_كونفيرسيون_ستريب_ونيت_اتريبوتيس": "pint_xarray.conversion.strip_unit_attributes",
    "بينت_كساري_كونفيرسيون_ستريب_ونيت_اتريبوتيس_داتاسيت": "pint_xarray.conversion.strip_unit_attributes_dataset",
    "بينت_كساري_كونفيرسيون_ستريب_ونيتس": "pint_xarray.conversion.strip_units",
    "بينت_كساري_كونفيرسيون_ستريب_ونيتس_داتاسيت": "pint_xarray.conversion.strip_units_dataset",
    "بينت_كساري_كونفيرسيون_ستريب_ونيتس_فاريابل": "pint_xarray.conversion.strip_units_variable",
    "بينت_كساري_كونفيرسيون_ستريب_ينديكسير_ونيتس": "pint_xarray.conversion.strip_indexer_units",
    "بينت_كساري_كونفيرسيون_شريحة_يكستراكت_ونيتس": "pint_xarray.conversion.slice_extract_units",
    "بينت_كساري_كونفيرسيون_كونفيرت_ونيتس": "pint_xarray.conversion.convert_units",
    "بينت_كساري_كونفيرسيون_كونفيرت_ونيتس_داتاسيت": "pint_xarray.conversion.convert_units_dataset",
    "بينت_كساري_كونفيرسيون_كونفيرت_ونيتس_شريحة": "pint_xarray.conversion.convert_units_slice",
    "بينت_كساري_كونفيرسيون_كونفيرت_ونيتس_فاريابل": "pint_xarray.conversion.convert_units_variable",
    "بينت_كساري_كونفيرسيون_كونفيرت_ونيتس_فهرس": "pint_xarray.conversion.convert_units_index",
    "بينت_كساري_كونفيرسيون_كونفيرت_ينديكسير_ونيتس": "pint_xarray.conversion.convert_indexer_units",
    "بينت_كساري_كونفيرسيون_هل_تاريخ_ووقت_ونيت": "pint_xarray.conversion.is_datetime_unit",
    "بينت_كساري_كونفيرسيون_يكستراكت_ونيت_اتريبوتيس": "pint_xarray.conversion.extract_unit_attributes",
    "بينت_كساري_كونفيرسيون_يكستراكت_ونيت_اتريبوتيس_داتاسيت": "pint_xarray.conversion.extract_unit_attributes_dataset",
    "بينت_كساري_كونفيرسيون_يكستراكت_ونيتس": "pint_xarray.conversion.extract_units",
    "بينت_كساري_كونفيرسيون_يكستراكت_ونيتس_داتاسيت": "pint_xarray.conversion.extract_units_dataset",
    "بينت_كساري_كونفيرسيون_يكستراكت_ينديكسير_ونيتس": "pint_xarray.conversion.extract_indexer_units",
    "بينت_كساري_يتيرتولس_اضمم_مابينجس": "pint_xarray.itertools.zip_mappings",
    "بينت_كساري_يتيرتولس_سيبارات": "pint_xarray.itertools.separate",
    "بينت_كساري_يتيرتولس_فريد": "pint_xarray.itertools.unique",
    "بينت_كساري_يرورس_إنشاء_استثناء_جمّع": "pint_xarray.errors.create_exception_group",
    "بينت_كساري_يرورس_بينت_استثناء_جمّع": "pint_xarray.errors.PintExceptionGroup",
}

PINT_XARRAY_CONSTS = {
}

IMPORT_MODULES = ['pint_xarray', 'pint_xarray.accessors', 'pint_xarray.compat', 'pint_xarray.conversion', 'pint_xarray.errors', 'pint_xarray.formatting', 'pint_xarray.index', 'pint_xarray.itertools']
IMPORT_CHECK = r"(?<![\w.])(?:pint_xarray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINT_XARRAY_HELP = [
    "# pint_xarray - مكتبة pint_xarray للغة APL",
]

_PINT_XARRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pint_xarray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINT_XARRAY_CONSTS:
        return PINT_XARRAY_CONSTS[word]
    if word in PINT_XARRAY_FUNCS:
        return PINT_XARRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINT_XARRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINT_XARRAY_TOKEN.sub(_pint_xarray_replace, text)

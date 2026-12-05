"""مولّد تلقائياً — مكتبة dnsdb2 لـ APL.

مكتبة dnsdb2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dnsdb2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DNSDB2_FUNCS = {
    "دنسدب_2_ساف_هاندل_ساف": "dnsdb2.saf.handle_saf",
    "دنسدب_2_كلينت_كلينت": "dnsdb2.client.Client",
    "دنسدب_2_كلينت_كلينت_أغلق": "dnsdb2.client.Client.close",
    "دنسدب_2_كلينت_كلينت_بينج": "dnsdb2.client.Client.ping",
    "دنسدب_2_كلينت_كلينت_سوماريز_رداتا_اسم": "dnsdb2.client.Client.summarize_rdata_name",
    "دنسدب_2_كلينت_كلينت_سوماريز_رداتا_راو": "dnsdb2.client.Client.summarize_rdata_raw",
    "دنسدب_2_كلينت_كلينت_سوماريز_رداتا_يب": "dnsdb2.client.Client.summarize_rdata_ip",
    "دنسدب_2_كلينت_كلينت_سوماريز_رسيت": "dnsdb2.client.Client.summarize_rrset",
    "دنسدب_2_كلينت_كلينت_فليكس_رداتا_جلوب": "dnsdb2.client.Client.flex_rdata_glob",
    "دنسدب_2_كلينت_كلينت_فليكس_رداتا_ريجيكس": "dnsdb2.client.Client.flex_rdata_regex",
    "دنسدب_2_كلينت_كلينت_فليكس_رناميس_جلوب": "dnsdb2.client.Client.flex_rrnames_glob",
    "دنسدب_2_كلينت_كلينت_فليكس_رناميس_ريجيكس": "dnsdb2.client.Client.flex_rrnames_regex",
    "دنسدب_2_كلينت_كلينت_لوكوب_رداتا_اسم": "dnsdb2.client.Client.lookup_rdata_name",
    "دنسدب_2_كلينت_كلينت_لوكوب_رداتا_راو": "dnsdb2.client.Client.lookup_rdata_raw",
    "دنسدب_2_كلينت_كلينت_لوكوب_رداتا_يب": "dnsdb2.client.Client.lookup_rdata_ip",
    "دنسدب_2_كلينت_كلينت_لوكوب_رسيت": "dnsdb2.client.Client.lookup_rrset",
    "دنسدب_2_كلينت_كلينت_معدل_حد": "dnsdb2.client.Client.rate_limit",
    "دنسدب_2_موك_كلينت": "dnsdb2.mock.Client",
    "دنسدب_2_موك_كلينت_بينج": "dnsdb2.mock.Client.ping",
    "دنسدب_2_موك_كلينت_سوماريز_رداتا_اسم": "dnsdb2.mock.Client.summarize_rdata_name",
    "دنسدب_2_موك_كلينت_سوماريز_رداتا_راو": "dnsdb2.mock.Client.summarize_rdata_raw",
    "دنسدب_2_موك_كلينت_سوماريز_رداتا_يب": "dnsdb2.mock.Client.summarize_rdata_ip",
    "دنسدب_2_موك_كلينت_سوماريز_رسيت": "dnsdb2.mock.Client.summarize_rrset",
    "دنسدب_2_موك_كلينت_فليكس_رداتا_جلوب": "dnsdb2.mock.Client.flex_rdata_glob",
    "دنسدب_2_موك_كلينت_فليكس_رداتا_ريجيكس": "dnsdb2.mock.Client.flex_rdata_regex",
    "دنسدب_2_موك_كلينت_فليكس_رناميس_جلوب": "dnsdb2.mock.Client.flex_rrnames_glob",
    "دنسدب_2_موك_كلينت_فليكس_رناميس_ريجيكس": "dnsdb2.mock.Client.flex_rrnames_regex",
    "دنسدب_2_موك_كلينت_لوكوب_رداتا_اسم": "dnsdb2.mock.Client.lookup_rdata_name",
    "دنسدب_2_موك_كلينت_لوكوب_رداتا_راو": "dnsdb2.mock.Client.lookup_rdata_raw",
    "دنسدب_2_موك_كلينت_لوكوب_رداتا_يب": "dnsdb2.mock.Client.lookup_rdata_ip",
    "دنسدب_2_موك_كلينت_لوكوب_رسيت": "dnsdb2.mock.Client.lookup_rrset",
    "دنسدب_2_موك_كلينت_معدل_حد": "dnsdb2.mock.Client.rate_limit",
    "دنسدب_2_موك_ليميتيد": "dnsdb2.mock.limited",
    "دنسدب_2_يكسيبتيونس_اكسيس_دينيد": "dnsdb2.exceptions.AccessDenied",
    "دنسدب_2_يكسيبتيونس_بروتوكول_خطأ": "dnsdb2.exceptions.ProtocolError",
    "دنسدب_2_يكسيبتيونس_دنسدب_استثناء": "dnsdb2.exceptions.DnsdbException",
    "دنسدب_2_يكسيبتيونس_كوتا_يكسيديد": "dnsdb2.exceptions.QuotaExceeded",
    "دنسدب_2_يكسيبتيونس_كونكورينسي_يكسيديد": "dnsdb2.exceptions.ConcurrencyExceeded",
    "دنسدب_2_يكسيبتيونس_كويري_ترونكاتيد": "dnsdb2.exceptions.QueryTruncated",
    "دنسدب_2_يكسيبتيونس_كويري_خطأ": "dnsdb2.exceptions.QueryError",
    "دنسدب_2_يكسيبتيونس_كويري_فيليد": "dnsdb2.exceptions.QueryFailed",
    "دنسدب_2_يكسيبتيونس_كويري_ليميتيد": "dnsdb2.exceptions.QueryLimited",
    "دنسدب_2_يكسيبتيونس_وفسيت_خطأ": "dnsdb2.exceptions.OffsetError",
}

DNSDB2_CONSTS = {
    "دنسدب_2_افتراضي_DNSDB_سيرفير": "dnsdb2.DEFAULT_DNSDB_SERVER",
    "دنسدب_2_ساف_COND_BEGIN": "dnsdb2.saf.COND_BEGIN",
    "دنسدب_2_ساف_COND_سوكسيديد": "dnsdb2.saf.COND_SUCCEEDED",
    "دنسدب_2_ساف_COND_فيليد": "dnsdb2.saf.COND_FAILED",
    "دنسدب_2_ساف_COND_ليميتيد": "dnsdb2.saf.COND_LIMITED",
    "دنسدب_2_ساف_COND_ونجوينج": "dnsdb2.saf.COND_ONGOING",
    "دنسدب_2_كلينت_API_بريفيكس": "dnsdb2.client.API_PREFIX",
    "دنسدب_2_كلينت_افتراضي_DNSDB_سيرفير": "dnsdb2.client.DEFAULT_DNSDB_SERVER",
    "دنسدب_2_كلينت_افتراضي_سوكلينت": "dnsdb2.client.DEFAULT_SWCLIENT",
    "دنسدب_2_كلينت_افتراضي_فيرسيون": "dnsdb2.client.DEFAULT_VERSION",
    "دنسدب_2_كلينت_اكسيبت_كونتينت_TYPE": "dnsdb2.client.ACCEPT_CONTENT_TYPE",
    "دنسدب_2_كلينت_رتيب_ANY": "dnsdb2.client.RRTYPE_ANY",
    "دنسدب_2_كلينت_ميثود_سوماريز": "dnsdb2.client.METHOD_SUMMARIZE",
    "دنسدب_2_كلينت_ميثود_لوكوب": "dnsdb2.client.METHOD_LOOKUP",
}

IMPORT_MODULES = ['dnsdb2', 'dnsdb2.client', 'dnsdb2.exceptions', 'dnsdb2.mock', 'dnsdb2.saf']
IMPORT_CHECK = r"(?<![\w.])(?:dnsdb2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DNSDB2_HELP = [
    "# dnsdb2 - مكتبة dnsdb2 للغة APL",
]

_DNSDB2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dnsdb2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DNSDB2_CONSTS:
        return DNSDB2_CONSTS[word]
    if word in DNSDB2_FUNCS:
        return DNSDB2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DNSDB2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DNSDB2_TOKEN.sub(_dnsdb2_replace, text)

"""مولّد تلقائياً — مكتبة sncr لـ APL.

مكتبة sncr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sncr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNCR_FUNCS = {
    "سنكر_تيبوس_بارا_ليستا": "sncr.tipos.para_lista",
    "سنكر_تيبوس_بور_كوديجو": "sncr.tipos.por_codigo",
    "سنكر_تيبوس_تيبو": "sncr.tipos.Tipo",
    "سنكر_تيبوس_سيجلا": "sncr.tipos.Sigla",
    "سنكر_تيبوس_ليميتيس": "sncr.tipos.Limites",
    "سنكر_تيبوس_وبتير": "sncr.tipos.obter",
    "سنكر_فهير_كاتيجورياس": "sncr.fhir.categorias",
    "سنكر_كلينت_ريديريسيونامينتو_ريكوسادو": "sncr.cliente.RedirecionamentoRecusado",
    "سنكر_كلينت_ريسولتادو_ينسيرتو": "sncr.cliente.ResultadoIncerto",
    "سنكر_كلينت_ريكويسيكاو_ريكوسادا": "sncr.cliente.RequisicaoRecusada",
    "سنكر_كلينت_سيم_بيرميساو": "sncr.cliente.SemPermissao",
    "سنكر_كلينت_سيم_نوميراكاو_ديسبونيفيل": "sncr.cliente.SemNumeracaoDisponivel",
    "سنكر_كلينت_كلينت": "sncr.cliente.Cliente",
    "سنكر_كلينت_كلينت_أغلق": "sncr.cliente.Cliente.close",
    "سنكر_كلينت_كلينت_نوميرار_كونترول_يسبيسيال": "sncr.cliente.Cliente.numerar_controle_especial",
    "سنكر_كلينت_كلينت_نوميرار_نوتيفيكاكاو": "sncr.cliente.Cliente.numerar_notificacao",
    "سنكر_كلينت_كونترول_يسبيسيال": "sncr.cliente.ControleEspecial",
    "سنكر_كلينت_ناو_اوتينتيكادو": "sncr.cliente.NaoAutenticado",
    "سنكر_كلينت_ناو_ينكونترادو": "sncr.cliente.NaoEncontrado",
    "سنكر_كلينت_نوتيفيكاكويس": "sncr.cliente.Notificacoes",
    "سنكر_كلينت_يرو_دي_كونيكساو": "sncr.cliente.ErroDeConexao",
    "سنكر_كلينت_يرو_سنكر": "sncr.cliente.ErroSncr",
    "سنكر_ليستاس_ديريفادوس": "sncr.listas.Derivados",
    "سنكر_ليستاس_سوبستانسيا": "sncr.listas.Substancia",
    "سنكر_ليستاس_فونت": "sncr.listas.Fonte",
    "سنكر_ليستاس_كلاسيفيكار": "sncr.listas.classificar",
    "سنكر_ليستاس_كلاسيفيكاكاو": "sncr.listas.Classificacao",
    "سنكر_ليستاس_ليستا": "sncr.listas.Lista",
    "سنكر_ليستاس_ليستا_2": "sncr.listas.lista",
    "سنكر_ليستاس_ليستاس": "sncr.listas.listas",
    "سنكر_نوميرو_ديكومبور": "sncr.numero.decompor",
    "سنكر_نوميرو_فاليدو": "sncr.numero.valido",
    "سنكر_نوميرو_فورماتار": "sncr.numero.formatar",
    "سنكر_نوميرو_فيكسا": "sncr.numero.Faixa",
    "سنكر_نوميرو_فيكسا_2": "sncr.numero.faixa",
    "سنكر_نوميرو_نورماليزار": "sncr.numero.normalizar",
    "سنكر_نوميرو_نوميرو": "sncr.numero.Numero",
}

SNCR_CONSTS = {
    "سنكر_تيبوس_سيجلا_NRA": "sncr.tipos.Sigla.NRA",
    "سنكر_تيبوس_سيجلا_NRB": "sncr.tipos.Sigla.NRB",
    "سنكر_تيبوس_سيجلا_NRB2": "sncr.tipos.Sigla.NRB2",
    "سنكر_تيبوس_سيجلا_NRR": "sncr.tipos.Sigla.NRR",
    "سنكر_تيبوس_سيجلا_NRT": "sncr.tipos.Sigla.NRT",
    "سنكر_تيبوس_سيجلا_RCE": "sncr.tipos.Sigla.RCE",
    "سنكر_تيبوس_سيجلا_RET": "sncr.tipos.Sigla.RET",
    "سنكر_فهير_سيستيما_LISTA": "sncr.fhir.SISTEMA_LISTA",
    "سنكر_فهير_سيستيما_ريسيتواريو": "sncr.fhir.SISTEMA_RECEITUARIO",
}

IMPORT_MODULES = ['sncr', 'sncr.cliente', 'sncr.fhir', 'sncr.listas', 'sncr.numero', 'sncr.tipos']
IMPORT_CHECK = r"(?<![\w.])(?:sncr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNCR_HELP = [
    "# sncr - مكتبة sncr للغة APL",
]

_SNCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sncr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNCR_CONSTS:
        return SNCR_CONSTS[word]
    if word in SNCR_FUNCS:
        return SNCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNCR_TOKEN.sub(_sncr_replace, text)

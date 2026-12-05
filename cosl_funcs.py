"""مولّد تلقائياً — مكتبة cosl لـ APL.

مكتبة cosl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cosl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COSL_FUNCS = {
    "كوسل_أنواع_اليرتينج_رول_فورمات": "cosl.types.AlertingRuleFormat",
    "كوسل_أنواع_ريكوردينج_رول_فورمات": "cosl.types.RecordingRuleFormat",
    "كوسل_أنواع_نوع_كونفيرت_ستوريد": "cosl.types.type_convert_stored",
    "كوسل_أنواع_وفيسيال_رول_ملف_عنصر": "cosl.types.OfficialRuleFileItem",
    "كوسل_أنواع_وفيسيال_رول_ملف_فورمات": "cosl.types.OfficialRuleFileFormat",
    "كوسل_جرافانا_داشبورد_جرافانا_داشبورد": "cosl.grafana_dashboard.GrafanaDashboard",
    "كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID": "cosl.grafana_dashboard.DashboardPath40UID",
    "كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID_جينيرات": "cosl.grafana_dashboard.DashboardPath40UID.generate",
    "كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID_هل_فاليد": "cosl.grafana_dashboard.DashboardPath40UID.is_valid",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي": "cosl.juju_topology.JujuTopology",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي_إلى_باجاج": "cosl.juju_topology.JujuTopology.to_baggage",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي_اس_قاموس": "cosl.juju_topology.JujuTopology.as_dict",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي_فروم_تشارم": "cosl.juju_topology.JujuTopology.from_charm",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي_فروم_قاموس": "cosl.juju_topology.JujuTopology.from_dict",
    "كوسل_جوجو_توبولوجي_جوجو_توبولوجي_هل_فاليد_ويد": "cosl.juju_topology.JujuTopology.is_valid_uuid",
    "كوسل_جوجو_توبولوجي_ينفاليد_UUID_خطأ": "cosl.juju_topology.InvalidUUIDError",
    "كوسل_روليس_اليرت_روليس": "cosl.rules.AlertRules",
    "كوسل_روليس_روليس": "cosl.rules.Rules",
    "كوسل_روليس_روليس_أضف": "cosl.rules.Rules.add",
    "كوسل_روليس_روليس_أضف_مسار": "cosl.rules.Rules.add_path",
    "كوسل_روليس_روليس_اس_قاموس": "cosl.rules.Rules.as_dict",
    "كوسل_روليس_روليس_ينجيكت_اند_فاليدات_روليس": "cosl.rules.Rules.inject_and_validate_rules",
    "كوسل_روليس_ريكوردينج_روليس": "cosl.rules.RecordingRules",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون": "cosl.rules_customization.AlertRulesCustomization",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_ابلي": "cosl.rules_customization.AlertRulesCustomization.apply",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_خطأ": "cosl.rules_customization.AlertRulesCustomizationError",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_ستشيما_خطأ": "cosl.rules_customization.AlertRulesCustomizationSchemaError",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_فاليداتيون_خطأ": "cosl.rules_customization.AlertRulesCustomizationValidationError",
    "كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_فروم_يامل": "cosl.rules_customization.AlertRulesCustomization.from_yaml",
    "كوسل_روليس_ينجيكت_نتيجة": "cosl.rules.InjectResult",
    "كوسل_روليس_ينفاليد_رول_مسار_خطأ": "cosl.rules.InvalidRulePathError",
    "كوسل_ريكونسيلير_وبسيرف_يفينتس": "cosl.reconciler.observe_events",
    "كوسل_كوس_تول_كوس_تول": "cosl.cos_tool.CosTool",
    "كوسل_كوس_تول_كوس_تول_ابلي_لابيل_ماتشيرس": "cosl.cos_tool.CosTool.apply_label_matchers",
    "كوسل_كوس_تول_كوس_تول_فاليدات_اليرت_جراوبس": "cosl.cos_tool.CosTool.validate_alert_groups",
    "كوسل_كوس_تول_كوس_تول_فاليدات_اليرت_روليس": "cosl.cos_tool.CosTool.validate_alert_rules",
    "كوسل_كوس_تول_كوس_تول_ينجيكت_لابيل_ماتشيرس": "cosl.cos_tool.CosTool.inject_label_matchers",
    "كوسل_كوس_تول_كونفيجور_ذاكرة_مؤقتة": "cosl.cos_tool.configure_cache",
    "كوسل_كوس_تول_ينسور_كويريتيب": "cosl.cos_tool.ensure_querytype",
    "كوسل_لوكي_لوجير_لوكي_هاندلير": "cosl.loki_logger.LokiHandler",
    "كوسل_لوكي_لوجير_لوكي_هاندلير_يميت": "cosl.loki_logger.LokiHandler.emit",
    "كوسل_لوكي_لوجير_لوكي_يميتير": "cosl.loki_logger.LokiEmitter",
    "كوسل_لوكي_لوجير_لوكي_يميتير_بويلد_بيلود": "cosl.loki_logger.LokiEmitter.build_payload",
    "كوسل_لوكي_لوجير_لوكي_يميتير_بويلد_لابيلس": "cosl.loki_logger.LokiEmitter.build_labels",
    "كوسل_لوكي_لوجير_لوكي_يميتير_فورمات_لابيل": "cosl.loki_logger.LokiEmitter.format_label",
    "كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج": "cosl.mandatory_relation_pairs.MandatoryRelationPairs",
    "كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج_جلب_ميسينج": "cosl.mandatory_relation_pairs.MandatoryRelationPairs.get_missing",
    "كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج_جلب_ميسينج_اس_نص": "cosl.mandatory_relation_pairs.MandatoryRelationPairs.get_missing_as_str",
    "كوسل_وتيلس_LZMA_أساس_64": "cosl.utils.LZMABase64",
    "كوسل_وتيلس_LZMA_أساس_64_ديكومبريس": "cosl.utils.LZMABase64.decompress",
    "كوسل_وتيلس_LZMA_أساس_64_كومبريس": "cosl.utils.LZMABase64.compress",
    "كوسل_وقت_فاليداتيون_هل_فاليد_تيميسبيك": "cosl.time_validation.is_valid_timespec",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_DS_يكستشانج_اب_بيانات": "cosl.interfaces.datasource_exchange.DSExchangeAppData",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_جرافانا_داتاساورك": "cosl.interfaces.datasource_exchange.GrafanaDatasource",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_جرافانا_ساورك_اب_بيانات": "cosl.interfaces.datasource_exchange.GrafanaSourceAppData",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_قاموس": "cosl.interfaces.datasource_exchange.DatasourceDict",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_يكستشانج": "cosl.interfaces.datasource_exchange.DatasourceExchange",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_يكستشانج_بوبليش": "cosl.interfaces.datasource_exchange.DatasourceExchange.publish",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_يندبوينت_فاليداتيون_خطأ": "cosl.interfaces.datasource_exchange.EndpointValidationError",
    "كوسل_ينتيرفاسيس_وتيلس_بيانات_فاليداتيون_خطأ": "cosl.interfaces.utils.DataValidationError",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل": "cosl.interfaces.utils.DatabagModel",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2": "cosl.interfaces.utils.DatabagModelV2",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2_حمّل": "cosl.interfaces.utils.DatabagModelV2.load",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2_فرّغ": "cosl.interfaces.utils.DatabagModelV2.dump",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_حمّل": "cosl.interfaces.utils.DatabagModel.load",
    "كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_فرّغ": "cosl.interfaces.utils.DatabagModel.dump",
}

COSL_CONSTS = {
    "كوسل_روليس_HOST_ميتريكس_ميسينج_RULE_NAME": "cosl.rules.HOST_METRICS_MISSING_RULE_NAME",
    "كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_DS_يكستشانج_ينتيرفاك_NAME": "cosl.interfaces.datasource_exchange.DS_EXCHANGE_INTERFACE_NAME",
}

IMPORT_MODULES = ['cosl', 'cosl.cos_tool', 'cosl.grafana_dashboard', 'cosl.interfaces.datasource_exchange', 'cosl.interfaces.utils', 'cosl.juju_topology', 'cosl.loki_logger', 'cosl.mandatory_relation_pairs', 'cosl.reconciler', 'cosl.rules', 'cosl.rules_customization', 'cosl.time_validation', 'cosl.types', 'cosl.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cosl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COSL_HELP = [
    "# cosl - مكتبة cosl للغة APL",
]

_COSL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cosl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COSL_CONSTS:
        return COSL_CONSTS[word]
    if word in COSL_FUNCS:
        return COSL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COSL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COSL_TOKEN.sub(_cosl_replace, text)

# مكتبة cosl للغة APL

مكتبة cosl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cosl`.

## التثبيت

```
عمار مكتبة تحميل cosl
```

أو من داخل مشروعك:

```apl
استورد cosl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cosl`، فلازم تكون متسطبة:

```
pip install cosl
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 66، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوسل_أنواع_اليرتينج_رول_فورمات` | `cosl.types.AlertingRuleFormat` | دالة |
| `كوسل_أنواع_ريكوردينج_رول_فورمات` | `cosl.types.RecordingRuleFormat` | دالة |
| `كوسل_أنواع_نوع_كونفيرت_ستوريد` | `cosl.types.type_convert_stored` | دالة |
| `كوسل_أنواع_وفيسيال_رول_ملف_عنصر` | `cosl.types.OfficialRuleFileItem` | دالة |
| `كوسل_أنواع_وفيسيال_رول_ملف_فورمات` | `cosl.types.OfficialRuleFileFormat` | دالة |
| `كوسل_جرافانا_داشبورد_جرافانا_داشبورد` | `cosl.grafana_dashboard.GrafanaDashboard` | دالة |
| `كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID` | `cosl.grafana_dashboard.DashboardPath40UID` | دالة |
| `كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID_جينيرات` | `cosl.grafana_dashboard.DashboardPath40UID.generate` | دالة |
| `كوسل_جرافانا_داشبورد_داشبورد_مسار_40_UID_هل_فاليد` | `cosl.grafana_dashboard.DashboardPath40UID.is_valid` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي` | `cosl.juju_topology.JujuTopology` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي_إلى_باجاج` | `cosl.juju_topology.JujuTopology.to_baggage` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي_اس_قاموس` | `cosl.juju_topology.JujuTopology.as_dict` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي_فروم_تشارم` | `cosl.juju_topology.JujuTopology.from_charm` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي_فروم_قاموس` | `cosl.juju_topology.JujuTopology.from_dict` | دالة |
| `كوسل_جوجو_توبولوجي_جوجو_توبولوجي_هل_فاليد_ويد` | `cosl.juju_topology.JujuTopology.is_valid_uuid` | دالة |
| `كوسل_جوجو_توبولوجي_ينفاليد_UUID_خطأ` | `cosl.juju_topology.InvalidUUIDError` | دالة |
| `كوسل_روليس_اليرت_روليس` | `cosl.rules.AlertRules` | دالة |
| `كوسل_روليس_روليس` | `cosl.rules.Rules` | دالة |
| `كوسل_روليس_روليس_أضف` | `cosl.rules.Rules.add` | دالة |
| `كوسل_روليس_روليس_أضف_مسار` | `cosl.rules.Rules.add_path` | دالة |
| `كوسل_روليس_روليس_اس_قاموس` | `cosl.rules.Rules.as_dict` | دالة |
| `كوسل_روليس_روليس_ينجيكت_اند_فاليدات_روليس` | `cosl.rules.Rules.inject_and_validate_rules` | دالة |
| `كوسل_روليس_ريكوردينج_روليس` | `cosl.rules.RecordingRules` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون` | `cosl.rules_customization.AlertRulesCustomization` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_ابلي` | `cosl.rules_customization.AlertRulesCustomization.apply` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_خطأ` | `cosl.rules_customization.AlertRulesCustomizationError` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_ستشيما_خطأ` | `cosl.rules_customization.AlertRulesCustomizationSchemaError` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_فاليداتيون_خطأ` | `cosl.rules_customization.AlertRulesCustomizationValidationError` | دالة |
| `كوسل_روليس_كوستوميزاتيون_اليرت_روليس_كوستوميزاتيون_فروم_يامل` | `cosl.rules_customization.AlertRulesCustomization.from_yaml` | دالة |
| `كوسل_روليس_ينجيكت_نتيجة` | `cosl.rules.InjectResult` | دالة |
| `كوسل_روليس_ينفاليد_رول_مسار_خطأ` | `cosl.rules.InvalidRulePathError` | دالة |
| `كوسل_ريكونسيلير_وبسيرف_يفينتس` | `cosl.reconciler.observe_events` | دالة |
| `كوسل_كوس_تول_كوس_تول` | `cosl.cos_tool.CosTool` | دالة |
| `كوسل_كوس_تول_كوس_تول_ابلي_لابيل_ماتشيرس` | `cosl.cos_tool.CosTool.apply_label_matchers` | دالة |
| `كوسل_كوس_تول_كوس_تول_فاليدات_اليرت_جراوبس` | `cosl.cos_tool.CosTool.validate_alert_groups` | دالة |
| `كوسل_كوس_تول_كوس_تول_فاليدات_اليرت_روليس` | `cosl.cos_tool.CosTool.validate_alert_rules` | دالة |
| `كوسل_كوس_تول_كوس_تول_ينجيكت_لابيل_ماتشيرس` | `cosl.cos_tool.CosTool.inject_label_matchers` | دالة |
| `كوسل_كوس_تول_كونفيجور_ذاكرة_مؤقتة` | `cosl.cos_tool.configure_cache` | دالة |
| `كوسل_كوس_تول_ينسور_كويريتيب` | `cosl.cos_tool.ensure_querytype` | دالة |
| `كوسل_لوكي_لوجير_لوكي_هاندلير` | `cosl.loki_logger.LokiHandler` | دالة |
| `كوسل_لوكي_لوجير_لوكي_هاندلير_يميت` | `cosl.loki_logger.LokiHandler.emit` | دالة |
| `كوسل_لوكي_لوجير_لوكي_يميتير` | `cosl.loki_logger.LokiEmitter` | دالة |
| `كوسل_لوكي_لوجير_لوكي_يميتير_بويلد_بيلود` | `cosl.loki_logger.LokiEmitter.build_payload` | دالة |
| `كوسل_لوكي_لوجير_لوكي_يميتير_بويلد_لابيلس` | `cosl.loki_logger.LokiEmitter.build_labels` | دالة |
| `كوسل_لوكي_لوجير_لوكي_يميتير_فورمات_لابيل` | `cosl.loki_logger.LokiEmitter.format_label` | دالة |
| `كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج` | `cosl.mandatory_relation_pairs.MandatoryRelationPairs` | دالة |
| `كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج_جلب_ميسينج` | `cosl.mandatory_relation_pairs.MandatoryRelationPairs.get_missing` | دالة |
| `كوسل_مانداتوري_ريلاتيون_أزواج_مانداتوري_ريلاتيون_أزواج_جلب_ميسينج_اس_نص` | `cosl.mandatory_relation_pairs.MandatoryRelationPairs.get_missing_as_str` | دالة |
| `كوسل_وتيلس_LZMA_أساس_64` | `cosl.utils.LZMABase64` | دالة |
| `كوسل_وتيلس_LZMA_أساس_64_ديكومبريس` | `cosl.utils.LZMABase64.decompress` | دالة |
| `كوسل_وتيلس_LZMA_أساس_64_كومبريس` | `cosl.utils.LZMABase64.compress` | دالة |
| `كوسل_وقت_فاليداتيون_هل_فاليد_تيميسبيك` | `cosl.time_validation.is_valid_timespec` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_DS_يكستشانج_اب_بيانات` | `cosl.interfaces.datasource_exchange.DSExchangeAppData` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_جرافانا_داتاساورك` | `cosl.interfaces.datasource_exchange.GrafanaDatasource` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_جرافانا_ساورك_اب_بيانات` | `cosl.interfaces.datasource_exchange.GrafanaSourceAppData` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_قاموس` | `cosl.interfaces.datasource_exchange.DatasourceDict` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_يكستشانج` | `cosl.interfaces.datasource_exchange.DatasourceExchange` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_داتاساورك_يكستشانج_بوبليش` | `cosl.interfaces.datasource_exchange.DatasourceExchange.publish` | دالة |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_يندبوينت_فاليداتيون_خطأ` | `cosl.interfaces.datasource_exchange.EndpointValidationError` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_بيانات_فاليداتيون_خطأ` | `cosl.interfaces.utils.DataValidationError` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل` | `cosl.interfaces.utils.DatabagModel` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2` | `cosl.interfaces.utils.DatabagModelV2` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2_حمّل` | `cosl.interfaces.utils.DatabagModelV2.load` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_V_2_فرّغ` | `cosl.interfaces.utils.DatabagModelV2.dump` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_حمّل` | `cosl.interfaces.utils.DatabagModel.load` | دالة |
| `كوسل_ينتيرفاسيس_وتيلس_داتاباج_موديل_فرّغ` | `cosl.interfaces.utils.DatabagModel.dump` | دالة |
| `كوسل_روليس_HOST_ميتريكس_ميسينج_RULE_NAME` | `cosl.rules.HOST_METRICS_MISSING_RULE_NAME` | ثابت |
| `كوسل_ينتيرفاسيس_داتاساورك_يكستشانج_DS_يكستشانج_ينتيرفاك_NAME` | `cosl.interfaces.datasource_exchange.DS_EXCHANGE_INTERFACE_NAME` | ثابت |

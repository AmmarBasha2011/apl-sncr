# مكتبة sncr للغة APL

مكتبة sncr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sncr`.

## التثبيت

```
عمار مكتبة تحميل sncr
```

أو من داخل مشروعك:

```apl
استورد sncr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sncr`، فلازم تكون متسطبة:

```
pip install sncr
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 37، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سنكر_تيبوس_بارا_ليستا` | `sncr.tipos.para_lista` | دالة |
| `سنكر_تيبوس_بور_كوديجو` | `sncr.tipos.por_codigo` | دالة |
| `سنكر_تيبوس_تيبو` | `sncr.tipos.Tipo` | دالة |
| `سنكر_تيبوس_سيجلا` | `sncr.tipos.Sigla` | دالة |
| `سنكر_تيبوس_ليميتيس` | `sncr.tipos.Limites` | دالة |
| `سنكر_تيبوس_وبتير` | `sncr.tipos.obter` | دالة |
| `سنكر_فهير_كاتيجورياس` | `sncr.fhir.categorias` | دالة |
| `سنكر_كلينت_ريديريسيونامينتو_ريكوسادو` | `sncr.cliente.RedirecionamentoRecusado` | دالة |
| `سنكر_كلينت_ريسولتادو_ينسيرتو` | `sncr.cliente.ResultadoIncerto` | دالة |
| `سنكر_كلينت_ريكويسيكاو_ريكوسادا` | `sncr.cliente.RequisicaoRecusada` | دالة |
| `سنكر_كلينت_سيم_بيرميساو` | `sncr.cliente.SemPermissao` | دالة |
| `سنكر_كلينت_سيم_نوميراكاو_ديسبونيفيل` | `sncr.cliente.SemNumeracaoDisponivel` | دالة |
| `سنكر_كلينت_كلينت` | `sncr.cliente.Cliente` | دالة |
| `سنكر_كلينت_كلينت_أغلق` | `sncr.cliente.Cliente.close` | دالة |
| `سنكر_كلينت_كلينت_نوميرار_كونترول_يسبيسيال` | `sncr.cliente.Cliente.numerar_controle_especial` | دالة |
| `سنكر_كلينت_كلينت_نوميرار_نوتيفيكاكاو` | `sncr.cliente.Cliente.numerar_notificacao` | دالة |
| `سنكر_كلينت_كونترول_يسبيسيال` | `sncr.cliente.ControleEspecial` | دالة |
| `سنكر_كلينت_ناو_اوتينتيكادو` | `sncr.cliente.NaoAutenticado` | دالة |
| `سنكر_كلينت_ناو_ينكونترادو` | `sncr.cliente.NaoEncontrado` | دالة |
| `سنكر_كلينت_نوتيفيكاكويس` | `sncr.cliente.Notificacoes` | دالة |
| `سنكر_كلينت_يرو_دي_كونيكساو` | `sncr.cliente.ErroDeConexao` | دالة |
| `سنكر_كلينت_يرو_سنكر` | `sncr.cliente.ErroSncr` | دالة |
| `سنكر_ليستاس_ديريفادوس` | `sncr.listas.Derivados` | دالة |
| `سنكر_ليستاس_سوبستانسيا` | `sncr.listas.Substancia` | دالة |
| `سنكر_ليستاس_فونت` | `sncr.listas.Fonte` | دالة |
| `سنكر_ليستاس_كلاسيفيكار` | `sncr.listas.classificar` | دالة |
| `سنكر_ليستاس_كلاسيفيكاكاو` | `sncr.listas.Classificacao` | دالة |
| `سنكر_ليستاس_ليستا` | `sncr.listas.Lista` | دالة |
| `سنكر_ليستاس_ليستا_2` | `sncr.listas.lista` | دالة |
| `سنكر_ليستاس_ليستاس` | `sncr.listas.listas` | دالة |
| `سنكر_نوميرو_ديكومبور` | `sncr.numero.decompor` | دالة |
| `سنكر_نوميرو_فاليدو` | `sncr.numero.valido` | دالة |
| `سنكر_نوميرو_فورماتار` | `sncr.numero.formatar` | دالة |
| `سنكر_نوميرو_فيكسا` | `sncr.numero.Faixa` | دالة |
| `سنكر_نوميرو_فيكسا_2` | `sncr.numero.faixa` | دالة |
| `سنكر_نوميرو_نورماليزار` | `sncr.numero.normalizar` | دالة |
| `سنكر_نوميرو_نوميرو` | `sncr.numero.Numero` | دالة |
| `سنكر_تيبوس_سيجلا_NRA` | `sncr.tipos.Sigla.NRA` | ثابت |
| `سنكر_تيبوس_سيجلا_NRB` | `sncr.tipos.Sigla.NRB` | ثابت |
| `سنكر_تيبوس_سيجلا_NRB2` | `sncr.tipos.Sigla.NRB2` | ثابت |
| `سنكر_تيبوس_سيجلا_NRR` | `sncr.tipos.Sigla.NRR` | ثابت |
| `سنكر_تيبوس_سيجلا_NRT` | `sncr.tipos.Sigla.NRT` | ثابت |
| `سنكر_تيبوس_سيجلا_RCE` | `sncr.tipos.Sigla.RCE` | ثابت |
| `سنكر_تيبوس_سيجلا_RET` | `sncr.tipos.Sigla.RET` | ثابت |
| `سنكر_فهير_سيستيما_LISTA` | `sncr.fhir.SISTEMA_LISTA` | ثابت |
| `سنكر_فهير_سيستيما_ريسيتواريو` | `sncr.fhir.SISTEMA_RECEITUARIO` | ثابت |

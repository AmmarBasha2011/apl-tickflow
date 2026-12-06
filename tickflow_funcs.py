"""مولّد تلقائياً — مكتبة tickflow لـ APL.

مكتبة tickflow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tickflow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TICKFLOW_FUNCS = {
    "تيكفلو_جينيراتيد_موديل_ابي_خطأ": "tickflow.generated_model.ApiError",
    "تيكفلو_جينيراتيد_موديل_بالانك_شيت_ريسبونس": "tickflow.generated_model.BalanceSheetResponse",
    "تيكفلو_جينيراتيد_موديل_بالانك_شيت_ريكورد": "tickflow.generated_model.BalanceSheetRecord",
    "تيكفلو_جينيراتيد_موديل_ديبث_باتش_ريسبونس": "tickflow.generated_model.DepthBatchResponse",
    "تيكفلو_جينيراتيد_موديل_ديبث_باتش_كويري": "tickflow.generated_model.DepthBatchQuery",
    "تيكفلو_جينيراتيد_موديل_ديبث_ريسبونس": "tickflow.generated_model.DepthResponse",
    "تيكفلو_جينيراتيد_موديل_ديبث_كويري": "tickflow.generated_model.DepthQuery",
    "تيكفلو_جينيراتيد_موديل_شاريس_ريسبونس": "tickflow.generated_model.SharesResponse",
    "تيكفلو_جينيراتيد_موديل_شاريس_ريكورد": "tickflow.generated_model.SharesRecord",
    "تيكفلو_جينيراتيد_موديل_فينانسيالس_كويري": "tickflow.generated_model.FinancialsQuery",
    "تيكفلو_جينيراتيد_موديل_كاش_فلو_ريسبونس": "tickflow.generated_model.CashFlowResponse",
    "تيكفلو_جينيراتيد_موديل_كاش_فلو_ريكورد": "tickflow.generated_model.CashFlowRecord",
    "تيكفلو_جينيراتيد_موديل_كلين": "tickflow.generated_model.Kline",
    "تيكفلو_جينيراتيد_موديل_كلينيس_باتش_ريسبونس": "tickflow.generated_model.KlinesBatchResponse",
    "تيكفلو_جينيراتيد_موديل_كلينيس_باتش_كويري": "tickflow.generated_model.KlinesBatchQuery",
    "تيكفلو_جينيراتيد_موديل_كلينيس_ريسبونس": "tickflow.generated_model.KlinesResponse",
    "تيكفلو_جينيراتيد_موديل_كلينيس_كويري": "tickflow.generated_model.KlinesQuery",
    "تيكفلو_جينيراتيد_موديل_كن_يكويتي_كوت_يكست": "tickflow.generated_model.CnEquityQuoteExt",
    "تيكفلو_جينيراتيد_موديل_كن_يكويتي_ينسترومينت_يكست": "tickflow.generated_model.CnEquityInstrumentExt",
    "تيكفلو_جينيراتيد_موديل_كوت": "tickflow.generated_model.Quote",
    "تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_1": "tickflow.generated_model.QuoteExtension1",
    "تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_2": "tickflow.generated_model.QuoteExtension2",
    "تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_3": "tickflow.generated_model.QuoteExtension3",
    "تيكفلو_جينيراتيد_موديل_كوتيس_ريسبونس": "tickflow.generated_model.QuotesResponse",
    "تيكفلو_جينيراتيد_موديل_كوتيس_ريكويست": "tickflow.generated_model.QuotesRequest",
    "تيكفلو_جينيراتيد_موديل_كوتيس_كويري": "tickflow.generated_model.QuotesQuery",
    "تيكفلو_جينيراتيد_موديل_كومباكت_كلين_بيانات": "tickflow.generated_model.CompactKlineData",
    "تيكفلو_جينيراتيد_موديل_ماركيت_ديبث": "tickflow.generated_model.MarketDepth",
    "تيكفلو_جينيراتيد_موديل_ميتريكس_ريسبونس": "tickflow.generated_model.MetricsResponse",
    "تيكفلو_جينيراتيد_موديل_ميتريكس_ريكورد": "tickflow.generated_model.MetricsRecord",
    "تيكفلو_جينيراتيد_موديل_هك_يكويتي_كوت_يكست": "tickflow.generated_model.HkEquityQuoteExt",
    "تيكفلو_جينيراتيد_موديل_هك_يكويتي_ينسترومينت_يكست": "tickflow.generated_model.HkEquityInstrumentExt",
    "تيكفلو_جينيراتيد_موديل_وس_يكويتي_كوت_يكست": "tickflow.generated_model.UsEquityQuoteExt",
    "تيكفلو_جينيراتيد_موديل_وس_يكويتي_ينسترومينت_يكست": "tickflow.generated_model.UsEquityInstrumentExt",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس": "tickflow.generated_model.Universe",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_باتش_ريسبونس": "tickflow.generated_model.UniverseBatchResponse",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_باتش_ريكويست": "tickflow.generated_model.UniverseBatchRequest",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_ديتيل": "tickflow.generated_model.UniverseDetail",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_ديتيل_ريسبونس": "tickflow.generated_model.UniverseDetailResponse",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_سوماري": "tickflow.generated_model.UniverseSummary",
    "تيكفلو_جينيراتيد_موديل_ونيفيرس_قائمة_ريسبونس": "tickflow.generated_model.UniverseListResponse",
    "تيكفلو_جينيراتيد_موديل_يكس_عامل_ينتري": "tickflow.generated_model.ExFactorEntry",
    "تيكفلو_جينيراتيد_موديل_يكس_فاكتورس_ريسبونس": "tickflow.generated_model.ExFactorsResponse",
    "تيكفلو_جينيراتيد_موديل_يكس_فاكتورس_كويري": "tickflow.generated_model.ExFactorsQuery",
    "تيكفلو_جينيراتيد_موديل_يكستشانج_قائمة_ريسبونس": "tickflow.generated_model.ExchangeListResponse",
    "تيكفلو_جينيراتيد_موديل_يكستشانج_معلومات": "tickflow.generated_model.ExchangeInfo",
    "تيكفلو_جينيراتيد_موديل_يكستشانج_ينسترومينتس_ريسبونس": "tickflow.generated_model.ExchangeInstrumentsResponse",
    "تيكفلو_جينيراتيد_موديل_يكستشانج_ينسترومينتس_كويري": "tickflow.generated_model.ExchangeInstrumentsQuery",
    "تيكفلو_جينيراتيد_موديل_ينترادي_باتش_ريسبونس": "tickflow.generated_model.IntradayBatchResponse",
    "تيكفلو_جينيراتيد_موديل_ينترادي_باتش_كويري": "tickflow.generated_model.IntradayBatchQuery",
    "تيكفلو_جينيراتيد_موديل_ينترادي_ريسبونس": "tickflow.generated_model.IntradayResponse",
    "تيكفلو_جينيراتيد_موديل_ينترادي_كويري": "tickflow.generated_model.IntradayQuery",
    "تيكفلو_جينيراتيد_موديل_ينترادي_ونيفيرس_كويري": "tickflow.generated_model.IntradayUniverseQuery",
    "تيكفلو_جينيراتيد_موديل_ينسترومينت": "tickflow.generated_model.Instrument",
    "تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_1": "tickflow.generated_model.InstrumentExt1",
    "تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_2": "tickflow.generated_model.InstrumentExt2",
    "تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_3": "tickflow.generated_model.InstrumentExt3",
    "تيكفلو_جينيراتيد_موديل_ينسترومينتس_ريسبونس": "tickflow.generated_model.InstrumentsResponse",
    "تيكفلو_جينيراتيد_موديل_ينسترومينتس_ريكويست": "tickflow.generated_model.InstrumentsRequest",
    "تيكفلو_جينيراتيد_موديل_ينسترومينتس_كويري": "tickflow.generated_model.InstrumentsQuery",
    "تيكفلو_جينيراتيد_موديل_ينكوم_ريسبونس": "tickflow.generated_model.IncomeResponse",
    "تيكفلو_جينيراتيد_موديل_ينكوم_ريكورد": "tickflow.generated_model.IncomeRecord",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق": "tickflow.resources.stream.AsyncMarketStream",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_أغلق": "tickflow.resources.stream.AsyncMarketStream.close",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_سوبسكريب": "tickflow.resources.stream.AsyncMarketStream.subscribe",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_خطأ": "tickflow.resources.stream.AsyncMarketStream.on_error",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_ديبث": "tickflow.resources.stream.AsyncMarketStream.on_depth",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_كوتيس": "tickflow.resources.stream.AsyncMarketStream.on_quotes",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_كونيكت": "tickflow.resources.stream.AsyncMarketStream.connect",
    "تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_ونسوبسكريب": "tickflow.resources.stream.AsyncMarketStream.unsubscribe",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق": "tickflow.resources.stream.MarketStream",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_أغلق": "tickflow.resources.stream.MarketStream.close",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_سوبسكريب": "tickflow.resources.stream.MarketStream.subscribe",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_خطأ": "tickflow.resources.stream.MarketStream.on_error",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_ديبث": "tickflow.resources.stream.MarketStream.on_depth",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_كوتيس": "tickflow.resources.stream.MarketStream.on_quotes",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_كونيكت": "tickflow.resources.stream.MarketStream.connect",
    "تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_ونسوبسكريب": "tickflow.resources.stream.MarketStream.unsubscribe",
    "تيكفلو_ريساورسيس_ديبث_اسينك_ديبث": "tickflow.resources.depth.AsyncDepth",
    "تيكفلو_ريساورسيس_ديبث_اسينك_ديبث_باتش": "tickflow.resources.depth.AsyncDepth.batch",
    "تيكفلو_ريساورسيس_ديبث_اسينك_ديبث_جلب": "tickflow.resources.depth.AsyncDepth.get",
    "تيكفلو_ريساورسيس_ديبث_ديبث": "tickflow.resources.depth.Depth",
    "تيكفلو_ريساورسيس_ديبث_ديبث_باتش": "tickflow.resources.depth.Depth.batch",
    "تيكفلو_ريساورسيس_ديبث_ديبث_جلب": "tickflow.resources.depth.Depth.get",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق": "tickflow.resources.realtime.AsyncQuoteStream",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_أغلق": "tickflow.resources.realtime.AsyncQuoteStream.close",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_سوبسكريب": "tickflow.resources.realtime.AsyncQuoteStream.subscribe",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_عند_خطأ": "tickflow.resources.realtime.AsyncQuoteStream.on_error",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_عند_كوتيس": "tickflow.resources.realtime.AsyncQuoteStream.on_quotes",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_كونيكت": "tickflow.resources.realtime.AsyncQuoteStream.connect",
    "تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_ونسوبسكريب": "tickflow.resources.realtime.AsyncQuoteStream.unsubscribe",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق": "tickflow.resources.realtime.QuoteStream",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_أغلق": "tickflow.resources.realtime.QuoteStream.close",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_سوبسكريب": "tickflow.resources.realtime.QuoteStream.subscribe",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_عند_خطأ": "tickflow.resources.realtime.QuoteStream.on_error",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_عند_كوتيس": "tickflow.resources.realtime.QuoteStream.on_quotes",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_كونيكت": "tickflow.resources.realtime.QuoteStream.connect",
    "تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_ونسوبسكريب": "tickflow.resources.realtime.QuoteStream.unsubscribe",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس": "tickflow.resources.financials.AsyncFinancials",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_بالانك_شيت": "tickflow.resources.financials.AsyncFinancials.balance_sheet",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_شاريس": "tickflow.resources.financials.AsyncFinancials.shares",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_كاش_فلو": "tickflow.resources.financials.AsyncFinancials.cash_flow",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_ميتريكس": "tickflow.resources.financials.AsyncFinancials.metrics",
    "تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_ينكوم": "tickflow.resources.financials.AsyncFinancials.income",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس": "tickflow.resources.financials.Financials",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_بالانك_شيت": "tickflow.resources.financials.Financials.balance_sheet",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_شاريس": "tickflow.resources.financials.Financials.shares",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_كاش_فلو": "tickflow.resources.financials.Financials.cash_flow",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_ميتريكس": "tickflow.resources.financials.Financials.metrics",
    "تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_ينكوم": "tickflow.resources.financials.Financials.income",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس": "tickflow.resources.klines.AsyncKlines",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_باتش": "tickflow.resources.klines.AsyncKlines.batch",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_جلب": "tickflow.resources.klines.AsyncKlines.get",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_يكس_فاكتورس": "tickflow.resources.klines.AsyncKlines.ex_factors",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي": "tickflow.resources.klines.AsyncKlines.intraday",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي_باتش": "tickflow.resources.klines.AsyncKlines.intraday_batch",
    "تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي_ونيفيرس": "tickflow.resources.klines.AsyncKlines.intraday_universe",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس": "tickflow.resources.klines.Klines",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_باتش": "tickflow.resources.klines.Klines.batch",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_جلب": "tickflow.resources.klines.Klines.get",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_يكس_فاكتورس": "tickflow.resources.klines.Klines.ex_factors",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي": "tickflow.resources.klines.Klines.intraday",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي_باتش": "tickflow.resources.klines.Klines.intraday_batch",
    "تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي_ونيفيرس": "tickflow.resources.klines.Klines.intraday_universe",
    "تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس": "tickflow.resources.quotes.AsyncQuotes",
    "تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب": "tickflow.resources.quotes.AsyncQuotes.get",
    "تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب_حسب_سيمبولس": "tickflow.resources.quotes.AsyncQuotes.get_by_symbols",
    "تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب_حسب_ونيفيرسيس": "tickflow.resources.quotes.AsyncQuotes.get_by_universes",
    "تيكفلو_ريساورسيس_كوتيس_كوتيس": "tickflow.resources.quotes.Quotes",
    "تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب": "tickflow.resources.quotes.Quotes.get",
    "تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب_حسب_سيمبولس": "tickflow.resources.quotes.Quotes.get_by_symbols",
    "تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب_حسب_ونيفيرسيس": "tickflow.resources.quotes.Quotes.get_by_universes",
    "تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس": "tickflow.resources.universes.AsyncUniverses",
    "تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_باتش": "tickflow.resources.universes.AsyncUniverses.batch",
    "تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_جلب": "tickflow.resources.universes.AsyncUniverses.get",
    "تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_قائمة": "tickflow.resources.universes.AsyncUniverses.list",
    "تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس": "tickflow.resources.universes.Universes",
    "تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_باتش": "tickflow.resources.universes.Universes.batch",
    "تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_جلب": "tickflow.resources.universes.Universes.get",
    "تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_قائمة": "tickflow.resources.universes.Universes.list",
    "تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس": "tickflow.resources.exchanges.AsyncExchanges",
    "تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس_جلب_ينسترومينتس": "tickflow.resources.exchanges.AsyncExchanges.get_instruments",
    "تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس_قائمة": "tickflow.resources.exchanges.AsyncExchanges.list",
    "تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس": "tickflow.resources.exchanges.Exchanges",
    "تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس_جلب_ينسترومينتس": "tickflow.resources.exchanges.Exchanges.get_instruments",
    "تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس_قائمة": "tickflow.resources.exchanges.Exchanges.list",
    "تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس": "tickflow.resources.instruments.AsyncInstruments",
    "تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس_باتش": "tickflow.resources.instruments.AsyncInstruments.batch",
    "تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس_جلب": "tickflow.resources.instruments.AsyncInstruments.get",
    "تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس": "tickflow.resources.instruments.Instruments",
    "تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس_باتش": "tickflow.resources.instruments.Instruments.batch",
    "تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس_جلب": "tickflow.resources.instruments.Instruments.get",
    "تيكفلو_كلينت_اسينك_تيك_فلو": "tickflow.client.AsyncTickFlow",
    "تيكفلو_كلينت_اسينك_تيك_فلو_أغلق": "tickflow.client.AsyncTickFlow.close",
    "تيكفلو_كلينت_اسينك_تيك_فلو_فري": "tickflow.client.AsyncTickFlow.free",
    "تيكفلو_كلينت_تيك_فلو": "tickflow.client.TickFlow",
    "تيكفلو_كلينت_تيك_فلو_أغلق": "tickflow.client.TickFlow.close",
    "تيكفلو_كلينت_تيك_فلو_فري": "tickflow.client.TickFlow.free",
    "تيكفلو_وتيلس_جلب_ريجيون_تيميزون": "tickflow.utils.get_region_timezone",
    "تيكفلو_وتيلس_جلب_ينسترومينت_ريجيون": "tickflow.utils.get_instrument_region",
    "تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تاريخ_ووقت": "tickflow.utils.instrument_timestamp_to_datetime",
    "تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تراد_تاريخ": "tickflow.utils.instrument_timestamp_to_trade_date",
    "تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تراد_وقت": "tickflow.utils.instrument_timestamp_to_trade_time",
}

TICKFLOW_CONSTS = {
    "تيكفلو_ريساورسيس_تدفق_TYPE_تشيكينج": "tickflow.resources.stream.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_ديبث_TYPE_تشيكينج": "tickflow.resources.depth.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_ديبث_افتراضي_DEPTH_BATCH_SIZE": "tickflow.resources.depth.DEFAULT_DEPTH_BATCH_SIZE",
    "تيكفلو_ريساورسيس_ريلتيم_TYPE_تشيكينج": "tickflow.resources.realtime.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_فينانسيالس_MAX_فينانسيال_سيمبولس": "tickflow.resources.financials.MAX_FINANCIAL_SYMBOLS",
    "تيكفلو_ريساورسيس_فينانسيالس_TYPE_تشيكينج": "tickflow.resources.financials.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_كلينيس_MAX_سيمبولس_PER_BATCH": "tickflow.resources.klines.MAX_SYMBOLS_PER_BATCH",
    "تيكفلو_ريساورسيس_كلينيس_TYPE_تشيكينج": "tickflow.resources.klines.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_كوتيس_TYPE_تشيكينج": "tickflow.resources.quotes.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_ونيفيرسيس_TYPE_تشيكينج": "tickflow.resources.universes.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_يكستشانجيس_TYPE_تشيكينج": "tickflow.resources.exchanges.TYPE_CHECKING",
    "تيكفلو_ريساورسيس_ينسترومينتس_TYPE_تشيكينج": "tickflow.resources.instruments.TYPE_CHECKING",
    "تيكفلو_كلينت_افتراضي_MAX_ريتريس": "tickflow.client.DEFAULT_MAX_RETRIES",
}

IMPORT_MODULES = ['tickflow', 'tickflow.client', 'tickflow.generated_model', 'tickflow.resources.depth', 'tickflow.resources.exchanges', 'tickflow.resources.financials', 'tickflow.resources.instruments', 'tickflow.resources.klines', 'tickflow.resources.quotes', 'tickflow.resources.realtime', 'tickflow.resources.stream', 'tickflow.resources.universes', 'tickflow.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tickflow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TICKFLOW_HELP = [
    "# tickflow - مكتبة tickflow للغة APL",
]

_TICKFLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tickflow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TICKFLOW_CONSTS:
        return TICKFLOW_CONSTS[word]
    if word in TICKFLOW_FUNCS:
        return TICKFLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TICKFLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TICKFLOW_TOKEN.sub(_tickflow_replace, text)

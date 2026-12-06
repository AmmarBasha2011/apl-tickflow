# مكتبة tickflow للغة APL

مكتبة tickflow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tickflow`.

## التثبيت

```
عمار مكتبة تحميل tickflow
```

أو من داخل مشروعك:

```apl
استورد tickflow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tickflow`، فلازم تكون متسطبة:

```
pip install tickflow
```

## الكلمات اللي بتضيفها

**176 عنصراً عربياً** (الدوال: 163، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكفلو_جينيراتيد_موديل_ابي_خطأ` | `tickflow.generated_model.ApiError` | دالة |
| `تيكفلو_جينيراتيد_موديل_بالانك_شيت_ريسبونس` | `tickflow.generated_model.BalanceSheetResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_بالانك_شيت_ريكورد` | `tickflow.generated_model.BalanceSheetRecord` | دالة |
| `تيكفلو_جينيراتيد_موديل_ديبث_باتش_ريسبونس` | `tickflow.generated_model.DepthBatchResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ديبث_باتش_كويري` | `tickflow.generated_model.DepthBatchQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ديبث_ريسبونس` | `tickflow.generated_model.DepthResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ديبث_كويري` | `tickflow.generated_model.DepthQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_شاريس_ريسبونس` | `tickflow.generated_model.SharesResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_شاريس_ريكورد` | `tickflow.generated_model.SharesRecord` | دالة |
| `تيكفلو_جينيراتيد_موديل_فينانسيالس_كويري` | `tickflow.generated_model.FinancialsQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_كاش_فلو_ريسبونس` | `tickflow.generated_model.CashFlowResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_كاش_فلو_ريكورد` | `tickflow.generated_model.CashFlowRecord` | دالة |
| `تيكفلو_جينيراتيد_موديل_كلين` | `tickflow.generated_model.Kline` | دالة |
| `تيكفلو_جينيراتيد_موديل_كلينيس_باتش_ريسبونس` | `tickflow.generated_model.KlinesBatchResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_كلينيس_باتش_كويري` | `tickflow.generated_model.KlinesBatchQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_كلينيس_ريسبونس` | `tickflow.generated_model.KlinesResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_كلينيس_كويري` | `tickflow.generated_model.KlinesQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_كن_يكويتي_كوت_يكست` | `tickflow.generated_model.CnEquityQuoteExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_كن_يكويتي_ينسترومينت_يكست` | `tickflow.generated_model.CnEquityInstrumentExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوت` | `tickflow.generated_model.Quote` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_1` | `tickflow.generated_model.QuoteExtension1` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_2` | `tickflow.generated_model.QuoteExtension2` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوت_يكستينسيون_3` | `tickflow.generated_model.QuoteExtension3` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوتيس_ريسبونس` | `tickflow.generated_model.QuotesResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوتيس_ريكويست` | `tickflow.generated_model.QuotesRequest` | دالة |
| `تيكفلو_جينيراتيد_موديل_كوتيس_كويري` | `tickflow.generated_model.QuotesQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_كومباكت_كلين_بيانات` | `tickflow.generated_model.CompactKlineData` | دالة |
| `تيكفلو_جينيراتيد_موديل_ماركيت_ديبث` | `tickflow.generated_model.MarketDepth` | دالة |
| `تيكفلو_جينيراتيد_موديل_ميتريكس_ريسبونس` | `tickflow.generated_model.MetricsResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ميتريكس_ريكورد` | `tickflow.generated_model.MetricsRecord` | دالة |
| `تيكفلو_جينيراتيد_موديل_هك_يكويتي_كوت_يكست` | `tickflow.generated_model.HkEquityQuoteExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_هك_يكويتي_ينسترومينت_يكست` | `tickflow.generated_model.HkEquityInstrumentExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_وس_يكويتي_كوت_يكست` | `tickflow.generated_model.UsEquityQuoteExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_وس_يكويتي_ينسترومينت_يكست` | `tickflow.generated_model.UsEquityInstrumentExt` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس` | `tickflow.generated_model.Universe` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_باتش_ريسبونس` | `tickflow.generated_model.UniverseBatchResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_باتش_ريكويست` | `tickflow.generated_model.UniverseBatchRequest` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_ديتيل` | `tickflow.generated_model.UniverseDetail` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_ديتيل_ريسبونس` | `tickflow.generated_model.UniverseDetailResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_سوماري` | `tickflow.generated_model.UniverseSummary` | دالة |
| `تيكفلو_جينيراتيد_موديل_ونيفيرس_قائمة_ريسبونس` | `tickflow.generated_model.UniverseListResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكس_عامل_ينتري` | `tickflow.generated_model.ExFactorEntry` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكس_فاكتورس_ريسبونس` | `tickflow.generated_model.ExFactorsResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكس_فاكتورس_كويري` | `tickflow.generated_model.ExFactorsQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكستشانج_قائمة_ريسبونس` | `tickflow.generated_model.ExchangeListResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكستشانج_معلومات` | `tickflow.generated_model.ExchangeInfo` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكستشانج_ينسترومينتس_ريسبونس` | `tickflow.generated_model.ExchangeInstrumentsResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_يكستشانج_ينسترومينتس_كويري` | `tickflow.generated_model.ExchangeInstrumentsQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينترادي_باتش_ريسبونس` | `tickflow.generated_model.IntradayBatchResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينترادي_باتش_كويري` | `tickflow.generated_model.IntradayBatchQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينترادي_ريسبونس` | `tickflow.generated_model.IntradayResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينترادي_كويري` | `tickflow.generated_model.IntradayQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينترادي_ونيفيرس_كويري` | `tickflow.generated_model.IntradayUniverseQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينت` | `tickflow.generated_model.Instrument` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_1` | `tickflow.generated_model.InstrumentExt1` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_2` | `tickflow.generated_model.InstrumentExt2` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينت_يكست_3` | `tickflow.generated_model.InstrumentExt3` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينتس_ريسبونس` | `tickflow.generated_model.InstrumentsResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينتس_ريكويست` | `tickflow.generated_model.InstrumentsRequest` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينسترومينتس_كويري` | `tickflow.generated_model.InstrumentsQuery` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينكوم_ريسبونس` | `tickflow.generated_model.IncomeResponse` | دالة |
| `تيكفلو_جينيراتيد_موديل_ينكوم_ريكورد` | `tickflow.generated_model.IncomeRecord` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق` | `tickflow.resources.stream.AsyncMarketStream` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_أغلق` | `tickflow.resources.stream.AsyncMarketStream.close` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_سوبسكريب` | `tickflow.resources.stream.AsyncMarketStream.subscribe` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_خطأ` | `tickflow.resources.stream.AsyncMarketStream.on_error` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_ديبث` | `tickflow.resources.stream.AsyncMarketStream.on_depth` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_عند_كوتيس` | `tickflow.resources.stream.AsyncMarketStream.on_quotes` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_كونيكت` | `tickflow.resources.stream.AsyncMarketStream.connect` | دالة |
| `تيكفلو_ريساورسيس_تدفق_اسينك_ماركيت_تدفق_ونسوبسكريب` | `tickflow.resources.stream.AsyncMarketStream.unsubscribe` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق` | `tickflow.resources.stream.MarketStream` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_أغلق` | `tickflow.resources.stream.MarketStream.close` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_سوبسكريب` | `tickflow.resources.stream.MarketStream.subscribe` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_خطأ` | `tickflow.resources.stream.MarketStream.on_error` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_ديبث` | `tickflow.resources.stream.MarketStream.on_depth` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_عند_كوتيس` | `tickflow.resources.stream.MarketStream.on_quotes` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_كونيكت` | `tickflow.resources.stream.MarketStream.connect` | دالة |
| `تيكفلو_ريساورسيس_تدفق_ماركيت_تدفق_ونسوبسكريب` | `tickflow.resources.stream.MarketStream.unsubscribe` | دالة |
| `تيكفلو_ريساورسيس_ديبث_اسينك_ديبث` | `tickflow.resources.depth.AsyncDepth` | دالة |
| `تيكفلو_ريساورسيس_ديبث_اسينك_ديبث_باتش` | `tickflow.resources.depth.AsyncDepth.batch` | دالة |
| `تيكفلو_ريساورسيس_ديبث_اسينك_ديبث_جلب` | `tickflow.resources.depth.AsyncDepth.get` | دالة |
| `تيكفلو_ريساورسيس_ديبث_ديبث` | `tickflow.resources.depth.Depth` | دالة |
| `تيكفلو_ريساورسيس_ديبث_ديبث_باتش` | `tickflow.resources.depth.Depth.batch` | دالة |
| `تيكفلو_ريساورسيس_ديبث_ديبث_جلب` | `tickflow.resources.depth.Depth.get` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق` | `tickflow.resources.realtime.AsyncQuoteStream` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_أغلق` | `tickflow.resources.realtime.AsyncQuoteStream.close` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_سوبسكريب` | `tickflow.resources.realtime.AsyncQuoteStream.subscribe` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_عند_خطأ` | `tickflow.resources.realtime.AsyncQuoteStream.on_error` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_عند_كوتيس` | `tickflow.resources.realtime.AsyncQuoteStream.on_quotes` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_كونيكت` | `tickflow.resources.realtime.AsyncQuoteStream.connect` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_اسينك_كوت_تدفق_ونسوبسكريب` | `tickflow.resources.realtime.AsyncQuoteStream.unsubscribe` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق` | `tickflow.resources.realtime.QuoteStream` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_أغلق` | `tickflow.resources.realtime.QuoteStream.close` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_سوبسكريب` | `tickflow.resources.realtime.QuoteStream.subscribe` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_عند_خطأ` | `tickflow.resources.realtime.QuoteStream.on_error` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_عند_كوتيس` | `tickflow.resources.realtime.QuoteStream.on_quotes` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_كونيكت` | `tickflow.resources.realtime.QuoteStream.connect` | دالة |
| `تيكفلو_ريساورسيس_ريلتيم_كوت_تدفق_ونسوبسكريب` | `tickflow.resources.realtime.QuoteStream.unsubscribe` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس` | `tickflow.resources.financials.AsyncFinancials` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_بالانك_شيت` | `tickflow.resources.financials.AsyncFinancials.balance_sheet` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_شاريس` | `tickflow.resources.financials.AsyncFinancials.shares` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_كاش_فلو` | `tickflow.resources.financials.AsyncFinancials.cash_flow` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_ميتريكس` | `tickflow.resources.financials.AsyncFinancials.metrics` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_اسينك_فينانسيالس_ينكوم` | `tickflow.resources.financials.AsyncFinancials.income` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس` | `tickflow.resources.financials.Financials` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_بالانك_شيت` | `tickflow.resources.financials.Financials.balance_sheet` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_شاريس` | `tickflow.resources.financials.Financials.shares` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_كاش_فلو` | `tickflow.resources.financials.Financials.cash_flow` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_ميتريكس` | `tickflow.resources.financials.Financials.metrics` | دالة |
| `تيكفلو_ريساورسيس_فينانسيالس_فينانسيالس_ينكوم` | `tickflow.resources.financials.Financials.income` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس` | `tickflow.resources.klines.AsyncKlines` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_باتش` | `tickflow.resources.klines.AsyncKlines.batch` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_جلب` | `tickflow.resources.klines.AsyncKlines.get` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_يكس_فاكتورس` | `tickflow.resources.klines.AsyncKlines.ex_factors` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي` | `tickflow.resources.klines.AsyncKlines.intraday` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي_باتش` | `tickflow.resources.klines.AsyncKlines.intraday_batch` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_اسينك_كلينيس_ينترادي_ونيفيرس` | `tickflow.resources.klines.AsyncKlines.intraday_universe` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس` | `tickflow.resources.klines.Klines` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_باتش` | `tickflow.resources.klines.Klines.batch` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_جلب` | `tickflow.resources.klines.Klines.get` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_يكس_فاكتورس` | `tickflow.resources.klines.Klines.ex_factors` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي` | `tickflow.resources.klines.Klines.intraday` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي_باتش` | `tickflow.resources.klines.Klines.intraday_batch` | دالة |
| `تيكفلو_ريساورسيس_كلينيس_كلينيس_ينترادي_ونيفيرس` | `tickflow.resources.klines.Klines.intraday_universe` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس` | `tickflow.resources.quotes.AsyncQuotes` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب` | `tickflow.resources.quotes.AsyncQuotes.get` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب_حسب_سيمبولس` | `tickflow.resources.quotes.AsyncQuotes.get_by_symbols` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_اسينك_كوتيس_جلب_حسب_ونيفيرسيس` | `tickflow.resources.quotes.AsyncQuotes.get_by_universes` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_كوتيس` | `tickflow.resources.quotes.Quotes` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب` | `tickflow.resources.quotes.Quotes.get` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب_حسب_سيمبولس` | `tickflow.resources.quotes.Quotes.get_by_symbols` | دالة |
| `تيكفلو_ريساورسيس_كوتيس_كوتيس_جلب_حسب_ونيفيرسيس` | `tickflow.resources.quotes.Quotes.get_by_universes` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس` | `tickflow.resources.universes.AsyncUniverses` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_باتش` | `tickflow.resources.universes.AsyncUniverses.batch` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_جلب` | `tickflow.resources.universes.AsyncUniverses.get` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_اسينك_ونيفيرسيس_قائمة` | `tickflow.resources.universes.AsyncUniverses.list` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس` | `tickflow.resources.universes.Universes` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_باتش` | `tickflow.resources.universes.Universes.batch` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_جلب` | `tickflow.resources.universes.Universes.get` | دالة |
| `تيكفلو_ريساورسيس_ونيفيرسيس_ونيفيرسيس_قائمة` | `tickflow.resources.universes.Universes.list` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس` | `tickflow.resources.exchanges.AsyncExchanges` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس_جلب_ينسترومينتس` | `tickflow.resources.exchanges.AsyncExchanges.get_instruments` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_اسينك_يكستشانجيس_قائمة` | `tickflow.resources.exchanges.AsyncExchanges.list` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس` | `tickflow.resources.exchanges.Exchanges` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس_جلب_ينسترومينتس` | `tickflow.resources.exchanges.Exchanges.get_instruments` | دالة |
| `تيكفلو_ريساورسيس_يكستشانجيس_يكستشانجيس_قائمة` | `tickflow.resources.exchanges.Exchanges.list` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس` | `tickflow.resources.instruments.AsyncInstruments` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس_باتش` | `tickflow.resources.instruments.AsyncInstruments.batch` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_اسينك_ينسترومينتس_جلب` | `tickflow.resources.instruments.AsyncInstruments.get` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس` | `tickflow.resources.instruments.Instruments` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس_باتش` | `tickflow.resources.instruments.Instruments.batch` | دالة |
| `تيكفلو_ريساورسيس_ينسترومينتس_ينسترومينتس_جلب` | `tickflow.resources.instruments.Instruments.get` | دالة |
| `تيكفلو_كلينت_اسينك_تيك_فلو` | `tickflow.client.AsyncTickFlow` | دالة |
| `تيكفلو_كلينت_اسينك_تيك_فلو_أغلق` | `tickflow.client.AsyncTickFlow.close` | دالة |
| `تيكفلو_كلينت_اسينك_تيك_فلو_فري` | `tickflow.client.AsyncTickFlow.free` | دالة |
| `تيكفلو_كلينت_تيك_فلو` | `tickflow.client.TickFlow` | دالة |
| `تيكفلو_كلينت_تيك_فلو_أغلق` | `tickflow.client.TickFlow.close` | دالة |
| `تيكفلو_كلينت_تيك_فلو_فري` | `tickflow.client.TickFlow.free` | دالة |
| `تيكفلو_وتيلس_جلب_ريجيون_تيميزون` | `tickflow.utils.get_region_timezone` | دالة |
| `تيكفلو_وتيلس_جلب_ينسترومينت_ريجيون` | `tickflow.utils.get_instrument_region` | دالة |
| `تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تاريخ_ووقت` | `tickflow.utils.instrument_timestamp_to_datetime` | دالة |
| `تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تراد_تاريخ` | `tickflow.utils.instrument_timestamp_to_trade_date` | دالة |
| `تيكفلو_وتيلس_ينسترومينت_تيميستامب_إلى_تراد_وقت` | `tickflow.utils.instrument_timestamp_to_trade_time` | دالة |
| `تيكفلو_ريساورسيس_تدفق_TYPE_تشيكينج` | `tickflow.resources.stream.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_ديبث_TYPE_تشيكينج` | `tickflow.resources.depth.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_ديبث_افتراضي_DEPTH_BATCH_SIZE` | `tickflow.resources.depth.DEFAULT_DEPTH_BATCH_SIZE` | ثابت |
| `تيكفلو_ريساورسيس_ريلتيم_TYPE_تشيكينج` | `tickflow.resources.realtime.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_فينانسيالس_MAX_فينانسيال_سيمبولس` | `tickflow.resources.financials.MAX_FINANCIAL_SYMBOLS` | ثابت |
| `تيكفلو_ريساورسيس_فينانسيالس_TYPE_تشيكينج` | `tickflow.resources.financials.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_كلينيس_MAX_سيمبولس_PER_BATCH` | `tickflow.resources.klines.MAX_SYMBOLS_PER_BATCH` | ثابت |
| `تيكفلو_ريساورسيس_كلينيس_TYPE_تشيكينج` | `tickflow.resources.klines.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_كوتيس_TYPE_تشيكينج` | `tickflow.resources.quotes.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_ونيفيرسيس_TYPE_تشيكينج` | `tickflow.resources.universes.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_يكستشانجيس_TYPE_تشيكينج` | `tickflow.resources.exchanges.TYPE_CHECKING` | ثابت |
| `تيكفلو_ريساورسيس_ينسترومينتس_TYPE_تشيكينج` | `tickflow.resources.instruments.TYPE_CHECKING` | ثابت |
| `تيكفلو_كلينت_افتراضي_MAX_ريتريس` | `tickflow.client.DEFAULT_MAX_RETRIES` | ثابت |

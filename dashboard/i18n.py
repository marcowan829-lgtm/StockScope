"""English / Hong Kong Traditional Chinese UI strings.

Stock-market wording follows Hong Kong usage (HKEX, SFC and Futu 富途牛牛):
自選, 選股器, 實時報價, 升跌額, 升跌幅, 前收, 成交量, K線, 市值, 市盈率, 市賬率, 波幅.
"""
from __future__ import annotations

import streamlit as st

LANG_EN = "en"
LANG_ZH = "zh-HK"
LANGS = (LANG_EN, LANG_ZH)
# The course opens in Traditional Chinese; ?lang=en switches back to English.
DEFAULT_LANG = LANG_ZH

# English source text is the lookup key. Missing keys fall back to English.
ZH: dict[str, str] = {}



# Hong Kong Traditional Chinese translations for lesson body copy and controls.
ZH.update({
    'This indicator lesson is not available. Choose another indicator above.': '此技術指標課堂暫時無法使用。請在上方選擇其他指標。',
    'No complete historical example was found through 2026-10-06. Check your connection and refresh. This question does not replace real data with fictional prices.': '找不到截至 2026-10-06 的完整歷史示例。請檢查網絡連線並重新整理。本題不會以虛構價格代替真實數據。',
    'This sample lacks a complete following 20 trading days. Refresh to choose another sample.': '此樣本缺少其後完整的 20 個交易日數據。請重新整理並選擇另一個樣本。',
    "Owning shares means owning part of a company's equity. Common shareholders may have voting rights and receive dividends; rights depend on share class, company documents and local rules. Dividends and price gains are not guaranteed.\n\nReturns and risks depend on the business, finances, competition, expectations and broader markets. In a liquidation, common shareholders generally rank behind creditors and other senior claims. There may be nothing left for them.": '持有股份代表擁有公司部分股權。普通股股東可能享有投票權及收取股息；實際權利視乎股份類別、公司文件及當地規則。股息及股價升幅均不獲保證。\n\n回報與風險取決於企業業務、財務狀況、競爭、市場預期及整體市場環境。若公司清盤，普通股股東一般在債權人及其他優先申索人之後才獲償付，屆時可能已沒有剩餘資產可供分配。',
    'Assumed share price (USD)': '假設股價（美元）',
    'Shares outstanding (millions)': '已發行股份數目（百萬股）',
    'Assumed shares held': '假設持有股數',
    'This is a simplified learning calculation. Check share-count definitions in real data. Market capitalization is equity market value, not book assets, cash or enterprise value.': '此計算只作簡化教學用途。使用真實數據時，請先核實股份數目的定義。市值是股權的市場價值，並非賬面資產、現金或企業價值。',
    'Share price and value: two different ideas': '股價與價值：兩個不同概念',
    '- **Share price:** the quoted or last traded price of one share at a point in time.\n- **Market capitalization:** commonly estimated as price × shares outstanding.\n- **Valuation:** also requires future cash flow, growth, competitive advantages, financial position and risk. Market cap alone does not tell you whether a stock is cheap.': '- **股價：** 某一時間一股股份的報價或最近成交價。\n- **市值：** 一般以股價 × 已發行股份數目估算。\n- **估值：** 還須考慮未來現金流、增長、競爭優勢、財務狀況及風險。單憑市值不能判斷股票是否便宜。',
    '**Primary market: issuing securities to raise capital.** An IPO or later share offering can raise money through newly issued shares. Structures and rules differ by market.\n\n**Secondary market: trading existing securities.** Investors commonly trade through brokers. In an ordinary secondary trade, money changes hands between buyer and seller; the company does not directly receive the price every time a share is resold. Later offerings and buybacks are separate corporate actions.': '**一級市場：發行證券集資。** 首次公開招股（IPO）或其後的股份發售，可透過發行新股籌集資金。不同市場的制度及規則各有不同。\n\n**二級市場：買賣現有證券。** 投資者通常透過證券經紀進行交易。在一般二級市場交易中，資金在買賣雙方之間轉移；每次股份轉售，公司不會直接收到該筆成交款項。其後的股份發售及回購則屬不同的公司行動。',
    'A typical stock trade': '一般股票交易流程',
    '**Investor decides → submits an order to a broker → broker routes the order → a venue or liquidity provider executes it → clearing and settlement deliver securities and cash.**\n\nExecution depends on broker arrangements, market structure, order type and liquidity. Clicking Buy does not guarantee the last displayed price. Volatility and the bid-ask spread also affect the result.': '**投資者作出決定 → 向經紀提交買賣盤 → 經紀轉送指示 → 交易場所或流動性提供者執行交易 → 結算及交收完成證券與資金轉移。**\n\n成交情況取決於經紀安排、市場結構、買賣盤類型及流動性。按下「買入」並不代表一定能以畫面顯示的最近價格成交。價格波動及買賣差價亦會影響成交結果。',
    'Why do public companies disclose information?': '為何上市公司需要披露資料？',
    'Investors need verifiable information. US filings commonly include annual reports (10-K), quarterly reports (10-Q) and current reports (8-K). Other markets have different rules. Financial statements, announcements and risk factors connect market stories with company research.': '投資者需要可核實的資料。美國常見申報文件包括年報（10-K）、季度報告（10-Q）及重大事項報告（8-K）。其他市場的規則各有不同。財務報表、公告及風險因素，有助把市場消息與公司研究連繫起來。',
    '**An index is not an index fund.** An index measures a market or basket of securities. An index fund, structured as an ETF or mutual fund, tries to follow it. A broader basket can reduce company-specific concentration but cannot remove a market-wide decline.': '**指數並不等同指數基金。** 指數用來衡量某個市場或一籃子證券的表現。指數基金可以 ETF 或互惠基金形式成立，目標是追蹤相關指數。投資較廣泛的一籃子資產可降低個別公司的集中風險，但不能消除整體市場下跌的風險。',
    'Common/preferred shares and investment styles': '普通股／優先股及投資風格',
    "- **Common and preferred shares:** voting, dividends and liquidation priority can differ; check terms.\n- **Growth and value:** growth focuses on expected expansion; value compares market price with estimated business value. Neither label guarantees returns.\n- **Large, mid and small cap:** categories based on market capitalization; thresholds vary.\n- **Bull and bear markets:** describe broader trends, not a conclusion from one day's move.": '- **普通股及優先股：** 投票權、股息及清盤時的受償次序可能不同，須查閱相關條款。\n- **增長型及價值型：** 增長型着眼於預期擴張；價值型則比較市場價格與估算的企業價值。兩種分類均不保證回報。\n- **大型、中型及小型市值：** 按市值劃分，具體門檻因市場而異。\n- **牛市及熊市：** 描述較廣泛的市場趨勢，不應單憑某一天的升跌作出判斷。',
    "- **Bid:** a buyer's quoted price; the best bid is the highest available bid.\n- **Ask:** a seller's quoted price; the best ask is the lowest available ask.\n- **Bid-ask spread:** ask minus bid, one part of trading cost.\n- **Last price:** a completed trade's price, not a guarantee for your next order.\n\nOrders, company news, industries, interest rates, the economy, sentiment and liquidity can change prices. Good results may still disappoint expectations, and a stock can fall despite a strong business report.": '- **買入價（Bid）：** 買方願意支付的報價；最佳買入價是目前最高的買入報價。\n- **賣出價（Ask）：** 賣方願意接受的報價；最佳賣出價是目前最低的賣出報價。\n- **買賣差價（Bid-ask spread）：** 賣出價減去買入價，是交易成本的一部分。\n- **最近成交價：** 已完成交易的價格，並不保證你的下一張買賣盤能以此價格成交。\n\n買賣盤、公司消息、行業、利率、經濟、投資情緒及流動性都可能令價格變動。即使業績良好，若未達市場預期，股價仍可能下跌。',
    'Assumed current share price (USD)': '假設現時股價（美元）',
    'Dividends per share during the period (USD)': '期內每股股息（美元）',
    'Assumes dividends have been received and excludes taxes, fees, reinvestment and holding-period differences. Dividends may not offset a price loss.': '假設已收到股息，並不包括稅項、費用、股息再投資及持有期差異。股息未必足以抵銷股價損失。',
    'Basic stock order types': '基本股票買賣盤類型',
    'A **market order** prioritises prompt execution without guaranteeing price. A **limit order** sets an acceptable price or better, but may not fill. A **stop order** generally becomes a market order when triggered, so its trigger is not a guaranteed execution price. Broker and market rules vary; the next lesson explores execution.': '**市價盤**優先爭取盡快成交，但不保證成交價格。**限價盤**設定可接受的價格或更佳價格，但未必能成交。**止蝕盤／止損盤**觸發後一般會轉為市價盤，因此觸發價並非保證成交價。不同經紀及市場的規則各有不同；下一課會進一步介紹成交機制。',
    'Five common beginner mistakes': '初學者常犯的五個錯誤',
    '1. **Comparing unit prices only:** ignoring share count, market cap, earnings, growth and risk.\n2. **Assuming past gains must continue:** history is not a guarantee.\n3. **Treating dividends as free money:** total return includes price changes, distributions and costs.\n4. **Treating ETFs as risk-free:** holdings, concentration, costs and tracking error still matter.\n5. **Ignoring goals and timing:** choices need to reflect the purpose, horizon and ability to bear losses.': '1. **只比較每股價格：** 忽略股數、市值、盈利、增長及風險。\n2. **假設過往升幅必定持續：** 歷史表現並非未來保證。\n3. **把股息當作免費收益：** 總回報亦包括價格變動、分派及成本。\n4. **把 ETF 當作零風險產品：** 持倉、集中度、成本及追蹤誤差仍然重要。\n5. **忽略目標及時間：** 投資選擇須配合資金用途、投資年期及承受損失的能力。',
    'Company A trades at $20 a share and B at $200. Can this alone tell us which company is more expensive?': '公司 A 每股交易價為 20 美元，公司 B 為 200 美元。單憑這點能否判斷哪家公司較昂貴？',
    'Correct. A share price is a unit price. Valuation also needs share count, market cap, earnings, growth expectations and risk.': '正確。股價只是每股的單位價格。估值還須考慮股數、市值、盈利、增長預期及風險。',
    'Think again: share counts can differ greatly. Unit price alone cannot compare total market capitalization or valuation. Review the explanation and retry.': '再想一想：不同公司的已發行股數可能相差很大。單憑每股價格，不能比較總市值或估值。請重溫解釋後再試。',
    '**Open:** price at the start of the bar.\n\n**High:** highest price during it.\n\n**Low:** lowest price during it.\n\n**Close:** price at the end.\n\n**Volume:** reported shares traded during the bar.': '**開市價（Open）：** 該根 K 線時段開始時的價格。\n\n**最高價（High）：** 該時段內的最高價格。\n\n**最低價（Low）：** 該時段內的最低價格。\n\n**收市價（Close）：** 該時段結束時的價格。\n\n**成交量（Volume）：** 該時段內申報的成交股數。',
    'Latest 12 trading days: OHLCV': '最近 12 個交易日：OHLCV',
    'Download stock data CSV': '下載股票數據 CSV',
    'Correct. Volume describes activity, not a standalone forecast. Write down one observation from the chart.': '正確。成交量反映市場活動，不能單獨用來預測走勢。請寫下一項你從圖表觀察到的現象。',
    'Volume does not guarantee direction or prove a change in company earnings. Review and retry.': '成交量不能保證價格方向，也不能證明公司盈利出現變化。請重溫內容後再試。',
    'More: timeframes, adjusted prices and common mistakes': '更多內容：時間週期、經調整價格及常見錯誤',
    "**Read the context:** earlier trend, location, volume and later price action matter. A pattern's name is not an independent trading signal.": '**先看整體背景：** 之前的趨勢、形態出現的位置、成交量及其後的價格走勢都很重要。形態名稱本身並不是獨立的交易訊號。',
    'Step 1: choose a pattern group': '第 1 步：選擇形態類別',
    'Step 2: choose a pattern': '第 2 步：選擇形態',
    "Synthetic OHLC values illustrate structure, not a real security's history. Green means close above open; red means close below open.": '模擬 OHLC 數值只用作展示形態結構，並非任何真實證券的歷史紀錄。綠色代表收市價高於開市價；紅色代表收市價低於開市價。',
    'Pattern reference table': '形態參考表',
    'Filter by group': '按類別篩選',
    'No history is available right now. Explore the sample charts above and try again later.': '目前沒有可用的歷史數據。你可以先查看上方示例圖表，稍後再試。',
    '**What candlestick patterns do:** They describe price structure and suggest questions to investigate. Results vary by market, sample, pattern definition and trading costs. Test an idea against historical data before judging its usefulness.': '**蠟燭圖形態的作用：** 描述價格結構，並提示值得進一步研究的問題。結果會因市場、樣本、形態定義及交易成本而異。判斷某個想法是否有用前，應先以歷史數據進行測試。',
    'Answer every question before submitting.': '提交前請回答所有問題。',
    '[↑ Back to lesson top](#candle-pattern-top)': '[↑ 返回課堂頂部](#candle-pattern-top)',
    'Fewer than 5 valid candles are available, so this reference cannot be drawn reliably.': '可用的有效 K 線少於 5 根，因此無法可靠地繪製此參考圖。',
    'No data is available for this range. Try another range or check the data connection.': '此範圍沒有可用數據。請嘗試其他範圍，或檢查數據連線。',
    'No history is available right now. Check your connection and refresh, or continue with the lesson below.': '目前沒有可用的歷史數據。請檢查網絡連線並重新整理，或繼續閱讀下方課堂內容。',
    'Indicator groups | Ask a question, then choose a tool': '技術指標類別｜先提出問題，再選擇工具',
    'Submit chapter answers': '提交本章答案',
    'You want to buy 10 shares. What matters most?': '你想買入 10 股，最重要的是考慮甚麼？',
    'Check the order exercise': '檢查買賣盤練習',
    'This page does not connect to a broker or place real orders. For actual order choices, execution rules and fees, use your regulated broker’s current documentation.': '此頁面不會連接證券經紀或提交真實買賣盤。如需了解實際買賣盤選項、成交規則及費用，請查閱你所使用的持牌經紀之最新文件。',
    'Correct: Order types involve different tradeoffs between price control and execution. Your aim, market conditions and broker rules matter.': '正確：不同買賣盤類型在價格控制與成交機會之間各有取捨。你的目標、市況及經紀規則都很重要。',
    'No common order guarantees the last traded price in all conditions. A market order has an uncertain price; a limit order may not fill.': '一般買賣盤在任何市況下都不能保證以最近成交價成交。市價盤的成交價格並不確定；限價盤則可能無法成交。',
    'More details to understand before trading': '交易前還須了解的事項',
    '**Start with a business question, then find financial evidence.**': '**先提出有關企業的問題，再尋找財務證據。**',
    'Use fictional Orange Grove Drinks to explore statements, ratios and case studies, then apply the method to a real company.': '透過虛構公司 Orange Grove Drinks 了解財務報表、比率及個案研究，再把這套方法應用於真實公司。',
    'Look at the chart first, then follow the calculations and questions.': '先查看圖表，再跟隨計算及問題逐步分析。',
    'Orange Grove Drinks is fictional. Amounts are in USD and simplified to explain statements and calculations.': 'Orange Grove Drinks 是虛構公司。金額以美元計算，並經簡化以說明財務報表及計算方法。',
    'Items run across the bottom; amounts run up the side. Costs reduce the previous total. Subtotals show what remains. Hover over a bar to check its value.': '項目沿圖表底部排列，金額沿側邊顯示。成本會扣減上一項合計，小計則顯示餘額。將游標移至柱形上即可查看數值。',
    'Which measure would you like to explore?': '你想了解哪項指標？',
    '**Change the example numbers**': '**更改示例數字**',
    'Previous-period revenue (USD)': '上一期收入（美元）',
    'Current-period revenue (USD)': '本期收入（美元）',
    'Direct costs (USD)': '直接成本（美元）',
    'Revenue (USD)': '收入（美元）',
    'Net income attributable to common shareholders (USD)': '普通股股東應佔淨利潤（美元）',
    'Weighted average common shares (example)': '普通股加權平均股數（示例）',
    'Current share price (USD)': '現時股價（美元）',
    'Earnings per share (USD)': '每股盈利（美元）',
    'Short-term + long-term debt (USD)': '短期及長期債務（美元）',
    "Shareholders' equity (USD)": '股東權益（美元）',
    'Net income (USD)': '淨利潤（美元）',
    'Cash from operating activities (USD)': '經營活動所得現金（美元）',
    'Capital expenditures (USD)': '資本開支（美元）',
    'Quick review of other common measures': '其他常見指標速覽',
    'These are three separate fictional scenarios for Orange Grove Drinks, not facts from the same reporting period.': '以下是 Orange Grove Drinks 的三個獨立虛構情境，並非同一報告期的真實資料。',
    'Choose a case to investigate': '選擇個案進行研究',
    'Submit and review the evidence': '提交並檢視證據',
    'Good reasoning. You chose to gather evidence before drawing a trading conclusion from one number.': '推理合理。你選擇先收集證據，而不是單憑一個數字便作出交易結論。',
    'Look again at the conflicting signals and try another answer.': '請重新查看互相矛盾的訊號，再選擇另一個答案。',
    'Hint: What does evidence first mean?': '提示：「證據優先」是甚麼意思？',
    'When numbers disagree, seek time series, statement notes, management discussion, industry comparisons and cash flow explanations. Write down what remains unknown.': '當不同數字互相矛盾時，應查找時間序列、財務報表附註、管理層討論、行業比較及現金流解釋。並記下仍未能確定的事項。',
    '**Start with official filings.** Find US company disclosures through SEC EDGAR on the Data & Methods page.': '**先查閱官方申報文件。** 你可在「數據與方法」頁面透過 SEC EDGAR 查找美國公司的披露資料。',
    "Start with the 10-K annual report and 10-Q quarterly report: business description, risk factors, Management's Discussion and Analysis (MD&A), and the three financial statements. Investor Relations pages can help; check filing and announcement dates.": '可先閱讀 10-K 年報及 10-Q 季度報告，留意業務描述、風險因素、管理層討論與分析（MD&A）及三大財務報表。投資者關係網頁亦可提供資料；記得核對申報及公告日期。',
    'Try loading a company summary from the data service': '嘗試從數據服務載入公司摘要',
    'Loading the public company summary; some fields may be missing…': '正在載入上市公司摘要；部分欄位可能沒有資料……',
    'The company summary is unavailable. You can still use the teaching examples above and verify real data through SEC EDGAR.': '目前無法取得公司摘要。你仍可使用上方教學示例，並透過 SEC EDGAR 核實真實資料。',
    'No company summary fields were returned. Use official filings.': '沒有收到任何公司摘要欄位。請查閱官方申報文件。',
    "Definitions and update times may differ. Verify key figures against the company's latest filings.": '不同來源的定義及更新時間可能有差異。請以公司的最新申報文件核實重要數字。',
    'Use three sentences: What do I know? What must I verify? What is the biggest uncertainty?': '請用三句寫下：我知道甚麼？哪些事項必須核實？最大的未確定因素是甚麼？',
    'Save research notes': '儲存研究筆記',
    'Write at least one sentence of your own conclusion first.': '請先寫下至少一句自己的結論。',
    'Saved for this session. You can return later; restarting the app may reset it.': '已在本次工作階段儲存。你可以稍後返回查看；重新啟動應用程式後，紀錄可能會重設。',
    'View saved research notes': '查看已儲存的研究筆記',
    'These example numbers are fictional teaching data.': '這些示例數字均為虛構教學數據。',
    'Which explanation makes most sense?': '哪個解釋最合理？',
    'Review the case': '檢視個案',
    'Correct. Markets compare results with earlier expectations. The gap often helps explain a short-term reaction.': '正確。市場會把實際結果與此前預期比較，兩者的差距往往有助解釋短期市場反應。',
    '20% growth is the reported result. Investors also compare what they expected and assess the future outlook.': '20% 是已公布的增長結果。投資者亦會比較此前預期，並評估未來展望。',
    'Investigate price changes at four levels': '從四個層面研究股價變動',
    '\n1. **Company:** Sales, pricing, costs, management, products, competitors, earnings and guidance.\n2. **Industry:** Supply/demand, new technology, supply chains, regulation and cycles.\n3. **Economy:** Rates, inflation, jobs, growth, currencies and policy.\n4. **Market:** Expectations, risk appetite, fund flows, liquidity and valuations.\n\nOne event may affect several levels and may already be expected by investors.': '\n1. **公司層面：** 銷售、定價、成本、管理層、產品、競爭對手、盈利及業績指引。\n2. **行業層面：** 供求、新技術、供應鏈、監管及行業週期。\n3. **經濟層面：** 利率、通脹、就業、經濟增長、貨幣及政策。\n4. **市場層面：** 市場預期、風險胃納、資金流向、流動性及估值。\n\n同一事件可能同時影響多個層面，而且投資者可能早已預期該事件。',
    'Fundamental analysis and technical analysis': '基本分析與技術分析',
    '\n- **Fundamental analysis:** Studies the business, financial statements, competition, management, valuation and external conditions to understand the business and market price.\n- **Technical analysis:** Studies prices, volume and indicators for historical patterns. A pattern may not repeat or establish a future direction.\n- **Limits:** Expectations may already be reflected in prices; accounting definitions and data quality matter. Neither approach guarantees results.': '\n- **基本分析：** 研究企業業務、財務報表、競爭環境、管理層、估值及外部因素，以了解企業及市場價格。\n- **技術分析：** 研究價格、成交量及指標中的歷史形態。形態未必會重現，也不能確定未來方向。\n- **局限：** 市場價格可能已反映預期；會計定義及數據質素亦很重要。兩種方法都不能保證結果。',
    '**Verify the data:** Compare prices and volume with official filings, announcement dates and economic data for the same period. Sources are collected on Data & Methods.': '**核實數據：** 把價格及成交量與同一時期的官方申報文件、公告日期及經濟數據互相比較。資料來源已整理在「數據與方法」頁面。',
    'Use this checklist to review risk recognition. Return to the relevant lesson for any unclear item.': '使用此清單檢視你對風險的認識。如有不清楚的項目，請返回相關課堂重溫。',
    'All items reviewed. For a real investment, verify the security, local rules and your personal circumstances again.': '已檢視所有項目。進行真實投資前，請再次核實證券資料、當地規則及個人情況。',
    'Account security and common thinking traps': '帳戶安全及常見思維陷阱',
    '\n**Account security**\n- Use official broker websites or apps rather than sign-in links in unfamiliar messages.\n- Enable multi-factor authentication where supported. Use a strong, unique password. Keep passwords, one-time codes and recovery codes private.\n- Treat requests for remote device control, transfers to personal accounts, verification codes or unfreezing fees with suspicion.\n- Check login alerts and account activity; contact the broker through independently verified channels if something looks wrong.': '\n**帳戶安全**\n- 使用證券經紀的官方網站或應用程式，不要點擊陌生訊息中的登入連結。\n- 如服務支援，請啟用多重因素認證。使用強度足夠且不重複的密碼，並妥善保管密碼、一次性驗證碼及復原碼。\n- 對要求遠端控制裝置、轉賬至私人戶口、索取驗證碼或收取解凍費的要求保持警惕。\n- 留意登入提示及帳戶活動；如發現異常，請透過自行核實的官方渠道聯絡經紀。',
    'Advanced tools to recognize before considering them': '考慮使用前應先認識的進階工具',
    '\n- **Margin / leverage:** Borrowing or derivatives can magnify losses and lead to margin calls or forced sales.\n- **Short selling:** Borrow securities to sell, then buy them back to return. Rising prices can create very large losses; the process is more complex than an ordinary purchase.\n- **Options:** Values depend on the underlying price, time, volatility and more. Risks differ by strategy; some positions can lose the entire premium or more.\n- **Complex products:** Read the product terms, fees, liquidity and worst-case scenarios. Do not use a product you cannot explain.': '\n- **孖展／槓桿：** 借貸或衍生工具可能放大損失，並導致追繳保證金或被強制平倉。\n- **沽空：** 借入證券後賣出，再買回證券歸還。若價格上升，可能造成非常大的損失；其流程亦比一般買入複雜。\n- **期權：** 價值取決於相關資產價格、時間、波幅等因素。不同策略的風險各異；部分持倉可能損失全部權利金甚至更多。\n- **複雜產品：** 閱讀產品條款、費用、流動性及最壞情況。不要使用自己無法解釋的產品。',
    'A social-media group promises high monthly profits and asks you to transfer money today for an inside stock list. What is the careful response?': '一個社交媒體群組承諾每月可獲高回報，並要求你今天轉賬以取得內幕股票名單。審慎的做法是甚麼？',
    'Check your scam awareness': '檢查你的防騙意識',
    'Correct. Guaranteed returns and pressure to transfer are warning signs. Verify independently and protect your personal and account information.': '正確。保證回報及催促轉賬都是警號。請自行核實資料，並保護個人資料及帳戶資訊。',
    "Guaranteed returns and urgency deserve caution. A chat group's recommendation is not a reason to transfer funds or trade.": '對保證回報及急迫要求應保持警惕。聊天群組的建議並不足以構成轉賬或交易的理由。',
    'Choose an answer': '選擇答案',
    'Your score': '你的得分',
    'Passed! You reached the 80% threshold. Keep applying the concepts to real evidence; a quiz pass does not establish forecasting skill.': '合格！你的分數已達 80% 門檻。請繼續把所學概念應用於真實證據；測驗合格並不代表具備預測市場的能力。',
    '✓ Complete Final Quiz': '✓ 完成期末測驗',
    'Quiz completion recorded.': '已記錄期末測驗完成狀態。',
    'Restart the 24-question quiz': '重新開始 24 題測驗',
    'Load and clean data': '載入及整理數據',
    'Download cleaned CSV': '下載已整理的 CSV',
    'Teaching structure and further learning': '教學架構及延伸學習',
    'Official resources and verification': '官方資源及資料核實',
    'StockScope Learn · Introductory investing course prototype. Historical data may be delayed, missing or revised; past performance does not predict future results. Check data-use and redistribution rights before public release.': 'StockScope Learn · 投資入門課程原型。歷史數據可能延遲、缺漏或經修訂；過往表現並不能預示未來結果。公開發布前，請核實數據使用及再分發權限。',
})


# Additional complete translations for the remaining lesson explanations.
ZH.update({
    '**Timeframes:** minute candles show short-term detail; daily candles summarise trading days; weekly/monthly candles show longer periods. Noise and detail vary with the interval.\n\n**Raw and adjusted prices:** splits and dividends can change historical adjusted OHLC. Check source definitions; adjusted history is not necessarily the price quoted at the time.\n\n**Colours:** conventions differ by platform and market. Read the legend and OHLC, not colour alone.\n\n**Limits:** candles and volume describe past activity. Explaining causes also requires events, fundamentals and market context.': '**時間週期：** 分鐘 K 線展示短期細節；日線總結每個交易日；週線／月線則展示較長時期。不同時間間隔所呈現的雜訊及細節各有不同。\n\n**原始價格及經調整價格：** 拆股及股息可能改變歷史 OHLC 調整數據。請核對數據來源的定義；經調整的歷史價格不一定等同當時的市場報價。\n\n**顏色：** 不同平台及市場的顏色慣例可能不同。應閱讀圖例及 OHLC 數值，不要只看顏色。\n\n**局限：** K 線及成交量描述過去的市場活動。若要解釋原因，還須考慮事件、基本因素及市場背景。',
    '\nA **market order** aims to buy or sell promptly at the best available market price. It puts more emphasis on execution than on a fixed price.\n\n**Remember:** The last traded price is not a promised fill price. Prices can move before execution, and a less liquid market may fill parts of an order at different prices.\n': '\n**市價盤**旨在以當時最佳可得市場價格盡快買入或賣出，較着重成交機會，而非固定價格。\n\n**請記住：** 最近成交價並非承諾的成交價。成交前價格可能變動；在流動性較低的市場，買賣盤的不同部分亦可能以不同價格成交。\n',
    "\n- **Quantity:** Whole shares, fractional shares and minimum order sizes depend on the security and broker.\n- **Time in force:** Day orders, Good-Till-Canceled and other choices depend on broker support.\n- **Trading sessions:** Outside regular hours, liquidity may be lower, spreads wider and price movements larger. Some order types are restricted. Exchange hours and holiday schedules vary.\n- **Costs:** Check commissions, spreads, trading or regulatory fees, currency conversion, fund expenses and applicable taxes. Costs vary by place, product and broker.\n- **Settlement:** A trade executing and the cash/securities settling are different events. Check the market, product and broker's settlement rules.\n- **Advanced trading:** Margin, short selling, options and leveraged products add mechanisms and risks. First understand ordinary cash purchases and sales.\n\n": '\n- **數量：** 整股、碎股及最低買賣數量要求，視乎證券及經紀而定。\n- **有效期限：** 即日盤、取消前有效盤（Good-Till-Canceled）及其他選項，須視乎經紀是否支援。\n- **交易時段：** 正常交易時段以外，流動性可能較低、差價可能較闊，價格波動亦可能較大。部分買賣盤類型可能受到限制。交易所的開市時間及假期安排各有不同。\n- **成本：** 留意佣金、買賣差價、交易或監管費、貨幣兌換費、基金開支及適用稅項。費用因地區、產品及經紀而異。\n- **交收：** 買賣盤成交與現金／證券完成交收是兩個不同環節。請查閱相關市場、產品及經紀的交收規則。\n- **進階交易：** 孖展、沽空、期權及槓桿產品涉及額外機制及風險。應先了解一般現金買賣。\n\n',
    '\nA **limit order** sets the highest price you will pay to buy or the lowest price you will accept to sell.\n\n- A buy limit order can fill at the limit or lower, but may never fill.\n- A sell limit order can fill at the limit or higher, but may never fill either.\n\nControlling price does not guarantee execution.\n': '\n**限價盤**設定買入時願意支付的最高價格，或賣出時願意接受的最低價格。\n\n- 買入限價盤可按限價或更低價格成交，但亦可能一直未能成交。\n- 賣出限價盤可按限價或更高價格成交，同樣可能未能成交。\n\n控制價格並不代表保證成交。\n',
    "\nA **stop order** usually becomes a market order when its trigger condition is met. The actual fill can differ from the stop price.\n\nSome brokers offer **stop-limit orders**, which may remain unfilled in a fast market. Names, triggers and availability depend on the broker's rules.\n": '\n**止蝕盤／止損盤**通常在達到觸發條件後轉為市價盤。實際成交價可能與止蝕價不同。\n\n部分經紀提供**止蝕限價盤**，但在市場急速波動時可能無法成交。名稱、觸發條件及可用性須視乎經紀規則。\n',
    '- **Income statement:** Revenue, costs, expenses and profit over a period.\n- **Balance sheet:** Assets, liabilities and equity on a reporting date.\n- **Cash flow statement:** Where cash came from and went during a period.\n\nRead them together. Receivables, inventory, depreciation, capital expenditures and financing link profit, financial position and cash movements.': '- **損益表（Income statement）：** 顯示某一期間的收入、成本、開支及利潤。\n- **資產負債表（Balance sheet）：** 顯示某個報告日期的資產、負債及股東權益。\n- **現金流量表（Cash flow statement）：** 顯示某一期間現金的來源及用途。\n\n應把三份報表合併閱讀。應收賬款、存貨、折舊、資本開支及融資活動，均會把利潤、財務狀況及現金變動連繫起來。',
    '**Revenue is the starting point.** Follow sales down through costs and expenses to profit. This chart shows accounting profit for a reporting period. Cash on hand, debt and whether a stock is attractively priced require other evidence.': '**收入是分析的起點。** 沿着銷售收入逐步扣除成本及開支，便可了解利潤。此圖表展示某一報告期的會計利潤。現金持有量、債務，以及股票價格是否吸引，均須依靠其他證據判斷。',
    '- **Are margins improving?** Compare several quarters or years. Are costs growing faster than revenue?\n- **Can growth continue?** Separate more sales, price increases and one-time effects. Read management discussion, segment data and notes.\n- **Did profit become cash?** Accrual accounting can record a credit sale before the customer pays. Compare the Cash flow statement.': '- **利潤率有否改善？** 比較多個季度或年度，看看成本增長是否快於收入。\n- **增長能否持續？** 分辨銷量增加、價格上調及一次性因素。閱讀管理層討論、分部數據及附註。\n- **利潤有否轉化為現金？** 權責發生制會計可能在客戶付款前已記錄賒銷收入。請與現金流量表互相比較。',
    'Net income covers a specified period. Use the Balance sheet for cash balances and debt, the Cash flow statement for cash movements, and growth, risk and market prices when studying valuation.': '淨利潤涵蓋指定期間。研究估值時，應透過資產負債表了解現金結餘及債務，透過現金流量表了解現金變動，並同時考慮增長、風險及市場價格。',
    '\n1. **Company:** Sales, pricing, costs, management, products, competitors, earnings and guidance.\n2. **Industry:** Supply/demand, new technology, supply chains, regulation and cycles.\n3. **Economy:** Rates, inflation, jobs, growth, currencies and policy.\n4. **Market:** Expectations, risk appetite, fund flows, liquidity and valuations.\n\nOne event may affect several levels and may already be expected. Record event dates, original sources, price changes and alternative explanations. Avoid selecting only supporting evidence after the fact.\n': '\n1. **公司層面：** 銷售、定價、成本、管理層、產品、競爭對手、盈利及業績指引。\n2. **行業層面：** 供求、新技術、供應鏈、監管及行業週期。\n3. **經濟層面：** 利率、通脹、就業、增長、貨幣及政策。\n4. **市場層面：** 市場預期、風險胃納、基金資金流、流動性及估值。\n\n同一事件可能影響多個層面，而且市場可能早已作出預期。請記錄事件日期、原始資料來源、價格變動及其他可能解釋。避免事後只挑選支持自己看法的證據。\n',
    '\n- **Fundamental analysis:** Studies the business, financial statements, competition, management, valuation and external conditions to understand the business and market price.\n- **Technical analysis:** Studies prices, volume and indicators for historical patterns. A pattern may not repeat or establish a future direction.\n- **Limits:** Expectations may already be reflected in prices; accounting definitions differ; charts contain noise. Neither method guarantees a result.\n- **Timing:** Entry price, holding period, costs and investor behavior affect returns even when a longer-term idea seems reasonable.\n': '\n- **基本分析：** 研究企業業務、財務報表、競爭環境、管理層、估值及外部情況，以了解企業及市場價格。\n- **技術分析：** 研究價格、成交量及指標中的歷史形態。形態未必會重現，也不能確定未來方向。\n- **局限：** 市場價格可能已反映預期；會計定義各有不同；圖表亦包含雜訊。兩種方法都不能保證結果。\n- **時機：** 即使長期投資觀點看似合理，入市價格、持有期、成本及投資者行為仍會影響回報。\n',
    'Green bars show assets; red bars show liabilities; blue shows equity. A longer horizontal bar means a larger amount.': '綠色柱形代表資產；紅色代表負債；藍色代表股東權益。橫向柱形越長，代表金額越大。',
    "**Think of a photograph taken on one date.** The Balance sheet shows what a company controls, what it owes and the owners' remaining book equity on the reporting date. These balances do not represent a whole year's earnings.": '**可以把它想像成某一天拍下的照片。** 資產負債表顯示公司在報告日期控制的資源、所欠的債務，以及股東剩餘的賬面權益。這些結餘並不代表整整一年的盈利。',
    '- **Short-term payments:** Compare cash and current assets with upcoming obligations.\n- **Working capital quality:** Compare receivables and inventory with revenue over several years.\n- **Debt pressure:** Check rates, maturity dates and whether operating cash flow supports repayment.': '- **短期付款能力：** 比較現金及流動資產與即將到期的責任。\n- **營運資金質素：** 比較多年的應收賬款、存貨及收入。\n- **債務壓力：** 檢查利率、到期日，以及經營現金流能否支持還款。',
    'Green shows cash coming in; red shows cash going out. Blue marks the total net change. Right of zero means inflow; left means outflow.': '綠色代表現金流入；紅色代表現金流出；藍色代表現金淨變動總額。零點右方表示流入，左方表示流出。',
    '**Profit and cash answer different questions.** Accounting can recognize revenue before payment and expenses before cash leaves. The Cash flow statement follows actual cash movements, helping show whether operations bring in cash and where it goes.': '**利潤與現金回答的是不同問題。** 會計上可能在收到款項前確認收入，也可能在現金流出前確認開支。現金流量表追蹤實際現金變動，有助了解營運是否帶來現金，以及現金流向何處。',
    '- **Operating cash trends:** Review several years and seasonal effects.\n- **Profit versus cash:** Check receivables, inventory, payables and depreciation.\n- **Investment spending:** Identify equipment spending, acquisitions and other investments.\n- **Funding sources:** Distinguish operating cash, asset sales, borrowing and share issuance.': '- **經營現金流趨勢：** 檢視多年的數據及季節性影響。\n- **利潤與現金比較：** 檢查應收賬款、存貨、應付賬款及折舊。\n- **投資開支：** 識別設備支出、收購及其他投資。\n- **資金來源：** 分辨經營現金、出售資產、借貸及發行股份。',
    '\n**Account security**\n- Use official broker websites or apps rather than sign-in links in unfamiliar messages.\n- Enable multi-factor authentication where supported. Use a strong, unique password. Keep passwords, one-time codes and recovery codes private.\n- Treat requests for remote device control, transfers to personal accounts, verification codes or unfreezing fees with suspicion.\n- Check login alerts, orders and statements. Contact the broker through an official channel if something looks wrong.\n\n**Thinking traps**\n- **FOMO:** Rushing in after a fast rise.\n- **Loss aversion:** Focusing only on getting back to even while ignoring a changed investment case.\n- **Confirmation bias:** Seeking supporting news and ignoring opposing evidence.\n- **Overconfidence and overtrading:** Overestimating short-term forecasting skill and underestimating costs and mistakes.\n- **Sunk costs:** Continuing an unsupported decision because you already spent time or money on it.\n\nBefore investing, record your reasons, main risks, verification sources and when to reassess.\n': '\n**帳戶安全**\n- 使用證券經紀的官方網站或應用程式，不要點擊陌生訊息中的登入連結。\n- 如服務支援，請啟用多重因素認證。使用強度足夠且不重複的密碼，並妥善保管密碼、一次性驗證碼及復原碼。\n- 對要求遠端控制裝置、轉賬至私人戶口、索取驗證碼或收取解凍費的要求保持警惕。\n- 留意登入提示、買賣盤及結單。如有異常，請透過官方渠道聯絡經紀。\n\n**思維陷阱**\n- **害怕錯失機會（FOMO）：** 股價急升後匆忙追入。\n- **損失厭惡：** 只着眼於追回損失，忽略投資理據已經改變。\n- **確認偏誤：** 只尋找支持自己觀點的消息，忽略相反證據。\n- **過度自信及過度交易：** 高估短期預測能力，低估成本及犯錯機會。\n- **沉沒成本：** 因已投入時間或金錢，便繼續一項缺乏理據的決定。\n\n投資前，請記錄你的理由、主要風險、核實資料來源，以及何時重新評估。\n',
    '\n- **Margin / leverage:** Borrowing or derivatives can magnify losses and lead to margin calls or forced sales.\n- **Short selling:** Borrow securities to sell, then buy them back to return. Rising prices can create very large losses; the process is more complex than an ordinary purchase.\n- **Options:** Values depend on the underlying price, time, volatility and more. Risks differ by strategy; some selling strategies have extremely high or theoretically unlimited losses.\n- **Leveraged / inverse ETFs:** Targets usually apply to a specified daily multiple or inverse return. Daily resets and compounding can make longer-term results differ from a simple multiple.\n\nYou do not need to master these tools now. Learn their added complexity and risk before considering their use.\n': '\n- **孖展／槓桿：** 借貸或衍生工具可能放大損失，並導致追繳保證金或被強制平倉。\n- **沽空：** 借入證券後賣出，再買回證券歸還。若價格上升，可能造成非常大的損失；其流程亦比一般買入複雜。\n- **期權：** 價值取決於相關資產價格、時間、波幅等因素。不同策略的風險各異；部分期權沽出策略的損失可能極高，理論上甚至沒有上限。\n- **槓桿／反向 ETF：** 目標通常是指定的每日倍數回報或反向回報。每日重設及複利效應，可能令較長期回報偏離簡單倍數。\n\n你現在不需要精通這些工具。考慮使用前，應先了解其額外複雜性及風險。\n',
    '\nThe beginner path covers:\n\n1. Stocks, bonds, indices, ETFs, dividends, market capitalization, exchanges and brokers.\n2. OHLC, candlesticks, patterns, volume, quotes, timeframes and adjusted prices.\n3. SMA / EMA, RSI, MACD, Bollinger Bands, Stochastic, ADX, OBV, Support and Resistance, and Fibonacci Retracement, including their limits.\n4. Market, limit and stop orders; spreads, liquidity, costs, time in force, execution and settlement.\n5. The Income statement, Balance sheet, Cash flow statement, revenue, profit, EPS, P/E, margins, debt and filings.\n6. Company, industry, economic, expectation and liquidity drivers of prices.\n7. Price return, total return, compounding, benchmarks, volatility, drawdowns, inflation, currencies and fees.\n8. Investor protection, social-media scams, account security, thinking traps and advanced-product risks.\n\n**Scope:** Introductory stock investing. Consult official documents for local taxes, trading rules and product terms. Short selling, margin, options, futures and leveraged products are introduced only at a basic risk-awareness level.': '\n本入門課程涵蓋：\n\n1. 股票、債券、指數、ETF、股息、市值、交易所及證券經紀。\n2. OHLC、K 線、形態、成交量、報價、時間週期及經調整價格。\n3. SMA／EMA、RSI、MACD、布林通道、隨機指標、ADX、OBV、支持位與阻力位，以及斐波那契回撤，並介紹其局限。\n4. 市價盤、限價盤及止蝕盤；買賣差價、流動性、成本、有效期限、成交及交收。\n5. 損益表、資產負債表、現金流量表、收入、利潤、EPS、P/E、利潤率、債務及申報文件。\n6. 公司、行業、經濟、市場預期及流動性如何影響價格。\n7. 價格回報、總回報、複利、基準、波幅、跌幅、通脹、貨幣及費用。\n8. 投資者保障、社交媒體騙局、帳戶安全、思維陷阱及進階產品風險。\n\n**課程範圍：** 股票投資入門。當地稅務、交易規則及產品條款請以官方文件為準。沽空、孖展、期權、期貨及槓桿產品只作基本風險認識介紹。',
    "\n- **Market data:** The third-party Python package `yfinance` retrieves Yahoo Finance historical data.\n- **Data rights:** Availability for download does not establish permission for public redistribution. `yfinance` is not an officially endorsed Yahoo open API.\n- **Course submissions:** If an assignment requires an open API or verifiable open dataset, confirm that this source qualifies or choose a source with clear licensing.\n- **Adjusted prices:** Daily OHLC with `auto_adjust=True` is adjusted. Check definitions, missing data and corporate actions.\n- **Candlestick examples:** The pattern gallery uses synthetic OHLC to show structure. The Learning Home price challenge and real-market lab use historical OHLCV. The price challenge selects a historical sample with nearby SMA and MACD crossovers, hides its next 20 trading days, and reveals them after submission. The selected symbol, dates and source appear beside the exercise. Pattern names and definitions can vary and do not establish predictions.\n- **Earnings example:** Learning Home uses NVIDIA's November 20, 2024 announcement of fiscal Q3 2025 results, with the announcement linked on the page, to explore expectations and price reactions.\n- **Trading:** Educational exploration only; there is no broker connection or real order submission.": '\n- **市場數據：** 第三方 Python 套件 `yfinance` 用於擷取 Yahoo Finance 的歷史數據。\n- **數據權利：** 可以下載數據並不代表獲准公開再分發。`yfinance` 並非 Yahoo 官方認可的開放 API。\n- **課程作業：** 如作業要求使用開放 API 或可核實的開放數據集，請確認此來源是否符合要求，否則應選用授權條款清晰的來源。\n- **經調整價格：** 使用 `auto_adjust=True` 的每日 OHLC 數據已作調整。請核對定義、缺漏數據及公司行動。\n- **蠟燭圖示例：** 形態圖庫使用模擬 OHLC 展示結構。學習首頁的價格挑戰及真實市場實驗室則使用歷史 OHLCV。價格挑戰會選取 SMA 與 MACD 在相近時間出現交叉的歷史樣本，隱藏其後 20 個交易日，並在提交答案後顯示。練習旁會列出所選代號、日期及來源。形態名稱及定義可能不同，不能據此作出預測。\n- **業績示例：** 學習首頁使用 NVIDIA 在 2024 年 11 月 20 日公布的 2025 財政年度第三季業績（頁面附有公告連結），探討市場預期及價格反應。\n- **交易：** 本課程只供教學探索，不會連接證券經紀或提交真實買賣盤。',
    "\nThe project takes inspiration from the public structure of IBKR Campus / Traders' Academy, without copying its lesson content:\n- Start with stocks and ETFs, then explore market structure, research, risk and practice.\n- Combine concepts, examples, interactive exploration and knowledge checks.\n- Allow retries and distinguish lesson completion from quiz results.\n\nThe explanations and examples are independently written and do not represent IBKR courses or advice. English indicator and financial-statement names follow TradingView's published terminology.\n\n**IBKR references:** [Course directory](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [Introduction to Stocks](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [Progress and quizzes](https://www.interactivebrokers.com/campus/about-academy-quizzes/)\n\n**TradingView terminology:** [Candlesticks](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [Technical indicators](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [Financial statements](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)\n": "本項目參考 IBKR Campus／Traders' Academy 的公開課程架構，但沒有複製其課程內容：\n- 由股票及 ETF 開始，再探索市場結構、研究、風險及實踐。\n- 結合概念、示例、互動探索及知識檢查。\n- 允許重做，並區分課堂完成狀態與測驗結果。\n\n所有解說及示例均為獨立撰寫，並不代表 IBKR 課程或建議。英文技術指標及財務報表名稱依照 TradingView 公布的術語。\n\n**IBKR 參考資料：** [課程目錄](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [股票入門](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [進度及測驗](https://www.interactivebrokers.com/campus/about-academy-quizzes/)\n\n**TradingView 術語：** [蠟燭圖](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [技術指標](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [財務報表](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)\n",
    "\n- [Investor.gov: Investing basics, risk, compounding and diversification](https://www.investor.gov/introduction-investing)\n- [Investor.gov: Order types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders)\n- [Investor.gov: Common scams](https://www.investor.gov/additional-resources/spotlight/common-scams)\n- [SEC EDGAR: Public company filings](https://www.sec.gov/edgar/search/)\n\nThese resources primarily address the US. Broker authorization, taxes, trading, settlement and investor protection vary elsewhere. Check your local regulator and broker's documents.": '\n- [Investor.gov：投資基礎、風險、複利及分散投資](https://www.investor.gov/introduction-investing)\n- [Investor.gov：買賣盤類型](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders)\n- [Investor.gov：常見騙局](https://www.investor.gov/additional-resources/spotlight/common-scams)\n- [SEC EDGAR：上市公司申報文件](https://www.sec.gov/edgar/search/)\n\n以上資源主要針對美國市場。其他地區的經紀授權、稅務、交易、交收及投資者保障規則各有不同。請查閱當地監管機構及經紀的文件。',
})


# Language selector and course duration labels.
ZH.update({
    "Language": "語言",
    "LESSON": "課堂",
    "English / 繁體中文": "英文／繁體中文",
    "About 10–12 minutes": "約 10–12 分鐘",
    "About 8–10 minutes": "約 8–10 分鐘",
    "About 15–25 minutes": "約 15–25 分鐘",
    "About 25–35 minutes": "約 25–35 分鐘",
    "About 15–20 minutes": "約 15–20 分鐘",
    "About 6–8 minutes": "約 6–8 分鐘",
})


# Candlestick gallery names and interface labels.
ZH.update({
    'Single candlesticks': '單根 K 線形態',
    'Two-candle patterns': '雙根 K 線形態',
    'Three-candle patterns': '三根 K 線形態',
    'Continuation patterns': '持續形態',
    'Long bullish candle': '長陽燭',
    'Long bearish candle': '長陰燭',
    'Bullish Marubozu': '光頭光腳陽燭',
    'Bearish Marubozu': '光頭光腳陰燭',
    'Doji': '十字星',
    'Long-legged Doji': '長腳十字星',
    'Dragonfly Doji': '蜻蜓十字星',
    'Gravestone Doji': '墓碑十字星',
    'Spinning Top': '陀螺線',
    'Hammer': '錘頭線',
    'Hanging Man': '上吊線',
    'Inverted Hammer': '倒錘頭線',
    'Shooting Star': '射擊之星',
    'Bullish Engulfing': '看漲吞噬形態',
    'Bearish Engulfing': '看跌吞噬形態',
    'Piercing Line': '刺透形態',
    'Dark Cloud Cover': '烏雲蓋頂',
    'Bullish Harami': '看漲孕線',
    'Bearish Harami': '看跌孕線',
    'Tweezer Bottom': '鑷底形態',
    'Tweezer Top': '鑷頂形態',
    'Inside Bar': '內包線',
    'Morning Star': '早晨之星',
    'Evening Star': '黃昏之星',
    'Morning Doji Star': '十字早晨之星',
    'Evening Doji Star': '十字黃昏之星',
    'Three White Soldiers': '三白兵',
    'Three Black Crows': '三隻烏鴉',
    'Three Inside Up': '三內升',
    'Three Inside Down': '三內降',
    'Rising Three Methods': '上升三法',
    'Falling Three Methods': '下降三法',
    'Bullish price action': '看漲價格走勢',
    'Bearish price action': '看跌價格走勢',
    'Strong bullish momentum within the bar': '該根 K 線內呈現強勁看漲動能',
    'Strong bearish momentum within the bar': '該根 K 線內呈現強勁看跌動能',
    'Neutral / indecision': '中性／猶豫不決',
    'Indecision / movement in both directions': '猶豫不決／雙向波動',
    'Potentially bullish in suitable context': '在合適背景下可能偏向看漲',
    'Potentially bearish in suitable context': '在合適背景下可能偏向看跌',
    'Potentially bullish after a decline': '下跌後可能偏向看漲',
    'Potentially bearish after a rally': '上升後可能偏向看跌',
    'Recognition checklist': '形態辨識清單',
    'Common interpretation': '常見解讀',
    'Candle structure': 'K 線結構',
    'Context': '市場背景',
    'Later confirmation': '後續確認',
    'Read the preceding trend': '先閱讀之前的趨勢',
    'Not an automatic trade signal': '並非自動交易訊號',
    'Traditional interpretation': '傳統解讀',
    'Selected pattern': '所選形態',
    'Prior price action': '此前價格走勢',
    'synthetic illustration': '模擬示意圖',
    'Read the context before the pattern': '先了解形態出現前的市場背景',
    'Illustrative price (not market data)': '示意價格（並非市場數據）',
    'Correct answer': '正確答案',
    'Question': '問題',
    'explanation': '解釋',
})


# Translations for introductory comparison tables.
ZH.update({
    'Product': '產品',
    'What you own': '持有的權益',
    'Possible returns': '可能回報',
    'Risks to understand': '須了解的風險',
    'Stock': '股票',
    'Bond': '債券',
    'Stock index': '股票指數',
    'ETF': '交易所買賣基金（ETF）',
    'Mutual fund': '互惠基金',
    'Term': '術語',
    'Plain-English meaning': '簡明解釋',
    'Group': '類別',
    'Pattern': '形態',
    'Candle count': 'K 線數量',
    'Key context': '重要背景',
    "Part of a company's equity": '公司的部分股權',
    'Price changes and possible dividends': '股價變動及可能獲派的股息',
    'Business, valuation and market-price risk': '企業、估值及市場價格風險',
    'Generally a claim against the issuer': '一般代表對發行人的債權',
    'Interest and repayment depend on terms and creditworthiness': '利息及還本安排取決於條款與信用狀況',
    'Credit, interest-rate, inflation and liquidity risk': '信貸、利率、通脹及流動性風險',
    'A rules-based measure of a group of securities': '按既定規則衡量一組證券的指標',
    'An index is a measure and generally cannot itself be traded like a share': '指數是一種衡量指標，一般不能像股票般直接買賣',
    'Constituents, weights and rebalancing affect what it represents': '成分、權重及重新調整安排會影響指數所代表的內容',
    'Fund shares traded on an exchange': '在交易所買賣的基金份額',
    'Depends on underlying assets, costs and market prices': '取決於相關資產、成本及市場價格',
    'Market risk, costs, tracking error and liquidity': '市場風險、成本、追蹤誤差及流動性',
    "Pooled money invested according to a fund's objectives": '集合資金，按照基金目標進行投資',
    'Depends on holdings, strategy and costs': '取決於持倉、策略及成本',
    'Market/strategy risk, management fees and redemption terms': '市場／策略風險、管理費及贖回條款',
    'An ownership interest in a company.': '持有公司的所有權權益。',
    'An initial public share offering; structures differ by market.': '首次公開發售股份；不同市場的制度各有不同。',
    'A market for existing securities; ordinary resales usually do not directly raise money for the issuer.': '買賣現有證券的市場；一般轉售通常不會直接為發行人集資。',
    'Commonly calculated as price × shares outstanding.': '一般以股價 × 已發行股份數目計算。',
    'A rules-based measure of a group of securities.': '按既定規則衡量一組證券的指標。',
    'How easily an asset can trade without a large price concession.': '資產在毋須大幅讓價的情況下進行交易的容易程度。',
    'Spreading sources of risk to reduce concentration, without guaranteeing against losses.': '分散不同風險來源以降低集中度，但不能保證避免損失。',
})


# Added translations for the virtual-portfolio lessons and remaining UI gaps.
ZH.update({
    'Monday 23 March 2020 — the S&P 500 has fallen a third in 23 sessions': '2020年3月23日（星期一）—— 標普500指數23個交易日內跌去三分之一',
    'Entry at the 23 Mar 2020 close · settled at the 31 Dec 2020 close': '以2020年3月23日收市價入場 · 以2020年12月31日收市價結算',
    "You can act at today's close and must hold whatever you choose until the end of 2020. What do you do?": '你可在今日收市時作出決定，並須持有至2020年底。你會怎樣做？',
    'Buy SPY — the S&P 500 ETF, 500 businesses in one ticker': '買入 SPY —— 標普500 ETF，一個代號買入500間企業',
    'Buy XOM — Exxon Mobil, one integrated oil major': '買入 XOM —— 埃克森美孚，單一綜合石油企業',
    'Stay in cash and wait for clarity': '持有現金，等待形勢明朗',
    'It is March 2020 and COVID-19 has gone global. Italy, Spain and then most of Europe are in lockdown, US states are closing schools and shops, and airlines are cutting flights. By the close on Monday 23 March the S&P 500 had fallen 33.9% from its 19 February peak in 23 trading sessions — the fastest drop of that size on record. The index closed at 2,237, roughly a third below its February record. The VIX had traded above 80 within the month, circuit breakers had halted trading four times in March, and the 10-year Treasury yielded less than 1%.\n\nThat Monday the Fed announced unlimited bond purchases, and Congress was close to a relief package worth roughly $2tn. No vaccine existed, and the news was about credit stress, unemployment claims and how long the shutdown would last.\n\nThe case for owning risk was not obvious, but it was not empty either: policy support was arriving faster and larger than in 2008, the index was back near 2016 valuation levels, the companies inside it were still profitable, and a shutdown of months is a different thing from a shutdown of years.\n\nSPY, the S&P 500 ETF, closed at **222.95**. Exxon Mobil, the largest energy name in the index, closed at **31.45** after oil demand collapsed and the company borrowed to protect its dividend. West Texas crude was near $23.': '現在是2020年3月，COVID-19 已在全球爆發。意大利、西班牙以至大部分歐洲國家相繼封城，美國各州關閉學校與商店，航空公司大幅削減航班。截至3月23日（星期一）收市，標普500指數在23個交易日內較2月19日高位下跌33.9%，是同幅度跌勢中有紀錄以來最快的一次。指數收報2,237點，較2月高位低約三分之一。VIX 在月內曾升穿80，3月期間熔斷機制四度暫停交易，10年期國債孳息率跌穿1%。\n\n該日（星期一）聯儲局宣布無限量購買債券，國會亦接近通過總值約2萬億美元的救助方案。當時尚未有疫苗，新聞焦點集中在信貸壓力、失業救濟申請，以及封城會持續多久。\n\n看好風險資產的理由並不明顯，但也並非全無：政策支持到位得比2008年更快、規模更大；指數估值回落至2016年水平；成分公司仍然錄得盈利；而「封幾個月」與「封幾年」是兩回事。\n\nSPY（標普500 ETF）收報 **222.95**。埃克森美孚是指數中最大的能源企業，收報 **31.45** —— 石油需求崩塌後，公司要借貸以維持股息。西德州原油價格約23美元。',
    '**What happened:** SPY closed the year at 373.88, **+67.7%** from that Monday. XOM closed at 41.22, **+31.1%**.\n\n**Why the basket won:** the rebound was broad — stimulus, remote work, cheap money — while one oil major carried its own problems: demand collapse, oil futures briefly trading below zero in April, and new borrowing to protect the dividend.\n\n**Lesson link:** a share price quotes one unit, not the value or the risk of the business. Spreading capital across hundreds of companies removes company-specific risk that no chart reading can remove.': '**發生了甚麼：** SPY 年底收報 373.88，較該日（星期一）收市價 **+67.7%**；XOM 收報 41.22，**+31.1%**。\n\n**為何一籃子勝出：** 反彈來得全面 —— 財政刺激、遙距工作、廉價資金；而單一石油企業要獨自承受自身問題：需求崩塌、4月原油期貨一度跌至負值、以及為保住股息而新增借貸。\n\n**課堂重點：** 股價只是「一個單位」的報價，不能代表整間企業的價值或風險。把資金分散到數百間公司，可消除任何看圖技巧都消除不了的個別公司風險。',
    '2 February 2022 — a rebound into an earnings release': '2022年2月2日 —— 業績公布前的反彈',
    'Entry at the 2 Feb 2022 close · settled at the 2 Mar 2022 close': '以2022年2月2日收市價入場 · 以2022年3月2日收市價結算',
    "The averages and the price disagree. You decide before the release: buy at today's close and hold, short it, or stay in cash?": '均線與股價走勢並不一致。你要在業績公布前決定：以今日收市價買入並持有、做空，還是持有現金？',
    'Buy META at 323.00 and hold through the report': '以 323.00 買入 META 並持有至業績公布',
    'Short META at 323.00 — profit if the price falls': '以 323.00 做空 META —— 股價下跌便有利潤',
    'Stay in cash through the event': '業績公布前持有現金',
    "Meta closed at **323.00** today, up from a January low of 294.63 but still below both its 50-day (326.47) and 200-day (337.72) averages, and 15% under the September 2021 record close of 382.18. Volume was ordinary.\n\nThe wider market was already shaky: the Nasdaq had fallen about 10% from its November high as the Fed prepared its first rate rise since 2018, and 10-year yields sat near 1.8%. Meta reports fourth-quarter results after the close. The market expects revenue near $33bn, daily active users close to 1.95bn, and a first-quarter guide that has to absorb Apple's ad-tracking change and heavier spending on the metaverse.": 'Meta 今日收報 **323.00**，較1月低位 294.63 回升，但仍低於50日線（326.47）與200日線（337.72），較2021年9月歷史收市高位 382.18 低約15%。成交量與平日相若。\n\n整體市況已見不穩：隨着聯儲局準備自2018年以來首次加息，納指較11月高位回落約10%，10年期債息徘徊在1.8%附近。Meta 將於收市後公布第四季度業績。市場預期收入約330億美元、每日活躍用戶約19.5億，而第一季指引須同時消化蘋果的廣告追蹤政策變化與元宇宙相關的龐大開支。',
    '**What happened:** 323.00 → 208.11, **-35.6%** over 20 trading sessions, most of it inside a single gap-down candle.\n\n**What the chart could and could not say:** candles, gaps and volume describe what has already happened. A price below its averages while revenue still grows is not a forecast of the next report either.\n\n**Lesson link:** charts compress information about the past; event risk sits outside the chart. The report date and the position size matter as much as the pattern.': '**發生了甚麼：** 323.00 → 208.11，20個交易日內 **-35.6%**，大部分跌幅集中在單一根跳空下跌的陰陽燭之內。\n\n**圖表能說與不能說的事：** 陰陽燭、跳空與成交量只描述「已經發生」的事。收入仍在增長而股價跌穿均線，也不能預測下一份業績。\n\n**課堂重點：** 圖表壓縮的是過去的資訊，事件風險在圖表以外。業績日期與倉位大小，跟形態本身同樣重要。',
    '3 December 2018 — a close near the day high after a 20% fall': '2018年12月3日 —— 跌20%後收市接近當日高位',
    'Entry at the 3 Dec 2018 close · settled at the 3 Jan 2019 close': '以2018年12月3日收市價入場 · 以2019年1月3日收市價結算',
    "Do you buy at this close, wait for a close above today's high of 184.94 before acting, or short a break below today's low?": '你會以收市價買入、等收市價升穿今日高位 184.94 才行動，還是待跌穿今日低位後做空？',
    "Buy at 184.82 — act on today's session alone": '以 184.82 買入 —— 單憑今日走勢行事',
    'Wait for a close back above 184.94 before buying': '等收市價重上 184.94 以上才買入',
    'Short only if the next session closes below the low (181.21)': '只有當下一個交易日收低於今日低位（181.21）才做空',
    "Apple closed at **184.82** on 3 December 2018, 20% below its October record close of 232.07 and down 8% over the previous twenty sessions.\n\nToday's session opened at 184.46, traded as low as 181.21, then finished at 184.82, just under the day's high of 184.94. The day's range was 3.73 points, narrower than the 5.1-point average of the previous month.\n\nThe news was not helping: reports said iPhone production had been cut, the trade war with China was escalating, and the Fed was still raising rates. Support from earlier in the year had already been broken. The next session is 4 December.": '蘋果於2018年12月3日收報 **184.82**，較10月歷史收市高位 232.07 低20%，過去20個交易日累跌8%。\n\n今日開市 184.46，最低見 181.21，最終收報 184.82，略低於當日高位 184.94。全日振幅 3.73 點，較上月平均 5.1 點為窄。\n\n消息面並不配合：有報道指 iPhone 產量已被削減、中美貿易戰升溫、聯儲局仍在加息。年初的支持位亦早已失守。下一個交易日是12月4日。',
    "**What happened:** Apple closed at 142.19 on 3 January 2019, **-23.1%** from the hammer's close. Confirmation never arrived: the very next session closed at 176.69, below the candle's low, and on 2 January the company cut its revenue guidance. Acting on that breakdown instead earned **+19.5%**.\n\n**The honest reading:** the shape had every ingredient of a textbook hammer — long lower wick, tiny body, close near the high, a 20% decline behind it. What it lacked was context: iPhone estimates were being cut, the trade war was escalating, and the trend was down. Without confirmation it was a guess, and this one cost nearly a quarter of the stake.\n\n**Lesson link:** a candle describes who won one session. It is a hypothesis, not a verdict, and confirmation plus context are what separate a signal from a guess.": '**發生了甚麼：** 蘋果於2019年1月3日收報 142.19，較該根陰陽燭的收市價 **-23.1%**。確認始終沒有出現：下一個交易日即收報 176.69，跌穿該根燭的低位；1月2日公司更下調收入指引。若改為順勢做空，反而賺 **+19.5%**。\n\n**實話實說：** 這根燭具備錘子線的全部要素 —— 長下影、小實體、收市接近高位、之前已跌20%。它缺的是背景：iPhone 預測被下調、貿易戰升溫、趨勢向下。未經確認便入場，只是一次猜測，而這次猜測輸掉近四分之一本金。\n\n**課堂重點：** 一根陰陽燭只說明「那一節誰贏了」。它是一個假設，不是判決；確認與背景，才是訊號與猜測之間的分界。',
    '13 March 2023 — a golden cross in the middle of a banking panic': '2023年3月13日 —— 銀行危機中的黃金交叉',
    'Entry at the 13 Mar 2023 close · settled at the 31 Jul 2023 close': '以2023年3月13日收市價入場 · 以2023年7月31日收市價結算',
    "The averages have just crossed. Buy at today's close and hold to the end of July, short it, or wait for a pullback to the 50-day before buying?": '均線剛剛交叉。你要以今日收市價買入並持有至7月底、做空，還是等股價回落至50日線才買？',
    'Buy QQQ at 290.69 — the trend signal has turned': '以 290.69 買入 QQQ —— 趨勢訊號已經轉向',
    'Short QQQ at 290.69 — the banking panic is not over': '以 290.69 做空 QQQ —— 銀行危機尚未結束',
    'Wait for a pullback to the 50-day (about 290) before buying': '等股價回落至50日線（約290）才買入',
    'QQQ closed at **290.69** on Monday 13 March 2023. Today the 50-day average (290.18) closed just above the 200-day (290.11) for the first time since the death cross of 1 March 2022. Price sits above both averages, but MACD is still marginally below its signal line, and RSI(14) reads about 45 — neither overbought nor washed out. Volume ran roughly 60% above its twenty-day average.\n\nThe backdrop is a banking panic: Silicon Valley Bank failed on Friday 10 March, Signature Bank was closed by regulators over the weekend, and the Fed meets again on 22 March after raising rates by 4.5 points in a year. The index is 11.7% above its December low of 260.10 and 28% below the November 2021 record of 403.99.': 'QQQ 於2023年3月13日（星期一）收報 **290.69**。今日50日線（290.18）輕微升穿200日線（290.11），是2022年3月1日死亡交叉以來首次。股價位於兩條均線之上，但 MACD 仍略低於訊號線，RSI(14) 約45 —— 既非超買，也未算超賣。成交量較20日平均高約60%。\n\n背景是一場銀行業恐慌：矽谷銀行於3月10日（星期五）倒閉，Signature Bank 在週末被監管機構接管；聯儲局一年內已加息4.5厘，並將於3月22日再次議息。指數較12月低位 260.10 高11.7%，較2021年11月高位 403.99 低28%。',
    '**What happened:** 290.69 → 383.68 by 31 July, **+32.0%**. The pullback never came: between the signal and the end of July the lowest close was the signal day itself.\n\n**Why the same bullish alignment worked here:** the cross arrived after a 35.6% drawdown and twelve months of a downtrend, with RSI near 45 rather than 70 and price only 0.2% above its averages — early in a turn, not extended at the end of a run. The identical "bullish" picture in late 2021, at a record high after an eighteen-month rally with RSI near 70, preceded a 30% fall. The indicator described the same thing both times; what it was worth depended on where in the cycle it appeared.\n\n**Lesson link:** indicators describe trend and momentum, and a trend-following signal used early — with a stop below the averages — is exactly what the textbook says to do. They still do not predict; they describe, and the surrounding conditions decide how much that description is worth.': '**發生了甚麼：** 290.69 → 383.68（7月31日），**+32.0%**。回調始終沒有出現：由訊號日至7月底，最低收市價就是訊號日當天。\n\n**同一個看漲排列為何這次有效：** 這次交叉出現在35.6%回撤、長達十二個月的跌勢之後，RSI 約45而非70，股價只比均線高0.2% —— 屬於轉勢初段，而非一段升勢的末端。2021年底那幅一模一樣的「看漲」圖，出現在歷史新高、18個月升市之後、RSI 近70，結果先跌三成。指標兩次描述的是同一件事；它的價值取決於出現在週期的哪個位置。\n\n**課堂重點：** 指標描述趨勢與動能；在趨勢初段使用順勢訊號（並把止蝕放在均線之下），正是教科書要求做的事。它們仍然不預測，只描述，而周邊環境決定這份描述值多少。',
    "25 May 2023 — Nvidia's guidance lands after the close": '2023年5月25日 —— Nvidia 的指引在收市後公布',
    'Entry at the 25 May 2023 open · settled at the 30 Jun 2023 close': '以2023年5月25日開市價入場 · 以2023年6月30日收市價結算',
    'Before the opening bell, how do you place the order?': '開市前，你會怎樣落盤？',
    'Place a market order at the open — accept whatever price the market gives': '開市時以市價盤買入 —— 接受市場給的任何價格',
    "Place a limit order at yesterday's close (305.38) and wait for a fill": '以昨日收市價（305.38）掛限價盤，等待成交',
    'Stay in cash': '持有現金',
    "NVDA closed at **305.38** on 24 May 2023, already up more than 100% that year on optimism about AI chips. After the close it reported quarterly revenue of $7.19bn and guided the current quarter to about $11bn — roughly 50% above the $7.2bn consensus — with gross margin near 68%.\n\nYou want to own the shares today. Pre-market quotes sit far above yesterday's close, but the official opening price is not yet known, and a fast market can move before your order reaches the book. The Fed had raised rates to 5.25% that month, and AI was the strongest theme in the market.": 'NVIDIA 於2023年5月24日收報 **305.38**，年內已因人工智能晶片前景而升逾一倍。收市後公司公布季度收入 71.9 億美元，並指引本季收入約110億美元 —— 較市場共識的72億美元高約五成，毛利率約68%。\n\n你想今日就買入。開市前報價遠高於昨日收市價，但正式開市價尚未確定，急速的市況也可能在你落盤前已經變動。當月聯儲局已加息至5.25厘，人工智能是市場最強的主題。',
    '**What happened:** the market order paid 26% more than the last printed price and still gained **+9.8%** by 30 June. The limit order never filled, so it earned nothing and missed the **+38.5%** move from 305.38 to 423.02.\n\n**Why the limit order lost:** once the news is public, yesterday\'s price is gone. A limit order protects you from paying up, and that protection is exactly what you pay with — you may not own the stock at all.\n\n**Lesson link:** order type is a trade-off between price certainty and fill certainty. Market orders accept price risk; limit orders accept execution risk. Neither is "safer" in the abstract.': '**發生了甚麼：** 市價盤較最後成交價多付26%，到6月30日仍然賺 **+9.8%**。限價盤從未成交，因此一分錢也賺不到，錯過了由 305.38 升至 423.02 的 **+38.5%** 升幅。\n\n**限價盤為何落敗：** 消息一旦公開，昨日的價格就不存在。限價盤保護你不必追價，而這份保護正是你要付出的代價 —— 你可能完全買不到貨。\n\n**課堂重點：** 買賣盤類型是「價格確定性」與「成交確定性」之間的取捨。市價盤接受價格風險；限價盤接受執行風險。兩者在抽象層面都談不上「更安全」。',
    '10 August 2021 — Carvana: revenue doubling, cash flow negative': '2021年8月10日 —— Carvana：收入倍增，現金流為負',
    'Entry at the 10 Aug 2021 close · settled at the 30 Jun 2022 close': '以2021年8月10日收市價入場 · 以2022年6月30日收市價結算',
    "Buy at today's close and hold to 30 June 2022, short it, or stay in cash?": '你要以今日收市價買入並持有至2022年6月30日、做空，還是持有現金？',
    'Buy CVNA at 370.10': '以 370.10 買入 CVNA',
    'Short CVNA at 370.10 — profit if the story breaks': '以 370.10 做空 CVNA —— 故事一旦破裂便有利潤',
    'Stay in cash until the cash flow turns positive': '持有現金，待現金流轉正',
    'Carvana closed at **370.10**, a market value above $60bn. It had just reported quarterly revenue of $3.3bn — roughly three times the year before — and was growing retail units faster than any other US used-car retailer.\n\nThe backdrop was extraordinary: used-car prices were at record highs, money was still cheap, and the company was opening new markets every quarter. The same filings showed negative free cash flow, inventory financed with debt, and sale-leaseback and related-party arrangements with the dealership network run by its founding family. The shares traded near ten times trailing sales with negative earnings.': 'Carvana 收報 **370.10**，市值逾600億美元。公司剛公布季度收入 33 億美元 —— 約為上一年同期的三倍 —— 零售單位增長速度在美國二手車零售商中最快。\n\n背景相當特殊：二手車價格處於歷史高位、資金仍然便宜、公司每季都在開拓新市場。不過同一份文件亦顯示自由現金流為負、存貨以債務融資，以及與創辦家族經營的車行網絡之間的售後回租及關聯交易安排。股價約為往績市銷率的十倍，而盈利為負。',
    '**What happened:** 370.10 → 22.58 by 30 June 2022, **-93.9%**.\n\n**Where the warning was:** revenue growth is not cash. Inventory was funded with debt, loans and leases were sold to related parties, and the whole structure depended on used-car prices staying high and money staying cheap. When both turned, the equity was wiped out.\n\n**Lesson link:** read operating cash flow, debt maturities and who the counterparties are before the story becomes consensus. A rising revenue line can hide a business that is financing its own growth.': '**發生了甚麼：** 370.10 → 22.58（2022年6月30日），**-93.9%**。\n\n**警號在哪裡：** 收入增長不等於現金。存貨靠債務支撐，貸款與租賃被售予關聯方，整個結構依賴二手車價格持續高企、資金持續便宜。兩者同時逆轉，股東權益便被抹去。\n\n**課堂重點：** 在故事成為共識之前，先讀經營現金流、債務到期結構，以及交易對手是誰。一條上升的收入線，可以掩蓋一門正在為自身增長融資的生意。',
    '20 April 2022 — Netflix reports after the close': '2022年4月20日 —— Netflix 在收市後公布業績',
    'Entry at the 19 Apr 2022 close · settled at the 20 Apr 2022 close': '以2022年4月19日收市價入場 · 以2022年4月20日收市價結算',
    'You decide before the release: buy at 348.61 and hold through the print, short it, or stay in cash?': '你要在公布前決定：以 348.61 買入並持有、做空，還是持有現金？',
    'Buy NFLX at 348.61 and hold through the report': '以 348.61 買入 NFLX 並持有至業績公布',
    'Short NFLX at 348.61 — profit if the print disappoints': '以 348.61 做空 NFLX —— 業績失望便有利潤',
    'Stay in cash through the print': '業績公布前持有現金',
    'On 19 April 2022 Netflix closed at **348.61**, roughly half its November 2021 high of 690. Three months earlier management had guided to about 2.5 million net subscriber additions for the first quarter, and consensus still expected growth.\n\nThe setup was uncomfortable: the pandemic pull-forward was over, Disney+ and other services were taking share, and the shares had already de-rated twice — in January on that guidance, and again as the Fed began raising rates. The report lands after the close.': '2022年4月19日，Netflix 收報 **348.61**，約為2021年11月高位 690 的一半。三個月前管理層曾指引第一季淨增用戶約250萬，市場共識仍預期增長。\n\n局勢並不輕鬆：疫情期間的提前增長已結束，Disney+ 等平台正在搶佔份額，股價亦已兩度下調估值 —— 1月因該份指引，其後隨聯儲局開始加息。業績將於收市後公布。',
    '**What happened:** 348.61 → 226.19 in one session, **-35.1%**, the worst day for the stock since 2004.\n\n**Nothing about the business changed that week** — revenue still grew. The *expectation* changed. The price already contained years of subscriber growth, so a small miss became a large re-pricing.\n\n**Lesson link:** prices move on the gap between what was priced in and what arrived. Being right about the company is not the same as being right about the stock.': '**發生了甚麼：** 348.61 → 226.19，單一交易日 **-35.1%**，是該股自2004年以來最差的一天。\n\n**那一週企業本身沒有改變** —— 收入仍在增長。改變的是*預期*。股價早已包含多年的用戶增長，一個小幅落差便被放大成大規模重新定價。\n\n**課堂重點：** 價格變動源於「已被定價的預期」與「實際結果」之間的差距。看對公司，不等於看對股票。',
    '27 January 2021 — GameStop closes 135% higher in one session': '2021年1月27日 —— GameStop 單日收升135%',
    'Entry at the 27 Jan 2021 close · settled at the 19 Feb 2021 close': '以2021年1月27日收市價入場 · 以2021年2月19日收市價結算',
    "Do you buy at today's close, short it, or stay in cash?": '你會以今日收市價買入、做空，還是持有現金？',
    'Buy GME at 347.51': '以 347.51 買入 GME',
    'Short GME at 347.51 — the squeeze has to end': '以 347.51 做空 GME —— 挾淡倉總會結束',
    'Stay in cash and watch': '持有現金，靜觀其變',
    "GME closed at **347.51** today, up 135% in a single session and more than fivefold from Friday's close. Short interest exceeded the free float, so more shares had been sold short than existed, and the borrow was getting harder to find.\n\nThe story had escaped finance. It was the top thread on r/wallstreetbets, Elon Musk had tweeted about it the night before, and posts talked about $1,000 a share. Two hedge funds had just put $2.75bn into the fund that was short the stock. Clearing houses raise margin requirements when volatility jumps like this, and your broker is the one that has to post the collateral.\n\nYou can buy at today's close and would hold to 19 February.": 'GME 今日收報 **347.51**，單一交易日升135%，較上星期五收市價升逾五倍。空頭持倉超過流通股數量，即被沽空的股份比實際存在的更多，借貨亦越來越難。\n\n故事已衝出財經版。它是 r/wallstreetbets 的置頂帖子，馬斯克在前一晚發帖提及，帖文中有人談到每股1,000美元。兩間對沖基金剛向被沽空的基金注資27.5億美元。波動這樣跳升時，清算所會調高保證金要求，而負責繳付抵押品的是你的經紀。\n\n你可以今日收市價買入，並持有至2月19日。',
    '**What happened:** 347.51 → 40.59 by 19 February, **-88.3%**, with a -44% session in the middle and brokers restricting buys exactly when holders needed to sell.\n\n**The warning signs:** a story instead of a business, mechanics (short interest, leverage, halted buying) instead of fundamentals, urgency, and a crowd that treats disagreement as betrayal.\n\n**Lesson link:** risk is not only "the price might fall". It is also the rules changing while you hold, liquidity disappearing, and your own conviction being borrowed from someone else\'s feed.': '**發生了甚麼：** 347.51 → 40.59（2月19日），**-88.3%**，中間出現過單日 -44%，而經紀正好在持倉者最需要賣出的時候限制買入。\n\n**警號：** 只有故事沒有生意；只講機制（空頭持倉、槓桿、停止買入）不講基本面；催促你即刻行動；以及一個把異見視為背叛的群體。\n\n**課堂重點：** 風險不只是「價格可能下跌」，還包括持倉期間規則改變、流動性消失，以及你的信念其實是向別人的社交媒體帖子借來的。',
    'Starting capital': '起始資金',
    'Total return': '總回報',
    'Cash now': '現時現金',
    'Decisions settled': '已結算決定',
    'Nothing settled yet': '尚未有任何結算',
    'Every lesson ends with one dated decision taken from market history. Commit part of your cash, settle instantly, and carry the balance into the next lesson.': '每節課都以一個取自市場歷史的定日決定作結。投入部分資金、即時結算，並把餘額帶到下一節課。',
    'Rules: one fixed $100,000 stake per lesson, real historical prices, no fees, cash earns nothing.': '規則：每節課固定投入10萬美元、使用真實歷史價格、沒有費用、現金不計利息。',
    'How the balance moved, decision by decision': '資金如何隨每個決定變動',
    'Each point is the capital after that lesson settled.': '每一點代表該課結算後的資金。',
    'Capital after each settlement': '每次結算後的資金',
    'Break-even': '收支平衡',
    'Virtual capital': '虛擬資金',
    'Every decision you made': '你的每一個決定',
    'Lesson': '課節',
    'Event': '事件',
    'Decision': '決定',
    'Side': '方向',
    'Long': '長倉',
    'Short': '空倉',
    'Cash': '現金',
    'Stake': '投入',
    'Return': '回報',
    'Profit / loss': '盈虧',
    'Capital after': '其後資金',
    'Download portfolio CSV': '下載組合 CSV',
    'What the same money could have done': '同一筆錢本可做到的結果',
    'All cash, no decisions': '全程持有現金、不作決定',
    'Your run': '你的表現',
    'Best option every lesson (hypothetical)': '每課都選最佳選項（假設）',
    'The third figure is an upper bound, not a target: it assumes the full $100,000 stake in the best option every lesson, with no fees and perfect hindsight.': '第三個數字是上限，不是目標：它假設每節課都把10萬美元全數投入最佳選項，且沒有費用、完全後見之明。',
    'Best decision': '最佳決定',
    'Worst decision': '最差決定',
    'Reset the portfolio': '重設投資組合',
    'This clears every settled decision and returns the balance to $800,000.': '這會清除所有已結算決定，並把餘額回復至80萬美元。',
    'I understand this clears the whole run': '我明白這會清除整次紀錄',
    'Reset to $800,000': '重設至 80 萬美元',
    'Virtual portfolio': '虛擬組合',
    'Every decision you settled across the eight lessons is waiting on the portfolio page, with an equity curve, the cost of each choice and a reset button.': '你在八節課中已結算的每個決定，都可在組合頁查看：資金曲線、每個選擇的代價，以及重設按鈕。',
    'Now tally the virtual money': '現在結算虛擬資金',
    'Open the portfolio review →': '開啟組合回顧 →',
    'Open the portfolio →': '開啟投資組合 →',
    'Open Lesson 01 →': '開啟第 01 課 →',
    'Run a virtual portfolio through eight real market events': '以虛擬組合走過八個真實市場事件',
    'Start with $800,000, $100,000 at risk per lesson': '由80萬美元開始，每節課最多投入10萬美元',
    'No fees, no slippage. Every lesson you may stake $100,000 long, $100,000 short, or nothing. The point is not the score; it is feeling what a fixed stake and a missed expectation cost.': '沒有費用、沒有滑價。每節課你可投入10萬美元做長倉、10萬美元做空倉，或不投入。重點不在分數，而在於感受固定倉位與錯失預期的代價。',
    'One decision, settled with real prices': '一個決定，以真實價格結算',
    'The event': '事件',
    'Prices above are real historical closes. This is virtual money and a teaching exercise.': '以上價格為真實歷史收市價。本練習使用虛擬資金，只作教學用途。',
    'Price into the decision': '決策前的價格走勢',
    'Candles stop at the decision date. Anything after that stays hidden until you settle.': '陰陽燭只顯示至決策日。之後的走勢會隱藏，直至你結算。',
    'The candles for this event could not be loaded right now; the decision still works.': '目前未能載入此事件的陰陽燭；決定仍可照常進行。',
    'Your decision': '你的決定',
    'Holding-period return': '持有期回報',
    'Invested': '投入金額',
    'Capital after settlement': '結算後資金',
    'entry and settlement prices are real historical prices': '入場及結算價格均為真實歷史價格',
    'What the price did after the decision': '決策後的價格走勢',
    'Candles from the decision date to the settlement date, plus a few sessions of context.': '由決策日至結算日的陰陽燭，另加數個交易日作背景。',
    'Settled decisions are final for this run. Reset the whole portfolio on the Portfolio Review page.': '已結算的決定在本輪不可更改。可在「組合回顧」頁重設整個組合。',
    'Your call': '你的選擇',
    'Cash available': '可用現金',
    'each decision risks a fixed $100,000 stake, or nothing at all': '每個決定固定投入10萬美元，或不投入',
    'Lock it in and settle now': '確認並即時結算',
    'Choose one of the options first.': '請先選擇其中一個選項。',
    'Short options are settled like a simple inverse position: no borrow fee, no margin call, and losses can exceed the stake in real trading.': '做空選項以簡單反向倉位結算：不計借貨費、不計追收保證金；真實交易中虧損可超過本金。',
    'stake': '本金',
    'Cash left': '剩餘現金',
    'Entry and settlement': '入場與結算',
    'Decision date': '決策日',
    'How would an analyst investigate this?': '分析師會怎樣查證？',
    'Read one reasonable explanation': '閱讀一個合理的解釋',
    'Profit grew 20%, but analysts expected 30% and next-quarter guidance was cut. Investors compare the result with what was already priced in: the expectation changed, not only the reported number. Volume describes activity; it does not prove direction.': '盈利增長20%，但分析師預期30%，而下一季指引被下調。投資者會把結果與「已被定價的預期」比較：改變的是預期，不只是已公布的數字。成交量描述市場活動，不能證明方向。',
    'Yahoo Finance via yfinance; Sina US quotes via akshare when Yahoo is unreachable.': 'Yahoo Finance（透過 yfinance）；Yahoo 無法連線時改用新浪美股報價（透過 akshare）。',
    "\nThe project takes inspiration from the public structure of IBKR Campus / Traders' Academy, without copying its lesson content:\n- Start with stocks and ETFs, then explore market structure, research, risk and practice.\n- Combine concepts, examples, interactive exploration and a final quiz.\n- Allow retries in the final quiz and keep lesson completion separate from the quiz result.\n\nThe explanations and examples are independently written and do not represent IBKR courses or advice. English indicator and financial-statement names follow TradingView's published terminology.\n\n**IBKR references:** [Course directory](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [Introduction to Stocks](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [Progress and quizzes](https://www.interactivebrokers.com/campus/about-academy-quizzes/)\n\n**TradingView terminology:** [Candlesticks](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [Technical indicators](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [Financial statements](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)\n": "本專案在結構上參考 IBKR Campus / Traders' Academy 的公開框架，並未複製其課程內容： - 由股票與 ETF 開始，再探討市場結構、研究、風險與練習。 - 結合概念、示例、互動探索與最後測驗。 - 最後測驗可重複作答，課節完成狀態與測驗結果分開處理。 所有解釋與示例均獨立撰寫，並不代表 IBKR 課程或投資建議。英文技術指標與財務報表名稱沿用 TradingView 公布的術語。 **IBKR 參考：** [課程目錄](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [股票入門](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [進度與測驗](https://www.interactivebrokers.com/campus/about-academy-quizzes/) **TradingView 術語：** [陰陽燭](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [技術指標](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [財務報表](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)",
    "\n- **Market data:** `yfinance` retrieves Yahoo Finance historical data. If Yahoo is blocked or rate-limits the request, the app falls back to Sina US daily quotes through `akshare`; both return the same daily OHLCV columns.\n- **Data rights:** Availability for download does not establish permission for public redistribution. `yfinance` is not an officially endorsed Yahoo open API. `akshare` is an open-source wrapper around public Sina pages and is likewise not an official API; install the optional fallback with `pip install akshare`.\n- **Course submissions:** If an assignment requires an open API or verifiable open dataset, confirm that this source qualifies or choose a source with clear licensing.\n- **Adjusted prices:** Daily OHLC with `auto_adjust=True` is adjusted. Check definitions, missing data and corporate actions.\n- **Candlestick examples:** The pattern gallery uses synthetic OHLC to show structure. The Learning Home price challenge and real-market lab use historical OHLCV. The price challenge selects a historical sample with nearby SMA and MACD crossovers, hides its next 20 trading days, and reveals them after submission. The selected symbol, dates and source appear beside the exercise. Pattern names and definitions can vary and do not establish predictions.\n- **Earnings example:** Learning Home uses NVIDIA's November 20, 2024 announcement of fiscal Q3 2025 results, with the announcement linked on the page, to explore expectations and price reactions.\n- **Trading:** Educational exploration only; there is no broker connection or real order submission.\n": '- **市場數據：** `yfinance` 擷取 Yahoo Finance 的歷史數據。若 Yahoo 被封鎖或限流，應用會改用 `akshare` 取得新浪美股每日報價；兩者輸出的每日 OHLCV 欄位相同。 - **數據權利：** 可下載並不代表可公開再分發。`yfinance` 並非 Yahoo 官方認可的開放 API；`akshare` 是圍繞新浪公開網頁的開源封裝，同樣不是官方 API，可選備援可透過 `pip install akshare` 安裝。 - **課程提交：** 若作業要求使用開放 API 或可驗證的開放數據集，請先確認此來源是否符合要求，或改用授權清晰的來源。 - **經調整價格：** 使用 `auto_adjust=True` 的每日 OHLC 屬經調整數據，使用時須核實定義、缺失數據及公司行動。 - **蠟燭圖示例：** 形態圖庫以模擬 OHLC 展示結構；Learning Home 的價格挑戰與真實市場實驗室則使用歷史 OHLCV。價格挑戰會選取一段同時具備鄰近 SMA 與 MACD 交叉的歷史樣本，隱藏其後20個交易日，提交後才揭示。所選代號、日期及來源會顯示在練習旁邊。形態名稱與定義各處不同，並不構成任何預測。 - **業績示例：** Learning Home 使用 NVIDIA 於2024年11月20日公布2025財年第三季業績的個案，頁面附有公告連結，用以探討預期與價格反應。 - **交易：** 只作教學探索；不連接任何經紀，亦不提交真實買賣盤。',
    'Portfolio Review': '組合回顧',
    '8 decisions': '8 個決定',
    'Compare shortlisted stocks': '比較入選股票',
    'Gainers · top 10 · {period}': '升幅榜 · 前10 · {period}',
    'Losers · bottom 10 · {period}': '跌幅榜 · 後10 · {period}',
    'Return over selected period (%)': '所選期間回報（%）',
    'Pick at least one symbol to compare.': '請至少選擇一個代號以作比較。',
    'Not enough data for a loser list in this period.': '此期間數據不足以產生跌幅榜。',
    'Not enough data for a gainer list in this period.': '此期間數據不足以產生升幅榜。',
    'Select up to about eight names to keep the charts readable.': '最多選擇約八個名稱，以保持圖表清晰。',
    'Filter stocks, rank candidates and compare the shortlisted names.': '篩選股票、為候選股份排序，並比較入選名單。',
    'Study one stock or index through its price history and company fundamentals.': '透過價格歷史與公司基本面，研究單一股票或指數。',
    'This is not the share price. Each series starts at 100 so you can compare percentage paths.': '這不是股價。每條序列都以100為起點，方便比較百分比走勢。',
    'No stocks match the current filters. Adjust the return or volatility limits to compare candidates.': '沒有股票符合目前篩選條件。請調整回報或波幅上限，以比較其他候選股份。',
    'Choose from the stocks that passed your filters. Both charts below use the same selected names and look-back window.': '請從通過篩選的股票中選擇。下方兩張圖表使用相同的入選名單及回顧期間。',
    "Gainers and losers rank individual stocks by cumulative return over the selected {period} window, using each stock's first and last available adjusted close in that window. Broad-market ETFs are excluded. Individual stocks may have slightly different first available dates.": '升幅榜與跌幅榜按所選 {period} 期間的累計回報，為個別股票排序，採用該股在期內首個及最後一個可用的經調整收市價；大市 ETF 不包括在內。個別股票的首個可用日期可能略有不同。',
    'Market Overview focuses on market breadth, leaders and volume. Use the Screener for individual stock filtering and comparison.': 'Market Overview 側重市場寬度、領先股份與成交量。若要篩選及比較個別股票，請使用選股器。',
    'Period return uses the first and last valid close; annualized volatility is daily-return standard deviation × √252; max drawdown is the worst decline from a prior peak.': '期間回報採用首個及最後一個有效收市價；年化波幅為每日回報標準差 × √252；最大回撤為由先前高位起的最大跌幅。',
    'Start with Lesson 01. At the end of every lesson you stake a fixed $100,000 on one dated market event — long, short, or cash — and it settles on the spot.': '由第 01 課開始。每節課結束時，你會在一個定日的市場事件上投入固定的10萬美元 —— 做長倉、做空倉，或持有現金 —— 並即時結算。',
})

# Course body, quiz and risk-lesson translations.
ZH.update({
    'Historical sample: {ticker}({name}) | Data cutoff: {cutoff}. After submission, the following 20 trading days appear to the right. Source: Yahoo Finance adjusted daily data.': '歷史樣本：{ticker}（{name}） | 數據截止：{cutoff}。提交後，右方會顯示其後20個交易日。來源：Yahoo Finance 經調整每日數據。',
    'Study the prices through **{date}** on the left. Consider prices relative to the averages, volume, and both MACD lines and the histogram.': '左方展示截至 **{date}** 的價格。請考慮價格相對均線、成交量，以及兩條 MACD 線與柱狀圖的關係。',
    '<div class="scenario-source">See Data & Methods for sources and definitions. The sample cutoff is {cutoff}. This is a historical learning exercise, not a prediction or investment recommendation.</div>': '<div class="scenario-source">來源與定義見「數據與方法」。樣本截止日為 {cutoff}。此為歷史學習練習，並非預測或投資建議。</div>',
    'THE $800,000 CHALLENGE': '80萬美元挑戰',
    'Check yourself once at the end of the course, or download cleaned historical data for study.': '課程結束時自我檢測一次，或下載整理好的歷史數據自行研究。',
    'Final quiz and data tools': '最後測驗與數據工具',
    '<div class="callout">Learning goal: ask better questions instead of memorising a supposedly guaranteed signal.</div>': '<div class="callout">學習目標：學會問更好的問題，而不是背誦一個所謂必勝的訊號。</div>',
    'Initial Public Offering (IPO)': '首次公開招股（IPO）',
    'Secondary market': '二手市場',
    'Market capitalization': '市值',
    '<div class="callout">Start with three months. Hover over candles and inspect the OHLC values one by one.</div>': '<div class="callout">先看三個月。把游標移到每根陰陽燭上，逐一查看 OHLC 數值。</div>',
    '{symbol} · daily candles': '{symbol} · 每日陰陽燭',
    'NVDA · daily candles': 'NVDA · 每日陰陽燭',
    'A long body closes well above the open; wicks are relatively short.': '長實體收市明顯高於開市，影線相對較短。',
    '- Close is well above open. - The body covers much of the high/low range. - Judge length against recent candles, not a fixed dollar amount.': '- 收市明顯高於開市。 - 實體佔據大部分高低區間。 - 長短應與近期陰陽燭比較，而非固定的金額。',
    'A substantial open-to-close rise suggests buyers were stronger during this bar. It does not guarantee another rise.': '開市至收市大幅上升，代表這段時間內買方較強。但這不保證之後會再升。',
    'After a decline it may suggest easing selling pressure; late in a rally it may reflect short-term overextension.': '在跌勢之後出現，可能代表沽壓減弱；在升勢末段出現，則可能反映短線過度延伸。',
    'Check later closes, key levels, volume, the wider market and relevant company news.': '查看之後的收市價、關鍵水平、成交量、整體大市及相關公司消息。',
    'After a rally it may suggest weakening prices; late in a long decline it may accompany panic selling. Do not assume continued falls.': '在升勢之後出現，可能代表價格轉弱；在長期跌勢末段出現，則可能伴隨恐慌性拋售。不要假設會繼續下跌。',
    'Determine whether this is an initial breakout, a mid-trend move or an extended rally.': '判斷這是初次突破、趨勢中段，還是已延伸的升勢。',
    'Near support, watch whether a break continues; after a large decline, consider rebound risk.': '在支持位附近，觀察跌破後是否延續；在大幅下跌之後，要考慮反彈風險。',
    'After a strong trend it can prompt a check for changing momentum; inside a narrow range it may be ordinary noise.': '在強趨勢之後，可提示檢查動能是否改變；在窄幅區間內，可能只是雜訊。',
    'Around major news or volatile trading, consider event timing, volume and later price action.': '遇上重大消息或波動市況，要考慮事件時間、成交量及之後的價格走勢。',
    'More relevant after a decline or near support; elsewhere it may lack directional meaning.': '在跌勢之後或接近支持位時較有意義；其他情況下可能沒有方向性含義。',
    'More relevant after a rally or near resistance; it does not guarantee reversal.': '在升勢之後或接近阻力位時較有意義；但不保證會反轉。',
    'After a trend it may prompt a momentum check; inside consolidation it may not be significant.': '在趨勢之後可提示檢查動能；在整固區間內可能並不顯著。',
    'Look for a prior decline and proximity to a support area.': '要留意之前的跌勢，以及是否接近支持區。',
    'A prior rally is essential context; do not name the pattern from shape alone.': '之前的升勢是關鍵背景；不要單憑形狀就認定形態。',
    'Traditionally examined after a decline.': '傳統上在跌勢之後檢視。',
    'More relevant after a rally or near possible resistance than in a trendless range.': '在升勢之後或接近可能阻力位時，比在無趨勢的區間內更有意義。',
    'Usually discussed after a decline or pullback; less meaningful in a sideways range.': '通常在跌勢或回調之後討論；在橫行區間內意義不大。',
    'Usually considered after a rally; the meaning differs after an already large decline.': '通常在升勢之後考慮；若之前已大幅下跌，含義會不同。',
    'Usually discussed after a decline. Without the classical gap it may fit only a looser definition.': '通常在跌勢之後討論。若沒有典型的跳空，可能只符合較寬鬆的定義。',
    'Usually more relevant after a rally or near resistance.': '通常在升勢之後或接近阻力位時較有意義。',
    'Check the earlier decline and containment of the second body.': '檢查之前的跌勢，以及第二個實體是否被包住。',
    'Consider the earlier rally and resistance; in sideways trading it may be an ordinary small body.': '考慮之前的升勢與阻力；在橫行市況中，可能只是普通的小實體。',
    'Usually examined after a decline or near possible support.': '通常在跌勢之後或接近可能支持位時檢視。',
    'Usually examined after a rally or near possible resistance.': '通常在升勢之後或接近可能阻力位時檢視。',
    'Can occur during a trending consolidation or sideways phase.': '可出現在趨勢中的整固或橫行階段。',
    "Requires a preceding downtrend; a weak third-bar recovery reduces the pattern's quality.": '需要先有下跌趨勢；第三根燭反彈乏力會降低形態質素。',
    'Usually examined after a rally or near resistance.': '通常在升勢之後或接近阻力位時檢視。',
    'Usually examined after a decline, with a meaningful first body.': '通常在跌勢之後檢視，且第一根實體要有一定長度。',
    'After a decline it may describe recovery; after an extended rally it may indicate overheating.': '在跌勢之後，可描述復甦；在長期升勢之後，則可能代表過熱。',
    'Relevant after a rally; after an extended decline, rebound risk matters.': '在升勢之後有意義；在長期跌勢之後，反彈風險較為重要。',
    'Requires a preceding decline and meaningful third-bar directional evidence.': '需要先有跌勢，且第三根燭要有明確的方向證據。',
    "Consider the preceding rally, resistance and the third candle's decline.": '考慮之前的升勢、阻力，以及第三根燭的下跌。',
    'Needs earlier upward momentum. A break of key structure during the pullback changes the interpretation.': '需要先有向上的動能。若回調期間跌破關鍵結構，解讀便會改變。',
    'Needs preceding downward momentum; do not force the label if the rebound changes the structure.': '需要先有向下的動能；若反彈改變了結構，不要硬套標籤。',
    '{symbol} · Historical daily candles ({period})': '{symbol} · 歷史每日陰陽燭（{period}）',
    'Lesson 02B | Technical Indicators: From Lines to Meaning': '第 02B 課 | 技術指標：由線條到意義',
    'LESSON 02B · TECHNICAL INDICATORS': '第 02B 課 · 技術指標',
    'Learn what each indicator measures, then connect it to the price chart. Indicators help describe trend, momentum, volatility and volume; they do not predict the answer.': '了解每項指標量度甚麼，再把讀數連回價格圖表。指標有助描述趨勢、動能、波幅與成交量；它們不會預測答案。',
    'Start with candles alone. Choose one indicator to see its lines or lower panel, then read the explanation directly below the chart.': '先只看陰陽燭。選擇一項指標，查看它的線條或下方副圖，然後閱讀圖表正下方的解釋。',
    'Indicator lab | Learn one tool at a time': '指標實驗室 | 每次只學一件工具',
    'Data: {symbol} · {name}|{period}|{start} to {end}. Source: Yahoo Finance adjusted daily data.': '數據：{symbol} · {name}|{period}|{start} 至 {end}。來源：Yahoo Finance 經調整每日數據。',
    'Start with price, then choose a question': '先由價格開始，再選擇要問的問題',
    'Trend and trend strength': '趨勢與趨勢強度',
    'Which way is the average price moving? Is a stronger trend developing?': '平均價往哪個方向移動？趨勢是否正在增強？',
    'RSI, MACD, Stochastic': 'RSI、MACD、隨機指數',
    'How is the strength or recent position of price changing?': '價格的強弱或近期位置正在怎樣改變？',
    'Is the recent price range widening or narrowing?': '近期價格區間正在擴闊還是收窄？',
    'Price and volume': '價格與成交量',
    'Does the direction of cumulative volume agree with price?': '累積成交量的方向與價格一致嗎？',
    'Location and trend': '位置與趨勢',
    'Start with price structure and SMA / EMA direction. A fresh crossover alone is not enough.': '先看價格結構與 SMA / EMA 方向。單憑一次新交叉並不足夠。',
    'Next inspect RSI, MACD or Stochastic. Their information overlaps, so you do not need all three.': '再查看 RSI、MACD 或隨機指數。它們的資訊互相重疊，不需要三項全用。',
    'Volatility and volume': '波幅與成交量',
    'Use Bollinger Bands for changes in volatility, and volume / OBV for price-volume clues.': '用保力加通道觀察波幅變化，用成交量 / OBV 尋找價量線索。',
    'Check the opposite case and manage risk': '檢查相反情況並管理風險',
    'Review support, resistance, events and what would invalidate your idea. Look for opposing evidence.': '檢視支持位、阻力位、事件，以及甚麼情況會推翻你的想法。主動尋找相反證據。',
    'Clarify your goal, time horizon, affordable loss and whether you need this money for everyday expenses.': '釐清目標、持有時間、可承受的虧損，以及這筆錢是否需要應付日常開支。',
    'Research the security': '研究該證券',
    'Understand the business or product, asset type, risks, fees and reliable sources. Do not rely only on stock tips.': '了解業務或產品、資產類別、風險、收費與可靠資料來源。不要只靠股票貼士。',
    'Check the broker and account': '檢查經紀與帳戶',
    "Verify the broker's regulatory status, fees, client-asset arrangements, account currency and local rules.": '核實經紀的監管狀況、收費、客戶資產安排、帳戶貨幣及當地規則。',
    'Choose the order': '選擇盤型',
    'Check the symbol, buy or sell direction, quantity, order type, price conditions and duration.': '檢查代號、買或賣方向、數量、盤型、價格條件及有效期限。',
    'Review before submitting': '提交前覆核',
    'Check the estimated amount, bid-ask spread, fees and order summary. This practice submits no real orders.': '檢查預計金額、買賣差價、收費與訂單摘要。本練習不會提交任何真實買賣盤。',
    'Check fills and records': '檢查成交與紀錄',
    'An order may fill fully, fill partly, remain unfilled, be rejected or be canceled. Check price, quantity, fees and statements after a fill.': '買賣盤可能全部成交、部分成交、未成交、被拒絕或被取消。成交後要核對價格、數量、收費與月結單。',
    '<div class="callout">Bid-ask spread = best ask − best bid = $0.10. The spread is one trading cost. Quotes can change, and execution also depends on available liquidity and the order queue.</div>': '<div class="callout">買賣差價 = 最佳賣價 − 最佳買價 = $0.10。差價是一項交易成本。報價會變動，成交亦取決於可用流動性與排隊次序。</div>',
    '<div class="warning-callout">This page does not connect to a broker or place real orders. For actual order choices, execution rules and fees, use your regulated broker’s current documents.</div>': '<div class="warning-callout">此頁不連接任何經紀，亦不會提交真實買賣盤。實際落盤、成交規則與收費，請以你所屬受監管經紀的最新文件為準。</div>',
    'Lesson 04 | Research a Company Like a Detective': '第 04 課 | 像偵探一樣研究一家公司',
    'LESSON 04 · COMPANY RESEARCH LAB': '第 04 課 · 公司研究實驗室',
    'Start with three financial statements: Is the company profitable? Is cash coming in? What does it own and owe?': '先看三張財務報表：公司是否賺錢？現金是否流入？它擁有甚麼、欠下甚麼？',
    'Choose a statement': '選擇報表',
    'FINANCIAL STATEMENT': '財務報表',
    'Income statement': '損益表',
    'How much did it earn during the period?': '期內賺了多少？',
    'Start with revenue and subtract direct costs, operating expenses, interest and taxes to understand gross profit, operating income and net income.': '由收入開始，減去直接成本、營運開支、利息與稅項，得出毛利、經營溢利與淨利潤。',
    '✓ Currently viewing': '✓ 現正查看',
    'What does it own and owe now?': '它現時擁有甚麼、欠下甚麼？',
    'Compare cash, receivables, inventory and equipment with liabilities and equity to understand financial position.': '把現金、應收帳款、存貨與設備，與負債及權益比較，了解財務狀況。',
    'View chart + walkthrough →': '查看圖表與逐步解說 →',
    'Cash flow statement': '現金流量表',
    'How did cash actually move?': '現金實際如何流動？',
    'Separate operating, investing and financing cash flows. Was cash generated by the business, spent on expansion or raised through funding?': '把經營、投資與融資現金流分開。現金是業務產生、用於擴張，還是透過融資取得？',
    'Orange Grove Drinks · Profit bridge': 'Orange Grove Drinks · 利潤橋',
    'Read the Income statement step by step': '逐步閱讀損益表',
    'Step 1 | Revenue $10,000': '第 1 步 | 收入 $10,000',
    "Customers' drink and snack purchases create $10,000 of sales. Making products, paying staff and running stores still cost money. For a real company, ask whether growth came from more sales, higher prices, acquisitions or currency changes, and check how revenue is recognized.": '顧客購買飲品與小食，帶來 $10,000 銷售額。生產產品、支付員工與營運門店仍然要花錢。對真實公司，要問增長來自更多銷量、加價、收購還是匯率變化，並查看收入如何確認。',
    'Step 2 | Subtract direct costs of $4,000 → gross profit $6,000': '第 2 步 | 減去 $4,000 直接成本 → 毛利 $6,000',
    'Direct costs relate to providing the product: fruit, ingredients, cups and food in this example. $10,000 − $4,000 = $6,000. Gross margin = $6,000 ÷ $10,000 = 60%. Each $1 of sales leaves $0.60 after direct costs to cover other expenses and profit.': '直接成本指提供產品所需：本例中的水果、材料、杯與食物。$10,000 − $4,000 = $6,000。毛利率 = $6,000 ÷ $10,000 = 60%。每 $1 銷售額扣直接成本後餘 $0.60，用於支付其他開支與利潤。',
    'Step 3 | Subtract operating expenses of $4,000 → operating income $2,000': '第 3 步 | 減去 $4,000 營運開支 → 經營溢利 $2,000',
    "Operating expenses may include rent, administration, marketing, utilities and software. $6,000 − $4,000 = $2,000, a 20% operating margin. This shows profit after direct and operating costs. Real companies' classifications vary by industry and accounting policy.": '營運開支可能包括租金、行政、市場推廣、公用事業與軟件。$6,000 − $4,000 = $2,000，經營邊際利潤率 20%。這顯示扣除直接與營運成本後的利潤。真實公司的分類會因行業與會計政策而異。',
    'Step 4 | Subtract interest and taxes of $500 → net income $1,500': '第 4 步 | 減去 $500 利息與稅項 → 淨利潤 $1,500',
    'Interest, income tax and related items total $500 here. Net income = $2,000 − $500 = $1,500. Net margin = $1,500 ÷ $10,000 = 15%: $0.15 of accounting profit per $1 of sales. Cash received can differ.': '本例利息、所得稅及相關項目合共 $500。淨利潤 = $2,000 − $500 = $1,500。淨利潤率 = $1,500 ÷ $10,000 = 15%：每 $1 銷售額有 $0.15 會計利潤。實際收到的現金可以不同。',
    'Results: gross profit $6,000 (60% gross margin); operating income $2,000 (20% operating margin); net income $1,500 (15% net margin). Each margin represents a different stage of cost deductions.': '結果：毛利 $6,000（毛利率 60%）；經營溢利 $2,000（經營邊際利潤率 20%）；淨利潤 $1,500（淨利潤率 15%）。每個邊際利潤率代表不同階段的成本扣除。',
    'What should you ask next?': '你接下來應該問甚麼？',
    'Connect the three statements': '把三張報表連起來',
    'Company performance': '公司表現',
    'Revenue, profit, cash flow and guidance change expectations about the business. Results relative to earlier expectations also matter.': '收入、利潤、現金流與指引會改變市場對業務的預期。結果相對先前預期同樣重要。',
    'Economic conditions': '經濟環境',
    'Interest rates and inflation': '利率與通脹',
    'Rates affect borrowing costs, the appeal of bonds and valuations of future cash flows. Companies respond differently.': '利率影響借貸成本、債券吸引力及未來現金流的估值。不同公司反應各異。',
    'Market expectations': '市場預期',
    'Prices can already reflect expectations. Earnings may grow and the price still fall if results disappoint.': '價格可能已反映預期。盈利增長而股價下跌，可以是因為結果令人失望。',
    'Industry factors': '行業因素',
    'Industry and competition': '行業與競爭',
    "Products, competitors, supply chains, policy and technology can change an industry's outlook, with different effects on each company.": '產品、競爭對手、供應鏈、政策與技術可改變行業前景，對每間公司的影響各異。',
    'Trading conditions': '交易環境',
    'Supply, demand and liquidity': '供求與流動性',
    'Buy/sell orders and available trading quantities affect short-term moves. High volume alone does not set direction.': '買賣盤與可成交數量影響短線走勢。成交量大本身不決定方向。',
    'Unexpected events and sentiment': '突發事件與市場情緒',
    'Geopolitics, regulation, surprise news and changes in risk appetite can move prices quickly. Context helps explain the reaction.': '地緣政治、監管、突發消息與風險偏好變化可令價格快速移動。背景有助解釋反應。',
    'This is a fictional teaching scenario. Read it, then compare your reasoning with the note below.': '這是一個虛構的教學情境。先閱讀，再把你的推理與下方說明比較。',
    'A technology company reports quarterly profit growth of 20%. Analysts had expected 30%, and the company lowers next quarter’s sales guidance.': '一家科技公司公布季度利潤增長20%。分析師原本預期30%，而公司下調下一季的銷售指引。',
    '<div class="warning-callout">Build a useful habit: describe what the data shows, then seek evidence for an explanation. One event happening before another does not prove it caused it.</div>': '<div class="warning-callout">建立一個有用的習慣：先描述數據顯示甚麼，再尋找解釋的證據。一件事發生在另一件事之前，並不證明前者導致後者。</div>',
    'Many securities can fall together in a market decline, even if an individual company has changed little.': '即使個別公司變化不大，許多證券也可以在市況下跌時一同下挫。',
    'Company and industry risk': '公司與行業風險',
    'Product failures, competition, lawsuits, management problems or industry pressures can affect one company or a whole sector.': '產品失敗、競爭、訴訟、管理問題或行業壓力，可影響一間公司或整個行業。',
    'There may be too few willing counterparties, leading to wider spreads or worse execution prices.': '自願交易的對手可能太少，導致差價擴闊或成交價更差。',
    'Currency, inflation and interest-rate risk': '貨幣、通脹與利率風險',
    "If an asset's currency differs from your spending currency, exchange rates affect your return. Inflation and rates also affect purchasing power and valuations.": '若資產的貨幣與你的消費貨幣不同，匯率會影響回報。通脹與利率亦影響購買力與估值。',
    'Concentration and correlation': '集中度與相關性',
    'Diversification depends on industries, risk sources, correlation and overlapping holdings, as well as the number of symbols.': '分散效果取決於行業、風險來源、相關性及持倉重疊，而不只是代號數目。',
    'Behavioral and operational risk': '行為與操作風險',
    'Chasing rises, panic selling, fear of missing out, overtrading, ignoring fees, doubling down and order mistakes can hurt results.': '追漲、恐慌拋售、害怕錯過、過度交易、忽略收費、加碼攤平與落盤錯誤，都會損害結果。',
    'Portfolio Review | Where the $800,000 Ended Up': '組合回顧 | 80萬美元的結局',
    'PORTFOLIO · VIRTUAL CAPITAL': '投資組合 · 虛擬資金',
    'Eight lessons, eight dated decisions from real market history, each risking the same $100,000. Nothing here is real money — it is a way to feel what a fixed stake and a missed expectation actually cost.': '八節課，八個取自真實市場歷史的定日決定，每個都投入同樣的10萬美元。這裡沒有真實金錢 —— 而是讓你感受固定倉位與錯失預期實際的代價。',
    'You buy one common share in the secondary market. What does that represent?': '你在二手市場買入一股普通股。這代表甚麼？',
    'A loan to the company with a maturity date and required principal repayment.': '向公司提供的貸款，有到期日並須償還本金。',
    'Direct ownership of a separately allocated portion of every company asset.': '直接擁有每項公司資產中獨立分配的一部分。',
    'A small equity stake in the company, without a promise of fixed principal repayment or interest.': '公司的一小部分股權，沒有固定本金償還或利息的承諾。',
    'Only an index-tracking unit, with no security ownership rights.': '只是追蹤指數的單位，並不附有證券擁有權。',
    'Which description of an index and an ETF is most accurate?': '以下哪一項對指數與 ETF 的描述最準確？',
    'An index is usually a measurement framework; an ETF is an exchange-traded fund that may track it.': '指數通常是量度框架；ETF 是交易所買賣基金，可以追蹤該指數。',
    'Both are fund shares; only their trading hours differ.': '兩者都是基金單位，只是交易時段不同。',
    'An ETF price must equal its index level, so tracking error is impossible.': 'ETF 價格必須等於指數水平，因此不可能出現追蹤誤差。',
    'An ETF removes market risk because it holds multiple securities.': 'ETF 因持有多項證券而消除市場風險。',
    'Company A has 6 billion shares at $18; B has 1 billion shares at $120. Which has the higher market capitalization?': '公司 A 有60億股，股價 $18；公司 B 有10億股，股價 $120。哪間市值較高？',
    'A is higher because it has more shares; price does not matter.': 'A 較高，因為股份數目較多；股價不重要。',
    "B must be vastly larger because its share price is about 6.7 times A's.": 'B 必然大得多，因為其股價約為 A 的 6.7 倍。',
    'You cannot calculate it without annual revenue.': '沒有年度收入便無法計算。',
    'A is worth $108 billion and B $120 billion, so B is higher.': 'A 市值 1,080 億美元，B 為 1,200 億美元，所以 B 較高。',
    'A daily candle has Open=50, High=54, Low=47, Close=48 and volume of 8 million shares. Which statement fits?': '某日陰陽燭：開市 50、最高 54、最低 47、收市 48，成交量800萬股。以下哪項描述正確？',
    'Because the close is below the open, the low must be $48.': '因為收市低於開市，最低價必然是 $48。',
    'The close is below the open; the range is $7; volume measures shares traded that day.': '收市低於開市；全日區間為 $7；成交量代表當日成交的股數。',
    'Volume means exactly $8 million changed hands.': '成交量代表剛好有800萬美元轉手。',
    'All 8 million shares traded at the $48 close.': '800萬股全部以 $48 收市價成交。',
    'A stock falls 2% on about twice its 20-day average volume. What can you reliably conclude?': '一隻股票在約為20日平均成交量兩倍的情況下下跌2%。你可以可靠地得出甚麼結論？',
    "Trading is more active and the day's price is weaker, but these facts alone do not establish the cause or next day's direction.": '交投較活躍而當日價格較弱，但單憑這些事實不能確定原因或翌日方向。',
    'Institutions are proven to be selling, so the decline must continue.': '已證實是機構在沽售，所以跌勢必然持續。',
    'The company must have reported disappointing profit that day.': '公司當日必然公布了令人失望的利潤。',
    'Double volume confirms a downtrend without earlier context.': '成交量倍增即可確認下跌趨勢，無需之前背景。',
    'A small body with a long lower wick appears after a decline, then a similar shape appears after a rise. Which reading fits?': '跌勢之後出現小實體長下影，其後在升勢之後再出現類似形態。哪個解讀合適？',
    'Both are Hammers regardless of the earlier trend.': '兩者都是錘子線，與之前的趨勢無關。',
    'Both prove buyers are in control and price will rise.': '兩者都證明買方控制大局，價格將會上升。',
    'The first may be a Hammer and the second a Hanging Man. Shape alone does not settle the outcome.': '第一個可能是錘子線，第二個是吊頸線。單憑形狀不能決定結果。',
    'The name depends only on whether volume is above average.': '名稱只取決於成交量是否高於平均。',
    'A Bullish Engulfing appears after a decline near an earlier support area. How can you use it carefully?': '在先前支持區附近、跌勢之後出現「看漲吞噬」。你可以怎樣謹慎運用？',
    'The bottom is proven, so position size and risk controls do not matter.': '底部已被證實，所以倉位大小與風險控制都不重要。',
    'Treat it as a possible recovery clue and check trend, later confirmation, volume and risk.': '視之為可能復甦的線索，並檢查趨勢、之後的確認、成交量與風險。',
    'Any second green candle qualifies without comparing bodies.': '任何第二根綠色燭都符合，無需比較實體。',
    'The pattern exists only when volume exactly doubles.': '只有成交量剛好倍增時，形態才成立。',
    'For the same length, how does EMA mainly differ from SMA?': '同樣長度下，EMA 與 SMA 主要分別在哪？',
    'EMA uses only volume.': 'EMA 只使用成交量。',
    'EMA removes all lag and knows future prices.': 'EMA 消除所有滯後，並知道未來價格。',
    'Only the chart color differs; their calculations are identical.': '只是圖表顏色不同，計算完全相同。',
    'EMA gives recent prices greater weight, usually reacting faster but potentially adding short-term noise.': 'EMA 給予近期價格較大權重，通常反應較快，但可能增加短線雜訊。',
    'RSI exceeds 70 and Stochastic exceeds 80. Which interpretation is reasonable?': 'RSI 高於70 且隨機指數高於80。哪個解讀合理？',
    'The next day must fall because both thresholds were crossed.': '因為兩個門檻都被突破，翌日必然下跌。',
    'The company P/E exceeds industry values by 70% and 80%.': '公司的市盈率高於行業值 70% 與 80%。',
    'Both use price data and overlap. Recent momentum or range position is high, but an immediate reversal is not guaranteed.': '兩者都用價格數據且互相重疊。近期動能或區間位置偏高，但不保證立即反轉。',
    'Stochastic uses only volume and RSI only volatility, so they are independent.': '隨機指數只用成交量，RSI 只用波幅，所以兩者獨立。',
    'Bollinger Bands narrow, then price breaks above the upper band. Which statement is accurate?': '保力加通道收窄，其後價格升穿上軌。哪項描述正確？',
    'Narrow bands describe earlier low volatility. A breakout is a clue whose direction and persistence need later evidence.': '通道收窄描述先前的低波幅。突破是一個線索，其方向與持續性需要之後的證據。',
    'Volatility must keep expanding upward.': '波幅必然持續向上擴張。',
    'This guarantees mean reversion and an immediate sale.': '這保證均值回歸，應立即沽出。',
    'The upper band is a guaranteed maximum fair price.': '上軌是保證的最高合理價。',
    'ADX is 32 and −DI exceeds +DI. What does this suggest?': 'ADX 為32，且 −DI 高於 +DI。這暗示甚麼？',
    'Price must rise 32%.': '價格必然上升32%。',
    'Direction must be up because ADX rises only with rising prices.': '方向必然向上，因為 ADX 只在價格上升時上升。',
    'Volume can be ignored because ADX counts buyers and sellers.': '可以忽略成交量，因為 ADX 計算買賣雙方。',
    'Trend strength may be more pronounced, with −DI giving a downward directional clue. Neither guarantees what comes next.': '趨勢強度可能較明顯，−DI 提供向下方向的線索。兩者都不保證之後會怎樣。',
    'You prioritize a prompt purchase over fixing a maximum buy price. Which order fits that aim?': '你重視即時買入多於鎖定最高買價。哪種盤型符合這個目標？',
    'Buy limit order: guarantees immediate execution at the ask.': '買入限價盤：保證以賣價即時成交。',
    'Market order: seeks prompt execution, with a fill that may differ from the displayed quote.': '市價盤：追求即時成交，成交價可能與顯示報價不同。',
    'Stop order: guarantees both execution and price.': '止損盤：同時保證成交與價格。',
    'A buy limit order automatically becomes a market order whenever price exceeds the limit.': '買入限價盤在價格高於限價時，會自動變成市價盤。',
    'The best ask is $101.20 and best bid $101.05. You submit a buy limit at $100.80. What is generally likely?': '最佳賣價 $101.20，最佳買價 $101.05。你以 $100.80 掛買入限價盤。一般會怎樣？',
    'A last trade at $100.80 guarantees an immediate full fill even with a higher ask.': '最後成交價 $100.80 即可保證即使賣價更高也立即全部成交。',
    'It fills at $101.20 because a limit does not restrict the price.': '會以 $101.20 成交，因為限價並不限制價格。',
    'It remains unfilled for now; a seller at an acceptable price and suitable market conditions are needed.': '目前仍未成交；需要有願意以可接受價格沽出的賣方及合適市況。',
    'It controls price, but the broker automatically raises the limit to the current ask.': '它控制價格，但經紀會自動把限價提高至現時賣價。',
    'The best bid is $49.95 and best ask $50.10. Which statement is accurate?': '最佳買價 $49.95，最佳賣價 $50.10。哪項描述正確？',
    "The $0.15 spread is also the day's entire high-low range.": '$0.15 的差價也就是當日整個高低區間。',
    'The spread is $0.15, a trading-cost and liquidity clue that does not predict direction.': '差價為 $0.15，是交易成本與流動性的線索，並不預測方向。',
    "The spread is $50.10; the bid is yesterday's closing price.": '差價是 $50.10；買價是昨日收市價。',
    'A narrower spread guarantees lower market risk and higher future returns.': '差價收窄保證市場風險較低、未來回報較高。',
    'Where would you first find annual revenue/expenses, December 31 assets/liabilities, and annual cash inflows/outflows, respectively?': '年度收入／開支、12月31日的資產／負債，以及年度現金流入／流出，分別最先在哪裡找到？',
    'Income statement; Balance sheet; Cash flow statement.': '損益表；資產負債表；現金流量表。',
    'Cash flow statement; Income statement; Balance sheet.': '現金流量表；損益表；資產負債表。',
    'Balance sheet; Cash flow statement; Income statement.': '資產負債表；現金流量表；損益表。',
    'All three are found only on the Income statement.': '三者都只在損益表找到。',
    'Revenue rises 25% and profit rises, but operating cash flow turns negative while receivables and inventory grow. What should you check?': '收入升25%而利潤上升，但經營現金流轉負，同時應收帳款與存貨增加。你應該檢查甚麼？',
    'Ignore cash flow because profit and cash are identical.': '忽略現金流，因為利潤與現金相同。',
    'Assume revenue is fake because every increase in receivables means nonpayment.': '假設收入造假，因為應收帳款增加就代表收不到錢。',
    "The day's stock price alone establishes revenue quality.": '單憑當日股價即可確定收入質素。',
    'Cash flow, receivables, inventory, revenue recognition and notes to investigate cash conversion and working capital.': '檢查現金流、應收帳款、存貨、收入確認與附註，以了解現金轉換與營運資金。',
    "A stock is $40 and last year's EPS is $2. What is its simple trailing P/E?": '股價 $40，去年每股盈利 $2。簡易往績市盈率是多少？',
    '0.05×: EPS divided by price is P/E.': '0.05×：每股盈利除以股價即市盈率。',
    '20×: price relative to EPS, without proving the stock cheap or expensive.': '20×：價格相對每股盈利，但不證明股票便宜或昂貴。',
    '20×: investors are guaranteed to recover their cost in exactly 20 years.': '20×：投資者保證在剛好20年內收回成本。',
    '20×: this number alone proves it is cheaper than peers.': '20×：單憑這個數字即可證明它比同業便宜。',
    'A company reports 40% revenue growth but its stock falls. Which explanation fits?': '一家公司公布收入增長40%，但股價下跌。哪個解釋合適？',
    'Positive revenue growth proves a falling stock price is wrong.': '正收入增長證明股價下跌是錯的。',
    'The revenue number must be false.': '收入數字必然是假的。',
    'Investors compare results with expectations, guidance, margins, risk and market conditions. Positive growth alone does not guarantee a price rise.': '投資者把結果與預期、指引、邊際利潤、風險及市況比較。單憑正增長不保證股價上升。',
    'Earnings cannot affect short-term expectations or prices.': '盈利不能影響短期預期或價格。',
    'Investor protection': '投資者保障',
    'What does historical volatility best describe?': '歷史波幅最能描述甚麼？',
    'Past variability of returns, rather than a future loss limit or probability of rising.': '過往回報的波動程度，而不是未來的虧損上限或上升機率。',
    'An exact future price forecast that improves with higher volatility.': '一個隨波幅上升而更準確的未來價格預測。',
    'A maximum loss that can never be exceeded.': '永遠不可能超出的最大虧損。',
    'The short-term debt proportion on a Balance sheet.': '資產負債表上的短期債務比例。',
    'An asset falls from a peak of 100 to 72, then recovers to 90. What was its maximum drawdown?': '某資產由高位100跌至72，其後回升至90。最大回撤是多少？',
    '10%: only the final value of 90 matters.': '10%：只有最終值90才重要。',
    '72%: the low is 72% of the peak.': '72%：低位是高位值的72%。',
    "It cannot be calculated without the year's final close.": '沒有年度最終收市價便無法計算。',
    '28%: the fall from 100 to 72. The recovery does not erase the earlier drawdown.': '28%：由100跌至72的跌幅。回升不能抹去先前的回撤。',
    'A portfolio holds AAPL, MSFT, NVDA and Nasdaq-100 ETF QQQ. Which diversification statement makes sense?': '組合持有 AAPL、MSFT、NVDA 及納指100 ETF QQQ。哪項分散風險的說法合理？',
    'Four symbols mean four independent risks and complete diversification.': '四個代號代表四種獨立風險，已完全分散。',
    'Four symbols can still share large technology-stock risks and overlapping holdings. Check weights, sectors and overlap.': '四個代號仍可能共享大型科技股風險及持倉重疊。要檢查權重、行業與重疊程度。',
    'Weights at or below 25% eliminate the need to consider correlation.': '權重等於或低於25% 便無需考慮相關性。',
    'An ETF prevents technology-sector or market declines from affecting the portfolio.': 'ETF 可防止科技行業或大市下跌影響組合。',
    'You need tuition money next month and have no alternative funds. What is the key problem with putting it into a volatile single stock?': '你下個月要交學費，且沒有其他資金。把錢投入波動的單一股票，關鍵問題是甚麼？',
    "Choosing last year's top performer makes the deadline irrelevant.": '選擇去年的表現冠軍，可令期限變得無關。',
    'Splitting purchases removes short-term loss risk.': '分開多次買入可消除短線虧損風險。',
    'Stocks are tradable, so market price and liquidity cannot affect the payment date.': '股票可交易，所以市價與流動性不會影響付款日期。',
    'There may be too little time to recover from a decline, forcing a sale at a poor time.': '可能沒有足夠時間從跌勢中恢復，被迫在不理想的時機沽出。',
    'A social-media group promises stable high monthly returns, a deadline today and payment to a personal account. What is the safest first step?': '社交媒體群組承諾穩定高月回報、今日截止，並要求轉帳至個人帳戶。最安全的第一步是甚麼？',
    'Pause the transfer and independently verify the people, organization, platform and sources.': '暫停轉帳，獨立核實相關人士、機構、平台與資料來源。',
    'Send a small amount; a small transfer proves legitimacy.': '先轉一小筆；小額轉帳可證明其合法性。',
    'Trust a profit screenshot with a plausible balance.': '相信一張結餘合理的利潤截圖。',
    'Transfer before the deadline and research afterward.': '趕在截止前轉帳，之後再查證。',
    'Which description of SEC EDGAR is correct?': '以下哪項對 SEC EDGAR 的描述正確？',
    'A searchable company is guaranteed free of fraud or bankruptcy.': '可搜尋的公司保證沒有欺詐或破產。',
    'EDGAR contains only social-media articles.': 'EDGAR 只收錄社交媒體文章。',
    'An official source of public company filings; a filing does not mean SEC endorsement or a safety guarantee.': '上市公司申報文件的官方來源；有申報不等於 SEC 認可或安全保證。',
    'A press release removes any need to read filings or notes.': '新聞稿可免除閱讀申報文件與附註的需要。',
})

# Pattern library, indicator cards and indicator lesson bodies.
ZH.update({
    'SMA | The direction of average prices': 'SMA | 平均價的方向',
    'EMA | More weight on recent prices': 'EMA | 近期價格權重較高',
    'Bollinger Bands | Price position and volatility': '保力加通道 | 價格位置與波幅',
    'RSI | Relative Strength Index: recent momentum': 'RSI | 相對強弱指數：近期動能',
    'MACD | Moving Average Convergence Divergence': 'MACD | 移動平均匯聚背馳',
    'Stochastic | Where the close sits in the recent range': '隨機指數 | 收市價在近期區間的位置',
    'ADX | Trend strength; +DI / −DI give direction context': 'ADX | 趨勢強度；+DI / −DI 提供方向背景',
    'OBV | Is cumulative volume moving with price?': 'OBV | 累積成交量是否與價格同步？',
    'Support and resistance | Areas where prices have reacted': '支持與阻力 | 價格曾作出反應的區域',
    'Fibonacci Retracement | Divide a price move into reference levels': '斐波那契回調 | 把一段走勢劃分為參考水平',
    'VWAP | Volume Weighted Average Price': 'VWAP | 成交量加權平均價',
    'Ichimoku Cloud | Conversion Line, Base Line and the cloud': '一目均衡表 | 轉換線、基準線與雲',
    'A long body closes well below the open; wicks are relatively short.': '長陰燭：收市明顯低於開市，影線相對較短。',
    '- Close is well below open. - The body is long relative to recent bars. - This describes a fall that already happened, not the next candle.': '- 收市明顯低於開市。 - 相對近期陰陽燭，實體較長。 - 這描述的是已發生的下跌，不是下一根燭。',
    'A substantial open-to-close fall suggests sellers were stronger during the bar.': '開市至收市大幅下跌，代表這段時間內賣方較強。',
    'Check key-level breaks, unusual volume, earnings or economic events and subsequent prices.': '查看關鍵水平有否跌破、異常成交量、業績或經濟事件，以及之後的價格。',
    'Open is near the low and close near the high, with a long body and almost no wicks.': '開市接近低位，收市接近高位，實體長而幾乎沒有影線。',
    "- Open is near the bar's low. - Close is near its high. - Small data differences mean exact equality is not required for this lesson.": '- 開市接近該燭低位。 - 收市接近其高位。 - 數據小差異下，本課不要求完全相等。',
    'Buyers maintained relatively strong pressure during the bar.': '買方在這根燭內維持相對強勢。',
    'Check the breakout location, subsequent support of the range, volume and market context.': '檢查突破位置、之後能否守住區間、成交量及大市背景。',
    'Open is near the high and close near the low, with a long body and almost no wicks.': '開市接近高位，收市接近低位，實體長而幾乎沒有影線。',
    '- Open is near the high. - Close is near the low. - Price generally moved downward across the bar.': '- 開市接近高位。 - 收市接近低位。 - 價格整體向下貫穿該燭。',
    'Sellers maintained relatively strong pressure during the bar.': '賣方在這根燭內維持相對強勢。',
    'Combine trend, levels, volume and later closes rather than relying on one body.': '結合趨勢、水平、成交量與之後的收市價，不要單靠一根實體。',
    'Open and close are very close, making a tiny body. Wicks may be long or short.': '開市與收市非常接近，形成極小實體。影線可長可短。',
    '- Open and close need not be identical. - Compare with recent body sizes. - Wick lengths distinguish Doji variations.': '- 開市與收市不需完全相同。 - 與近期實體大小比較。 - 影線長短可區分不同十字星變體。',
    'Prices moved during the bar but finished near the open, often interpreted as indecision or temporary balance.': '燭內價格有波動，但最終收於開市附近，常被視為猶豫或暫時平衡。',
    'Check the direction of later bars, volume and key levels.': '查看之後幾根燭的方向、成交量與關鍵水平。',
    'Open and close are close together, with long upper and lower wicks.': '開市與收市接近，上下影線皆長。',
    '- Tiny body. - High and low are far from the body. - Large movement in both directions ended near the open.': '- 極小實體。 - 最高與最低遠離實體。 - 兩個方向都曾大幅波動，最終收於開市附近。',
    'Both buying and selling pressure moved prices substantially, but the close returned near the open.': '買賣雙方都曾大幅推動價格，但收市回到開市附近。',
    'Wait for subsequent direction and a sustained range break; wick direction alone is insufficient.': '等待之後的方向及持續的區間突破；單憑影線方向並不足夠。',
    'Open and close are near the high, with a long lower wick and little upper wick.': '開市與收市接近高位，下影線長、上影線短。',
    '- Price fell substantially during the bar. - It recovered near the opening/high area. - The shape resembles a T; proportions and naming conventions vary.': '- 燭內價格大幅下跌。 - 其後回升至開市／高位附近。 - 形狀像 T；比例與命名慣例各異。',
    'Selling pushed price down, but buying brought it back near the open.': '賣壓把價格推低，但買盤把它帶回開市附近。',
    'Watch for stronger later closes, a defended low, volume and market context.': '留意之後較強的收市、守住的低位、成交量與大市背景。',
    'Open and close are near the low, with a long upper wick and little lower wick.': '開市與收市接近低位，上影線長、下影線短。',
    '- Price rose substantially during the bar. - It fell back near the opening/low area. - The long wick points in the opposite direction from a Dragonfly Doji.': '- 燭內價格大幅上升。 - 其後回落至開市／低位附近。 - 長影線方向與蜻蜓十字相反。',
    'Buying failed to sustain the higher prices and selling pushed them back before the close.': '買方未能維持高位，收市前賣壓把價格推回。',
    'Check later weakness, a break below the pattern low, volume and market context.': '檢查之後的弱勢、有否跌破形態低位、成交量與大市背景。',
    'A small body with noticeable upper and lower wicks; little net open-to-close change.': '小實體，上下影線明顯；開市至收市淨變動不大。',
    '- Small body. - Wicks show movement in both directions. - Unlike a Doji, it usually has a visible small body.': '- 小實體。 - 影線顯示兩個方向都有波動。 - 與十字星不同，通常有可見的小實體。',
    'Both sides moved prices, but the closing price remained near the opening price.': '雙方都曾推動價格，但收市價仍接近開市價。',
    'Look for later direction, volatility context and relevant levels.': '留意之後的方向、波幅背景與相關水平。',
    'A small body near the top of the range, a long lower wick and a short upper wick.': '實體細小且位於區間頂部，下影線長、上影線短。',
    '- A common guide is a lower wick around twice the body, but definitions vary. - The body may be bullish or bearish. - First check for a preceding downtrend.': '- 常見指引是下影線約為實體兩倍，但定義各異。 - 實體可以是陽或陰。 - 先確認之前有下跌趨勢。',
    'A recovery from lower prices suggests buying interest; traditionally a possible strengthening clue after a decline.': '由低位回升，顯示買盤興趣；傳統上在跌勢後可能是轉強線索。',
    'Later strength or a close above the Hammer high may add evidence; confirmation rules vary.': '之後轉強或收市升穿錘子線高位可增加證據；確認規則各異。',
    'Similar to a Hammer: a small upper body, long lower wick and short upper wick.': '與錘子線相似：實體細小靠上，下影線長、上影線短。',
    '- Similar geometry to a Hammer. - A preceding uptrend distinguishes it. - Body colour alone is insufficient.': '- 幾何形狀與錘子線相似。 - 之前有上升趨勢才可區分。 - 單憑實體顏色不足夠。',
    'A substantial dip during an uptrend, despite recovery, may indicate more active selling.': '升勢中大幅回落，即使之後回升，也可能顯示沽壓較活躍。',
    'Watch for later weakness, such as a close below its body or low; rules vary.': '留意之後的弱勢，例如收市低於其實體或低位；規則各異。',
    'A small body near the lower end, a long upper wick and a short lower wick. Proportions are descriptive guides, not universal thresholds.': '實體細小靠下，上影線長、下影線短。比例只是描述性指引，並非通用門檻。',
    '- Small body near the bottom of the range. - Long upper wick shows an upward attempt that was not held into the close. - Similar to a Shooting Star; prior trend distinguishes them.': '- 實體細小且位於區間底部。 - 長上影線顯示曾向上嘗試但收市未能守住。 - 與流星相似；之前趨勢可區分。',
    'Buyers attempted a rally but did not maintain the high close, so later confirmation matters.': '買方曾嘗試拉升，但未能維持高位收市，所以之後的確認更重要。',
    'Check for a stronger bullish bar or a break above the pattern high; otherwise it may be a brief bounce.': '檢查是否出現較強的陽燭或升穿形態高位；否則可能只是短暫反彈。',
    'A small body near the low, a long upper wick and a short lower wick. Proportions vary with definitions and volatility.': '實體細小靠低，上影線長、下影線短。比例隨定義與波幅而異。',
    '- Price tested a noticeably higher level but retreated. - Usually requires a prior uptrend. - Prior trend distinguishes it from an Inverted Hammer.': '- 價格曾測試明顯更高的水平但回落。 - 通常需要先有上升趨勢。 - 之前趨勢可與倒轉錘子線區分。',
    'Failure to maintain higher prices may indicate weaker buying momentum or selling pressure above.': '未能維持高位，可能顯示買方動能轉弱或高位有沽壓。',
    'Check later weakness, support breaks and volume. Without confirmation it remains a clue.': '檢查之後的弱勢、支持位跌破與成交量。未經確認，仍只是一個線索。',
    'A bearish body is followed by a larger bullish body that covers the first body.': '陰燭之後出現較大的陽燭，覆蓋前一根實體。',
    '- First body is usually bearish; second bullish. - Compare bodies; engulfing every wick is not always required. - Classical definitions can impose stricter gap conditions.': '- 第一根多為陰燭，第二根為陽燭。 - 比較實體；不一定需要吞噬所有影線。 - 傳統定義可能要求更嚴格的跳空條件。',
    "The second close recovers above the first body's upper edge, suggesting a possible change in pressure.": '第二根收市回升至第一根實體上緣之上，顯示壓力可能改變。',
    'Check later strength, support location and changes in volume.': '檢查之後的強勢、支持位位置與成交量變化。',
    'A bullish body is followed by a larger bearish body that covers it.': '陽燭之後出現較大的陰燭，覆蓋前者。',
    '- First body is usually bullish; second larger and bearish. - Focus on bodies; exact boundaries vary between definitions.': '- 第一根多為陽燭；第二根較大且為陰燭。 - 重點在實體；精確邊界因定義而異。',
    "The second bar's selling covers the earlier body and may suggest weakening prices.": '第二根的沽壓覆蓋先前實體，可能顯示價格轉弱。',
    'Check later breaks below the pattern low or support, and whether new information emerged.': '檢查之後有否跌破形態低位或支持位，以及是否有新資訊出現。',
    "A long bearish candle is followed by a lower open and recovery above the first body's midpoint.": '長陰燭之後，翌日開市更低，並回升至第一根實體中點之上。',
    "- The second bar recovers substantially. - Classical definitions often require a lower open or downward gap. - Its close exceeds the first body's midpoint, usually without exceeding the first open.": '- 第二根大幅回升。 - 傳統定義常要求較低開市或向下跳空。 - 其收市高於第一根實體中點，通常不高於第一根開市。',
    'After a decline, recovery into the bearish body may suggest easing selling pressure.': '跌勢之後回升進入陰燭實體，可能顯示沽壓減弱。',
    'Check continued recovery, volume and support context.': '檢查復甦能否持續、成交量與支持位背景。',
    "A long bullish candle is followed by a higher open and a close below the first body's midpoint.": '長陽燭之後，翌日開市更高，收市低於第一根實體中點。',
    "- Second candle is usually bearish. - A higher open and close below the prior body's midpoint are common requirements. - One bearish candle alone is insufficient.": '- 第二根多為陰燭。 - 較高開市且收市低於先前實體中點是常見要求。 - 單一根陰燭並不足夠。',
    'The second bar loses its higher-open advantage and closes deep inside the previous bullish body.': '第二根失去較高開市的優勢，並深入先前陽燭實體收市。',
    'Check later weakness or a break below the pattern low, alongside new information.': '檢查之後的弱勢或跌破形態低位，並留意新資訊。',
    'A large body is followed by a smaller body fully inside it.': '大實體之後出現完全包含於其內的小實體。',
    '- Second body is clearly smaller. - Usually follows a decline; its colour and naming details vary by definition.': '- 第二根實體明顯較小。 - 通常在跌勢之後出現；其顏色與命名細節因定義而異。',
    'After strong selling, a smaller body may show a temporary easing of pressure, not confirmed direction.': '強勁沽售後，較小實體可能顯示壓力暫時緩和，但不代表方向已確認。',
    'A later break above the Harami high can add evidence; otherwise it may only be a pause.': '之後升穿內困形態高位可增加證據；否則可能只是暫停。',
    'A large body is followed by a smaller body inside its range.': '大實體之後出現位於其區間內的小實體。',
    '- Second body is smaller and contained. - Traditional interpretation requires a prior uptrend.': '- 第二根實體較小且被包含。 - 傳統解讀需要先有上升趨勢。',
    'Smaller price movement after a bullish body may suggest temporarily weaker upward momentum.': '陽燭之後波幅收窄，可能顯示向上動能暫時減弱。',
    "Check later weakness, the second candle's low and important support.": '檢查之後的弱勢、第二根燭的低位與重要支持位。',
    'Two adjacent candles have roughly matching lows, followed by a recovery in the second bar.': '兩根相鄰燭的低位大致相同，第二根其後回升。',
    '- Similar lows show reactions near the same price. - There is no universal tolerance for a matching low.': '- 相近低位顯示在同一價格附近有反應。 - 相近低位沒有通用容差。',
    'Two tests without a clear break below may suggest a support area.': '兩次測試都未明確跌破，可能顯示支持區。',
    'Check later strength and older reactions near the same level.': '檢查之後的強勢，以及該水平附近的較早反應。',
    'Two adjacent candles have roughly matching highs, followed by a retreat in the second bar.': '兩根相鄰燭的高位大致相同，第二根其後回落。',
    '- Similar highs. - Weaker second-bar action. - Whether resistance is meaningful matters more than perfect geometry.': '- 高位相近。 - 第二根走勢較弱。 - 阻力是否有意義，比幾何完美更重要。',
    'Two failed tests of a high may suggest resistance or selling pressure.': '兩次測試高位都失敗，可能顯示阻力或沽壓。',
    'Check later declines and repeated historical reactions near that high.': '檢查之後的下跌，以及該高位附近的歷史重複反應。',
    "The second bar's high is lower and its low is higher than the first bar's.": '第二根的高位較低、低位較高。',
    '- Compare the full high/low range, not just bodies. - The second bar is completely inside the first.': '- 比較完整高低區間，不限於實體。 - 第二根完全位於第一根之內。',
    'A smaller range can describe a pause or volatility contraction; breakout direction is not known beforehand.': '區間收窄可描述暫停或波幅收縮；突破方向事前未知。',
    'Wait for a break above or below the range and check whether it continues.': '等待向上或向下突破，並檢查是否延續。',
    'A strong bearish candle, a small/indecisive candle, then a strong bullish candle recovering deeply into the first body.': '強陰燭、小燭／猶豫燭，然後強陽燭深入第一根實體回升。',
    "- Selling pressure → pause → recovery. - Classical definitions consider gaps around the middle body; these may not occur in every market. - The strength of the third bar's recovery matters.": '- 沽壓 → 暫停 → 回升。 - 傳統定義考慮中間燭兩側的跳空；並非每個市場都會出現。 - 第三根回升力度很重要。',
    'Traditionally a possible weakening of downward momentum and the start of recovery.': '傳統上可能代表下跌動能減弱、開始復甦。',
    "Check whether the third close passes the first body's midpoint and whether strength continues.": '檢查第三根收市是否越過第一根實體中點，以及強勢能否延續。',
    'A strong bullish candle, a small/indecisive candle, then a strong bearish candle closing deeply inside the first body.': '強陽燭、小燭／猶豫燭，然後強陰燭深入第一根實體收市。',
    "- Rally → pause → selling pressure. - Classical definitions consider gaps and the third bar's decline; requirements vary.": '- 升勢 → 暫停 → 沽壓。 - 傳統定義考慮跳空與第三根下跌；要求各異。',
    'Traditionally a possible weakening of upward momentum and the beginning of a retreat.': '傳統上可能代表上升動能減弱、開始回落。',
    "Check whether the third close falls below the first body's midpoint and whether weakness continues.": '檢查第三根收市是否跌穿第一根實體中點，以及弱勢能否延續。',
    'A Morning Star whose middle candle is a Doji with open and close very close.': '晨星的中間燭是開市與收市非常接近的十字星。',
    '- Clear selling pressure first. - A middle Doji. - A clearly stronger third-bar recovery.': '- 先有明確沽壓。 - 中間為十字星。 - 第三根回升明顯較強。',
    'The Doji emphasises a pause visually, without automatically making reversal more reliable.': '十字星在視覺上強調暫停，但不會自動令反轉更可靠。',
    'A strong third close and subsequent action provide more evidence than the Doji alone.': '強勁的第三根收市及之後走勢，比單靠十字星提供更多證據。',
    'An Evening Star with a Doji as its middle candle.': '黃昏星的中間燭為十字星。',
    '- Clear first-bar rally. - Middle Doji. - Stronger third-bar retreat.': '- 第一根明確上升。 - 中間十字星。 - 第三根回落較強。',
    'Traditionally interpreted as a pause in upward momentum followed by selling pressure.': '傳統上解讀為上升動能暫停，其後出現沽壓。',
    'Check the third close and whether later prices remain weak.': '檢查第三根收市及之後價格是否維持弱勢。',
    'Three substantial bullish candles with successively higher closes.': '三根實體明顯的陽燭，收市價逐級上升。',
    '- Three bullish closes. - Progressively higher closes and noticeable bodies. - Ideal opens are near the preceding body; exact definitions vary.': '- 三次陽燭收市。 - 收市逐級上升且實體明顯。 - 理想開市接近前一根實體；精確定義各異。',
    'Repeated buying strength, traditionally interpreted as recovery or trend continuation.': '買方力量重複出現，傳統上解讀為復甦或趨勢延續。',
    'Check whether later prices hold, the distance to resistance, volume and market context.': '檢查之後價格能否守住、與阻力的距離、成交量與大市背景。',
    'Three substantial bearish candles with successively lower closes.': '三根實體明顯的陰燭，收市價逐級下跌。',
    '- Three bearish closes. - Lower successive closes and noticeable bodies. - Distinguish a pattern after a rally from one after an already large decline.': '- 三次陰燭收市。 - 收市逐級下跌且實體明顯。 - 要區分升勢之後與大跌之後出現的形態。',
    'Repeated selling pressure, traditionally interpreted as weakening prices or continuation.': '沽壓重複出現，傳統上解讀為價格轉弱或趨勢延續。',
    'Check support, later direction and any new fundamental information.': '檢查支持位、之後方向及任何新的基本因素。',
    'A long bearish body, a smaller body inside it, then a bullish close above the first open.': '長陰燭、其內的小實體，然後陽燭收市升穿第一根開市。',
    '- A Harami-like pair followed by upward confirmation. - Third close moves clearly above the first opening area.': '- 類似內困的一對，其後向上確認。 - 第三根收市明顯升穿第一根開市區域。',
    'Traditionally, a decline pauses before buying pressure recovers.': '傳統上，跌勢暫停後買盤力量恢復。',
    'Check whether later prices hold above the breakout.': '檢查之後價格能否守住突破位之上。',
    'A long bullish body, a smaller body inside it, then a bearish close below the first open.': '長陽燭、其內的小實體，然後陰燭收市跌穿第一根開市。',
    '- A Harami-like pair followed by downward confirmation. - Third close moves below the first opening area.': '- 類似內困的一對，其後向下確認。 - 第三根收市跌穿第一根開市區域。',
    'Traditionally, an uptrend pauses before selling pushes prices lower.': '傳統上，升勢暫停後沽壓把價格推低。',
    'Check whether later prices weaken or quickly recover.': '檢查之後價格是否轉弱或快速回升。',
    'A strong bullish candle, several smaller counter-trend bars largely inside its range, then an upward breakout.': '強陽燭、幾根大致在其區間內的小型逆勢燭，然後向上突破。',
    '- The classic version has roughly five bars. - The middle pullback is limited. - The final bar resumes the advance beyond the consolidation.': '- 經典版本約五根燭。 - 中間回調幅度有限。 - 最後一根延續升勢並突破整固區。',
    'Traditionally a pause within a strong trend followed by possible continuation.': '傳統上為強趨勢中的暫停，其後可能延續。',
    'Check the final breakout, subsequent hold, volume and broader trend.': '檢查最後突破、之後能否守住、成交量與整體趨勢。',
    'A strong bearish candle, smaller counter-trend rebounds largely inside its range, then a downward breakout.': '強陰燭、幾根大致在其區間內的小型逆勢反彈，然後向下突破。',
    '- Classic versions contain several small rebound bars. - The rebound does not change the larger downtrend. - A final bar resumes the decline.': '- 經典版本包含幾根小型反彈燭。 - 反彈不改變較大的下跌趨勢。 - 最後一根恢復跌勢。',
    'Traditionally a brief rebound inside a downtrend followed by possible continuation.': '傳統上為跌勢中的短暫反彈，其後可能延續。',
    'Check the final range break, later action, support and news context.': '檢查最後的區間突破、之後走勢、支持位與消息背景。',
    'Orange Grove Drinks · Assets and funding': 'Orange Grove Drinks · 資產與資金來源',
    'Read the Balance sheet step by step': '逐步閱讀資產負債表',
    'Three areas to investigate': '三個要查的方向',
    'Candlesticks show open, high, low and close. First describe whether prices are generally rising, falling or moving sideways. Indicators reorganise existing price or volume data.\n\n| What would you like to understand? | Tools |\n|---|---|\n| Average price direction | SMA, EMA |\n| Momentum | RSI, MACD, Stochastic |\n| Volatility | Bollinger Bands |\n| Trend strength | ADX |\n| Price and volume alignment | OBV |\n| Price areas to watch | Support/resistance, Fibonacci retracement |\n': '陰陽燭顯示開市、最高、最低與收市。先描述價格整體是上升、下跌還是橫行。指標只是把既有的價格或成交量資料重新整理。\n\n| 你想了解甚麼？ | 工具 |\n|---|---|\n| 平均價方向 | SMA、EMA |\n| 動能 | RSI、MACD、隨機指數 |\n| 波幅 | 保力加通道 |\n| 趨勢強度 | ADX |\n| 價量是否一致 | OBV |\n| 值得留意的價格區域 | 支持／阻力、斐波那契回調 |\n',
    '**What does it do?** A Simple Moving Average smooths recent closing prices into a line.\n\n**How to read it**\n- **Slope:** rising means average prices are increasing; falling means they are decreasing.\n- **Price position:** being above or below the average is context, not a promise of a return to it.\n- **Crossovers:** SMA 5 reacts faster than SMA 20. A shorter average crossing above a longer one is a bullish crossover; below is a bearish crossover.\n- **Length:** shorter settings react faster but are noisier; longer settings are smoother but respond later.\n': '**它有甚麼用？** 簡單移動平均線把近期收市價平滑成一條線。\n\n**怎樣閱讀**\n- **斜率：** 向上代表平均價正在上升；向下代表正在下跌。\n- **價格位置：** 價格在平均線之上或之下只是背景，不代表必然回歸。\n- **交叉：** SMA 5 比 SMA 20 反應快。較短的平均線升穿較長的為看漲交叉；跌穿則為看跌交叉。\n- **長度：** 較短設定反應較快但雜訊較多；較長設定較平滑但反應較遲。\n',
    '**What does it do?** An Exponential Moving Average gives more weight to recent prices than an SMA of the same length.\n\n**How to read it** Look at direction, price relative to the lines, and the distance between EMA 12 and EMA 26. A widening gap means they are moving apart; a narrowing gap means they are converging. A crossover describes a changed historical relationship, not a prediction.\n\n**Settings:** shorter lengths are more sensitive and can produce more noise. EMA 12 and EMA 26 are common MACD inputs.\n': '**它有甚麼用？** 指數移動平均線比同長度的 SMA 給予近期價格更大權重。\n\n**怎樣閱讀** 看方向、價格相對線條的位置，以及 EMA 12 與 EMA 26 之間的距離。差距擴闊代表兩者正在分開；收窄代表趨向一致。交叉描述的是歷史關係的改變，不是預測。\n\n**設定：** 長度較短較敏感，也可能產生較多雜訊。EMA 12 與 EMA 26 是常見的 MACD 輸入。\n',
    '**What do they show?** A 20-period SMA with upper and lower bands two standard deviations away is a common setting.\n\n- **Wider bands:** greater recent variability, without guaranteeing direction.\n- **Narrower bands:** quieter recent prices; they do not predict the direction of a future breakout.\n- **Near a band:** price is high or low relative to its recent average. A strong trend may stay near a band.\n- **Back to the middle:** a move toward the average does not guarantee a reversal.\n\nFor example, a middle band at $100 and outer bands at $90 and $110 describe a $90–$110 range. More variability generally widens the bands.\n': '**它們顯示甚麼？** 常見設定是20期 SMA，加上上下各兩個標準差的通道。\n\n- **通道較寬：** 近期變動較大，但不保證方向。\n- **通道較窄：** 近期價格較平靜；不預測未來突破的方向。\n- **接近通道邊緣：** 相對近期平均值，價格偏高或偏低。強趨勢可能長時間貼近通道。\n- **回到中間：** 向平均值移動不保證反轉。\n\n例如中軸在 $100、上下軌在 $90 與 $110，即描述 $90–$110 的區間。變動越大，通道通常越寬。\n',
    '**What does it show?** RSI compares the size of recent gains and losses on a 0–100 scale. It compares one security with its own recent history, not with other stocks.\n\n- **Above 70:** a common overbought reference; it does not guarantee an immediate fall.\n- **Below 30:** a common oversold reference; it does not guarantee a rebound.\n- **Around 50:** a reference for the balance of recent momentum.\n- **Divergence:** price makes a new high or low while RSI does not. Investigate further rather than assuming a reversal.\n': '**它顯示甚麼？** RSI 以 0–100 比較近期升幅與跌幅的大小。它把一隻證券與其自身近期歷史比較，而非與其他股票比較。\n\n- **高於70：** 常見的超買參考；不保證立即下跌。\n- **低於30：** 常見的超賣參考；不保證反彈。\n- **約50：** 近期動能平衡的參考。\n- **背馳：** 價格創新高或新低而 RSI 沒有同步。應進一步查證，而非假設必然反轉。\n',
    '**What does it show?** MACD compares fast and slow EMAs to describe trend and momentum. It uses price, not volume.\n\n**Three parts**\n- **MACD line:** fast EMA minus slow EMA.\n- **Signal line:** a smoothed average of the MACD line.\n- **Histogram:** MACD line minus signal line; this app does not multiply it by two.\n\nA crossover above or below the signal line describes a change in their relationship. Above zero, the fast EMA exceeds the slow EMA. A growing histogram shows the lines moving apart; a shrinking one shows them moving together.\n': '**它顯示甚麼？** MACD 比較快與慢的 EMA，描述趨勢與動能。它只用價格，不用成交量。\n\n**三個部分**\n- **MACD 線：** 快 EMA 減慢 EMA。\n- **訊號線：** MACD 線的平滑平均。\n- **柱狀圖：** MACD 線減訊號線；本應用不會乘以二。\n\n升穿或跌穿訊號線，描述兩者關係的改變。位於零之上，代表快 EMA 高於慢 EMA。柱狀圖擴大代表兩線分開；縮小代表兩線靠近。\n',
    "**What does it show?** Stochastic compares the close with the recent high/low range. It uses %K and a smoother %D, usually on a 0–100 scale.\n\n- **Around/above 80:** close is near the upper end; often called overbought.\n- **Around/below 20:** close is near the lower end; often called oversold.\n- **Crossovers:** changes in short-term momentum need trend and location context.\n\nRSI compares gain/loss magnitudes; Stochastic emphasises the close's position inside a range. They are related, but different.\n": '**它顯示甚麼？** 隨機指數比較收市價與近期高低區間。它使用 %K 及較平滑的 %D，通常以 0–100 表示。\n\n- **約80或以上：** 收市接近區間上端；常被稱為超買。\n- **約20或以下：** 收市接近區間下端；常被稱為超賣。\n- **交叉：** 短線動能的變化，需要趨勢與位置背景配合。\n\nRSI 比較升跌幅大小；隨機指數強調收市在區間中的位置。兩者相關但不同。\n',
    '**What does it show?** Average Directional Index measures trend strength, not whether the trend is up or down. +DI and −DI compare directional movement.\n\n- **ADX rising:** the trend may be strengthening in either direction.\n- **ADX falling:** trend strength may be weakening, without guaranteeing reversal.\n- **+DI above −DI:** relatively stronger upward directional movement; the reverse favours downward movement.\n- **20 / 25:** common reference levels, not universal rules.\n': '**它顯示甚麼？** 平均方向指數量度趨勢強度，而不是趨勢向上或向下。+DI 與 −DI 比較方向性移動。\n\n- **ADX 上升：** 趨勢可能正在增強，不論方向。\n- **ADX 下跌：** 趨勢強度可能減弱，但不保證反轉。\n- **+DI 高於 −DI：** 向上的方向性移動較強；相反則向下較強。\n- **20 / 25：** 常見參考水平，並非通用規則。\n',
    '**What does it show?** On Balance Volume adds volume when the close rises, subtracts it when the close falls, and leaves it unchanged for an unchanged close.\n\n- Price and OBV rising/falling together can suggest alignment.\n- A new price high without a new OBV high deserves a closer look.\n- Directional OBV during sideways prices is a clue to investigate, not proof of a future breakout.\n\nOBV cannot identify traders or prove actual money inflows and outflows.\n': '**它顯示甚麼？** 能量潮在收市上升時加入成交量，收市下跌時減去成交量，收市不變則維持不變。\n\n- 價格與 OBV 同步上升／下跌，可顯示方向一致。\n- 價格創新高而 OBV 沒有新高，值得仔細查看。\n- 價格橫行而 OBV 有方向，是值得追查的線索，而非未來突破的證明。\n\nOBV 不能辨識交易者，也不能證明實際資金的流入與流出。\n',
    "**What are they?** Support is an area where falls have previously paused or reversed; resistance is an area where rises have paused or reversed. Neither is an unbreakable wall.\n\n1. Look for swing highs and lows.\n2. Check for repeated reactions near similar prices.\n3. Think in areas rather than an exact cent.\n4. Watch bodies, wicks, closes and volume; after a breakout, check subsequent action or a retest.\n\n**This chart:** the automatic lines show the selected window's highest and lowest prices. They do not automatically identify repeatedly tested supply/demand areas.\n": '**它們是甚麼？** 支持是價格過往下跌時曾停下或反彈的區域；阻力是上升時曾停下或回落的區域。兩者都不是牢不可破的牆。\n\n1. 找出波段高位與低位。\n2. 檢查相近價格是否重複出現反應。\n3. 以區域而非精確到分的水平思考。\n4. 留意實體、影線、收市與成交量；突破後要檢查之後走勢或回測。\n\n**本圖表：** 自動線條顯示所選區間的最高與最低價，並不會自動找出反覆測試的供求區域。\n',
    "**What is it?** VWAP weights prices by trading volume and usually resets each trading day. It is used to describe intraday prices and assess execution.\n\n**How to read it:** above/below VWAP means price is above/below the volume-weighted average so far. Repeated crossings alone do not identify a lasting direction.\n\n**Starting point matters:** different sessions and anchors produce different values. Being above VWAP does not prove more buyers or guarantee a rise.\n\n**This course:** daily OHLCV does not contain every trade's price and timing. We teach the concept without drawing a supposedly precise intraday VWAP from daily bars.\n": '**它是甚麼？** VWAP 以成交量加權計算價格，通常每個交易日重新開始。它用於描述即日價格及評估成交質素。\n\n**怎樣閱讀：** 價格在 VWAP 之上／之下，代表高於／低於至今的成交量加權平均價。單憑反覆穿越並不能確定持久方向。\n\n**起點很重要：** 不同時段與錨點會得出不同數值。價格高於 VWAP 不代表買方較多，也不保證上升。\n\n**本課程：** 每日 OHLCV 不含每筆成交的價格與時間。我們只講概念，不會用日線假造一個所謂精確的即日 VWAP。\n',
    '**What is it?** Ichimoku Cloud combines trend, price position and possible support/resistance context. Common settings are 9, 26 and 52.\n\n- **Conversion Line:** shorter-term price balance.\n- **Base Line:** longer-term price balance.\n- **Leading Span A / B:** form the cloud, plotted ahead.\n- **Lagging Span:** the current close shifted back for comparison.\n\nPrice above/below the cloud can suggest a stronger/weaker background; inside it may be less clear. Crossovers need price location and subsequent action for context.\n\nPlotting a cloud ahead does not mean it knows future prices: it shifts already calculated values. Settings and plotting conventions can differ between platforms.\n': '**它是甚麼？** 一目均衡表結合趨勢、價格位置與可能的支持／阻力背景。常見設定為 9、26、52。\n\n- **轉換線：** 較短期的價格平衡。\n- **基準線：** 較長期的價格平衡。\n- **先行帶 A / B：** 構成雲帶，向前繪畫。\n- **遲行帶：** 把現時收市價後移作比較。\n\n價格在雲帶之上／之下，可顯示較強／較弱的背景；在雲帶之內則較難判斷。交叉需要價格位置與之後走勢作背景。\n\n把雲帶向前繪畫，不代表它知道未來價格：它只是把已計算的數值向前移。設定與繪畫慣例在不同平台可能不同。\n',
    '06 Risk & Investor Protection': '06 風險與投資者保障',
    'Start with this idea': '先由這個想法開始',
})

# Fibonacci lab, self-check list and indicator callout.
ZH.update({
    '**What is Fibonacci Retracement?** After a rise or fall, price may move back part of the way. Retracement lines mark commonly watched proportions of that earlier move.\n\n| Level | Plain meaning | After a move from $100 to $150 |\n|---|---|---:|\n| 23.6% | Shallow pullback | $138.20 |\n| 38.2% | Modest pullback | $130.90 |\n| 50.0% | Halfway back | $125.00 |\n| 61.8% | Often watched | $119.10 |\n| 78.6% | Deep pullback | $110.70 |\n\n**How to explore it:** Identify a clear low and high in the same swing. Choose whether you are studying a pullback after a rise or a rebound after a fall. Near a level, look for additional clues in candles, volume and earlier support or resistance.\n\n**Where do these lines come from?** This lab uses the highest and lowest prices in your selected history range. It does not automatically choose the best local swing. Changing the range changes the endpoints and reference prices.\n\n**Remember:** The 50% level is a common midpoint reference, not a ratio of adjacent Fibonacci numbers. None of these levels guarantees a reversal. Watch what price actually does around them.': '**甚麼是斐波那契回調？** 價格上升或下跌之後，可能回吐其中一部分。回調線標示這段走勢中常被留意的比例。\n\n| 水平 | 簡單含義 | 由 $100 升至 $150 之後 |\n|---|---|---:|\n| 23.6% | 淺度回調 | $138.20 |\n| 38.2% | 溫和回調 | $130.90 |\n| 50.0% | 回吐一半 | $125.00 |\n| 61.8% | 常被留意 | $119.10 |\n| 78.6% | 深度回調 | $110.70 |\n\n**怎樣探索：** 在同一波段中找出明確的低位與高位。先決定你研究的是升勢後的回調，還是跌勢後的反彈。價格接近某水平時，再到陰陽燭、成交量及之前的支持／阻力尋找額外線索。\n\n**這些線從何而來？** 本實驗室使用你所選歷史區間的最高與最低價，不會自動選出最佳的局部波段。改變區間會改變兩端點與參考價。\n\n**記住：** 50% 是常見的中點參考，並非相鄰斐波那契數之比。這些水平都不保證反轉。要看價格在水平附近實際怎樣走。',
    '<div class="callout"><b>Start with this idea:</b> Technical indicators turn past prices or volume into lines and readings that are easier to inspect. They organize information; they cannot reveal the future. Sensitive settings may react faster and produce more false signals. Several indicators using the same prices are not several independent pieces of evidence.</div>': '<div class="callout"><b>先由這個想法開始：</b> 技術指標把過往價格或成交量轉化為較易檢視的線條與讀數。它們整理資訊，但不能揭示未來。敏感設定反應較快，也可能產生更多假訊號。幾個使用相同價格的指標，並不代表幾份獨立的證據。</div>',
    'Ownership percentage': '持股百分比',
    'You completed {done}/{total} self-check items': '你已完成 {done}/{total} 項自我檢查',
    'I can explain the investment, its possible returns and how it could lose money.': '我能解釋這項投資、它可能的回報，以及它如何令我虧損。',
    'This money is not needed soon for rent, tuition, daily living or emergencies.': '這筆錢短期內不需要用於租金、學費、日常開支或應急。',
    'I checked product fees, trading costs, currency conversion and applicable taxes.': '我已查清產品費用、交易成本、貨幣兌換及適用稅項。',
    'I understand my time horizon and ability to absorb losses.': '我了解自己的持有時間及承受虧損的能力。',
    'I checked the security, broker/adviser and sources independently.': '我已獨立查證該證券、經紀／顧問及資料來源。',
    'I can explain my diversification and understand that market risk remains.': '我能解釋自己的分散安排，並明白市場風險仍然存在。',
    'I will pause when someone pressures me, promises guaranteed profit or claims inside information.': '當有人施壓、承諾保證利潤或聲稱有內幕消息時，我會停一停。',
})

# Short labels, table cells and lesson-navigation buttons.
ZH.update({
    'Diversification': '分散投資',
    'EPS': '每股盈利（EPS）',
    'Free cash flow (FCF)': '自由現金流（FCF）',
    'Gross margin': '毛利率',
    'P/E': '市盈率（P/E）',
    'Liquidity': '流動性',
    'Net income': '淨利潤',
    'Share': '股份',
    'How many times EPS is the current share price?': '現時股價是每股盈利的多少倍？',
    'How much did the company sell in goods or services?': '公司在商品或服務上錄得多少銷售額？',
    'How much operating cash remains after capital expenditures, in this simplified definition?': '按這個簡化定義，扣除資本開支後尚餘多少經營現金？',
    'How much profit belongs to each weighted average share?': '每加權平均股可分得多少利潤？',
    'What accounting profit remains after costs, expenses, interest and taxes?': '扣除成本、開支、利息與稅項後，尚餘多少會計利潤？',
    'What percentage of revenue remains after direct costs?': '扣除直接成本後，收入尚餘百分之幾？',
    'PUT IT TO WORK': '付諸實踐',
    'INTERACTIVE LAB': '互動實驗室',
    'Balance sheet': '資產負債表',
    'Company factors': '公司因素',
    'Expectation gap': '預期落差',
    'Liquidity risk': '流動性風險',
    'Market risk': '市場風險',
    'Make a plan': '建立計劃',
    'The situation': '情境',
    'StockScope Learn': 'StockScope 學習中心',
    'Bollinger Bands': '保力加通道',
    'Next lesson →': '下一課 →',
    'Go to portfolio review →': '前往組合回顧 →',
})

# Quiz kicker, candle count and Data & Methods credits.
ZH.update({
    "The project takes inspiration from the public structure of IBKR Campus / Traders' Academy, without copying its lesson content:\n- Start with stocks and ETFs, then explore market structure, research, risk and practice.\n- Combine concepts, examples, interactive exploration and a final quiz.\n- Allow retries in the final quiz and keep lesson completion separate from the quiz result.\n\nThe explanations and examples are independently written and do not represent IBKR courses or advice. English indicator and financial-statement names follow TradingView's published terminology.\n\n**IBKR references:** [Course directory](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [Introduction to Stocks](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [Progress and quizzes](https://www.interactivebrokers.com/campus/about-academy-quizzes/)\n\n**TradingView terminology:** [Candlesticks](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [Technical indicators](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [Financial statements](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)": "本專案在結構上參考 IBKR Campus / Traders' Academy 的公開框架，並未複製其課程內容：\n- 由股票與 ETF 開始，再探討市場結構、研究、風險與練習。\n- 結合概念、示例、互動探索與最後測驗。\n- 最後測驗可重複作答，課節完成狀態與測驗結果分開處理。\n\n所有解釋與示例均獨立撰寫，並不代表 IBKR 課程或投資建議。英文技術指標與財務報表名稱沿用 TradingView 公布的術語。\n\n**IBKR 參考：** [課程目錄](https://www.interactivebrokers.com/campus/traders-academy/finance-courses/) · [股票入門](https://www.interactivebrokers.com/campus/trading-course/intro-to-stocks/) · [進度與測驗](https://www.interactivebrokers.com/campus/about-academy-quizzes/)\n\n**TradingView 術語：** [陰陽燭](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) · [技術指標](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) · [財務報表](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/)",
    'StockScope Learn · Introductory investing course prototype. Historical data may be delayed, missing or revised; past performance does not predict future results. Check data-use and redistribution rights before public release.': 'StockScope 學習中心 · 入門投資課程原型。歷史數據可能延遲、缺失或被修訂；過往表現不代表未來結果。公開發布前請先確認數據使用及再分發的權利。',
    'QUESTION': '問題',
    '{n} candles': '{n} 根陰陽燭',
})

# Trade Quest game (pre-trade checklist simulation).
ZH.update({
    'Trade Quest': '交易任務',
    '5-step game': '五步遊戲',
    'TRADE QUEST': '交易任務',
    'A five-step game before you click buy': '按下「買入」前的五步小遊戲',
    'Practise the same checks a careful beginner should make: brokerage account, research, a written plan, order type, then a last look. Word cards explain new terms. No real order is sent.': '練習謹慎初學者應做的檢查：證券戶口、基本研究、書面計劃、買賣盤類型，然後再最後核對一次。生詞會以詞卡解釋。不會發送真實買賣盤。',
    'Play Trade Quest': '開始交易任務',
    'Branching choices, a simulated Demo Co practice ticket, and a pause whenever a step is missing. This is a teaching game, not a broker.': '按選擇分支前進，使用虛構的 Demo Co 練習票據；若某一步未完成，遊戲會停下來。這是教學遊戲，不是證券經紀。',
    'Interactive game': '互動遊戲',
    'Play Trade Quest →': '開始交易任務 →',
    'PRACTICE GAME · ABOUT 3 MINUTES': '練習遊戲 · 約 3 分鐘',
    'Five quick checks before your first order. Answer each one to unlock the next.': '第一次下單前的五個簡單檢查。答好一題，才會解鎖下一題。',
    'Student learning project · not a licensed broker or adviser · no real order is ever sent.': '學生學習專案 · 並非持牌經紀或顧問 · 不會發送任何真實買賣盤。',
    'Account': '戶口',
    'Research': '研究',
    'Plan': '計劃',
    'Confirm': '確認',
    'How it works': '玩法',
    'You are about to buy a practice share called Demo Co (DEMO). Before the order goes in, a careful beginner checks five things:': '你準備買入一隻練習股票 Demo Co（DEMO）。下單前，謹慎的初學者會檢查五件事：',
    'Do you have an account with a regulated broker?': '你有受規管經紀的戶口嗎？',
    'Do you know what the company does?': '你知道這間公司做甚麼嗎？',
    'How long will you hold, and how much can you lose?': '你會持有多久？最多可以虧多少？',
    "Have you thought through this trade's plan?": '有沒有想清楚這筆交易的計劃？',
    'Fast, price-controlled or automatic?': '求快、控制價格，還是自動觸發？',
    'One last look before you submit.': '提交前最後看一次。',
    'If something is missing, the game shows you what to do right there. Your answers are kept if you go back.': '如果欠缺某一步，遊戲會即場告訴你怎樣做。返回上一步時，答案會保留。',
    'Start the quest': '開始任務',
    'New words on this step': '本步生字',
    '← Back': '← 上一步',
    'Next step →': '下一步 →',
    'Review my order →': '檢查我的買賣盤 →',
    'Answer the question above to continue.': '請先回答上面的問題。',
    'Tick all four items to continue.': '剔選全部四項才可繼續。',
    'Do you have a brokerage account with a regulated broker?': '你有受規管經紀的證券戶口嗎？',
    'Yes, I have one': '有',
    'Not yet': '還沒有',
    'A brokerage account is the account you use to buy and sell shares. It is separate from your normal bank account.': '證券戶口是用來買賣股票的戶口，與日常銀行戶口分開。',
    'No problem. Opening one usually takes these four steps — tick each one you understand:': '沒問題。開戶一般有以下四步——明白一項就剔一項：',
    'Pick a regulated broker': '選擇受規管經紀',
    'Check the firm on the official regulator list (SFC in Hong Kong, SEC / FINRA in the US).': '在監管機構的官方名冊查核該公司（香港：證監會；美國：SEC / FINRA）。',
    'Prove your identity': '核實身份',
    'Upload ID and address proof. This is called KYC.': '上載身份證明及住址證明，這叫 KYC。',
    'Link your own bank account': '連結你自己的銀行戶口',
    'This is how money moves in and out.': '資金經此存入及提取。',
    'Read the fee list': '看清收費表',
    'Commissions, currency conversion and other charges all reduce your return.': '佣金、貨幣兌換及其他收費都會減少你的回報。',
    'Tip: practise first with a simulator (paper trading) or a very small amount.': '提示：先用模擬交易，或以很小的金額練習。',
    'Regulated broker': '受規管經紀',
    "a firm licensed to handle client orders. Always verify it on the regulator's own website.": '獲發牌處理客戶買賣盤的公司。必須在監管機構的官方網站核實。',
    'KYC (Know Your Customer)': 'KYC（認識你的客戶）',
    'the identity check a broker must do before opening your account.': '經紀為你開戶前必須進行的身份核實。',
    'Paper trading': '模擬交易',
    'practising with pretend money, usually with real prices.': '用虛擬資金練習，通常使用真實價格。',
    'How well do you know Demo Co?': '你對 Demo Co 有幾多認識？',
    'I know the basics': '基本認識',
    "I haven't looked yet": '還未研究',
    '“The basics” means: what it sells, a recent piece of news, how the price has moved, and one risk.': '「基本認識」是指：它賣甚麼、一則近期消息、股價走勢，以及一項風險。',
    'Do a quick 10-minute check now. Tick each one when done:': '現在花 10 分鐘快速檢查，完成一項就剔一項：',
    'What does the company sell, and to whom?': '公司賣甚麼？賣給誰？',
    'Read one recent official announcement or results report.': '看一則近期官方公告或業績報告。',
    'Look at the price chart: rising, falling or sideways?': '看股價圖：上升、下跌還是橫行？',
    'Write down one thing that could go wrong.': '寫下一件可能出錯的事。',
    'Show me how in Lesson 04 (your quest is saved)': '到第 04 課學習方法（任務進度會保留）',
    'Announcement': '公告',
    'official news a listed company publishes, for example results or a big contract.': '上市公司發布的官方消息，例如業績或大型合約。',
    'Price trend': '價格走勢',
    'the general direction of the price over weeks or months, not one day.': '價格在數星期或數月內的大致方向，而非單日升跌。',
    'Write your plan in three answers.': '用三個答案寫下你的計劃。',
    'A plan is decided before you buy, so a bad day does not make the decision for you.': '計劃要在買入前定好，免得某天大跌時被情緒牽着走。',
    'Yes — I have thought it through': '已經想清楚',
    'Not yet — I still need a plan': '沒想清楚',
    'A plan covers what you buy, how long you will hold, and the most you can lose.': '計劃包括買什麼、拿多久，以及最多能虧多少。',
    'Write the plan first, then come back:': '先寫下計劃，再回來：',
    'Good. You already know what you are buying, how long you will hold, and the most you can lose.': '很好。你已經想清楚買什麼、拿多久，以及最多能虧多少。',
    '1. How long do you plan to hold?': '1. 你打算持有多久？',
    'Days': '數日',
    'Weeks': '數星期',
    'Months': '數月',
    'Years': '數年',
    '2. If it falls, at what loss will you sell?': '2. 如果下跌，虧損到多少你會賣出？',
    'On a $1,000 purchase, a {pct}% loss is ${amount}.': '以 $1,000 買入計，{pct}% 虧損即 ${amount}。',
    '3. In one sentence, why are you buying?': '3. 用一句話說明你為何買入？',
    'e.g. I want to practise a small first order in a company I researched.': '例如：我想用小額練習買入一間我研究過的公司。',
    'Holding period': '持有期',
    'how long you intend to keep the shares.': '你打算持有股份的時間。',
    'Stop-loss level': '止蝕水平',
    'the loss at which you have decided in advance to sell.': '你預先決定會賣出的虧損水平。',
    'Pick a holding period and write one sentence to continue.': '請選擇持有期並寫一句理由，才可繼續。',
    'Demo Co last traded at ${price:.2f}. How do you want to buy?': 'Demo Co 最近成交價為 ${price:.2f}。你想怎樣買？',
    'Conditional (stop) order': '條件盤（止蝕盤）',
    'Buys straight away at the best price sellers are offering now.': '以賣方現時最好的報價即時買入。',
    'Fast and almost always fills.': '快，而且幾乎一定成交。',
    'The price you get can be a little worse than the price you saw (slippage).': '成交價可能比你看到的價格差一點（滑價）。',
    'Buys only at your price or lower.': '只會以你的價格或更低價買入。',
    'You control the most you will pay.': '你控制最高願付的價格。',
    'If the price never comes down to your limit, nothing is bought.': '如果價格一直沒有跌到你的限價，就不會買入。',
    'Waits until the price reaches a trigger, then sends the order automatically.': '等價格到達觸發價，才自動發出買賣盤。',
    'Useful for rules like “only buy if it breaks above $102”.': '適合「升穿 $102 才買」這類規則。',
    'The trigger is not a promised price; the fill can be different.': '觸發價不是保證成交價，實際成交價可能不同。',
    'Your limit price ($)': '你的限價（$）',
    'Trigger price ($)': '觸發價（$）',
    'Slippage': '滑價',
    'the gap between the price you expected and the price you actually got.': '你預期的價格與實際成交價之間的差距。',
    'Bid / ask': '買入價／賣出價',
    'the best price buyers offer (bid) and sellers want (ask). Buying now usually pays the ask.': '買方出的最好價（買入價）與賣方要的最好價（賣出價）。即時買入通常要付賣出價。',
    'Choose an order type to continue.': '請選擇買賣盤類型，才可繼續。',
    'Only at ${p:.2f} or lower': '只以 ${p:.2f} 或更低價成交',
    'Sends when price reaches ${p:.2f}': '價格到達 ${p:.2f} 時發出',
    'Best available now (about ${p:.2f})': '現時最好價（約 ${p:.2f}）',
    'Your practice order ticket': '你的練習買賣盤',
    'Quantity (shares)': '數量（股）',
    'Buy': '買入',
    'Order type': '買賣盤類型',
    'Estimated cost': '估計成本',
    'Price: {condition} · Fee: ${fee:.2f} · Your planned maximum loss: {pct}% ≈ ${loss:,.2f}': '價格：{condition} · 費用：${fee:.2f} · 你計劃的最大虧損：{pct}% ≈ ${loss:,.2f}',
    'Tick each check before submitting:': '提交前請逐項剔選：',
    'Check once more before you submit:': '下單前再確認一次：',
    'Is the buy or sell direction correct?': '買賣方向對不對？',
    'Is the quantity correct?': '數量正確嗎？',
    'Is the price condition acceptable?': '價格條件可以接受嗎？',
    'Are the estimated amount and fees clear?': '預估金額和手續費清楚嗎？',
    'Is the loss within a range you can accept?': '虧損在可接受範圍內嗎？',
    'Is this ticket OK?': '這張買賣盤沒問題嗎？',
    'No problem': '沒問題',
    'There is a problem': '有問題',
    'Change the ticket, or cancel this practice order. No broker is contacted either way.': '請修改買賣盤，或取消這張練習訂單。兩種做法都不會聯絡經紀。',
    'Cancel practice order': '取消練習訂單',
    'If these five checks look right, submit the practice order.': '如果這五項都沒問題，就可以提交練習買賣盤。',
    'Choose whether there is a problem. Submit only appears if everything looks OK.': '請選擇「有問題」或「沒問題」。只有沒問題時才會出現提交按鈕。',
    'I am buying, not selling.': '我是買入，不是賣出。',
    'The number of shares is what I meant.': '股數是我想要的數目。',
    'I am fine with the price condition.': '我接受這個價格條件。',
    'I understand the total cost including the fee.': '我明白包括費用在內的總成本。',
    'I can afford to lose my planned maximum loss.': '我承受得起計劃中的最大虧損。',
    '← Change the order': '← 修改買賣盤',
    'Submit practice order': '提交練習買賣盤',
    'Tick all five checks to submit. Found a problem? Go back and change it.': '剔選全部五項才可提交。發現問題？返回修改。',
    'Practice order submitted. No broker was contacted and no money moved.': '已提交練習買賣盤。沒有聯絡任何經紀，也沒有資金轉移。',
    'You checked all five steps:': '你已完成全部五個檢查：',
    'Order: buy {qty} × DEMO · {name} · {condition}': '買賣盤：買入 {qty} × DEMO · {name} · {condition}',
    'In real life, pausing for these five checks is the habit that protects beginners most.': '在現實中，下單前停一停、做好這五個檢查，是最能保護初學者的習慣。',
    'Play again': '再玩一次',
    'Continue to Practice Challenge': '繼續到實戰闖關',
    'Back to Learning Home': '返回學習主頁',
    'Before you use the site': '進入網站前',
    'Walk through these five checks as if you were opening an account and placing a first practice order. The full site opens when you finish.': '請先完成這五個檢查，就像在開戶並提交第一張練習買賣盤。完成後才會打開完整網站。',
    'Enter the site →': '進入網站 →',
})

# Combined practice challenge (level-unlock hub).
ZH.update({
    'Practice Challenge': '實戰闖關',
    '8 levels': '八關',
    '9 levels': '九關',
    'Practice Challenge | Eight levels, one run': '實戰闖關｜八關一輪',
    'Practice Challenge | Nine levels, one run': '實戰闖關｜九關一輪',
    'Clear eight dated market calls, one after another. Each settled call unlocks the next level.': '連續闖過八個有日期的市場決策。每關結算後才解鎖下一關。',
    'Start by practising how a first order works. Then clear eight dated market calls, one after another. Each settled call unlocks the next level.': '先練習第一張買賣盤怎麼下。然後連續闖過八個有日期的市場決策。每關結算後才解鎖下一關。',
    'CHALLENGE MODE · LEVELS': '闖關模式 · 關卡',
    'Levels cleared': '已通關',
    'Virtual cash': '虛擬資金',
    'Profitable calls': '獲利決策',
    'Careful misses': '虧損決策',
    'Challenge progress: {pct}%': '闖關進度：{pct}%',
    'Student learning project · virtual money only · no real order is sent.': '學生學習專案 · 僅使用虛擬資金 · 不會發送真實買賣盤。',
    'LEVEL MAP': '關卡地圖',
    'Clear levels in order': '按順序通關',
    'Eight “Put it to work” market events. Locked levels stay closed until you clear the one before them.': '八課「付諸實踐」的市場事件。未解鎖的關卡要先通過上一關才能打開。',
    'Level 0 is the pre-trade checklist. Levels 1–8 are the eight “Put it to work” market events. Locked levels stay closed until you clear the one before them.': '第 0 關是下單前檢查。第 1–8 關是八課「付諸實踐」的市場事件。未解鎖的關卡要先通過上一關才能打開。',
    'LEVEL': '關卡',
    'Cleared': '已通關',
    'Current level': '目前關卡',
    'Locked': '未解鎖',
    'Open an account and place a practice order.': '開戶並提交一張練習買賣盤。',
    'Review level': '重看關卡',
    'Play level': '開始闖關',
    'Clear Level 0 first. It walks through a brokerage account and a practice order, then unlocks the market levels.': '請先通過第 0 關。它會帶你走過證券戶口與練習買賣盤，然後才解鎖市場關卡。',
    'Challenge complete': '闖關完成',
    'You settled every level. Review the track record or reset the run and try a different path.': '你已結算全部關卡。可檢視成績，或重置後嘗試不同方案。',
    'Open portfolio review →': '前往組合回顧 →',
    'CURRENT CHALLENGE': '目前關卡',
    'The result is based on real historical prices. This is a virtual learning exercise, not investment advice.': '結果以真實歷史價格結算。這是虛擬學習練習，不是投資建議。',
    'LEVEL RESULT': '關卡結果',
    'Your decision has been settled': '你的決策已結算',
    'Use the debrief to connect the result with the lesson.': '閱讀解析，把結果和課堂重點連起來。',
    'Return': '報酬',
    'Capital after': '結算後資金',
    'Continue to the next level →': '繼續下一關 →',
    'Choose one option': '選擇一個方案',
    'Lock the answer and settle': '鎖定答案並結算',
    'Restart the whole challenge': '重新開始整個闖關',
    'This resets all virtual decisions and returns the balance to $800,000.': '這會清除全部虛擬決策，並把餘額重設為 $800,000。',
    'This resets all virtual decisions and returns the balance to $800,000. Trade Quest progress is kept.': '這會清除全部虛擬決策，並把餘額重設為 $800,000。交易任務進度會保留。',
    'Reset challenge': '重置闖關',
    'PRACTICE CHALLENGE': '實戰闖關',
    'Nine levels in one challenge run': '一次闖關，共九關',
    'Eight levels in one challenge run': '一次闖關，共八關',
    'Clear Trade Quest, then eight dated market decisions. Each level unlocks the next.': '先完成交易任務，再闖八個有日期的市場決策。每關解鎖下一關。',
    'Eight dated market decisions. Each level unlocks the next.': '八個有日期的市場決策。每關解鎖下一關。',
    'Enter challenge →': '進入闖關 →',
})

def peek_lang() -> str:
    try:
        qp = st.query_params.get("lang", DEFAULT_LANG)
        if isinstance(qp, list):
            qp = qp[0] if qp else DEFAULT_LANG
        return qp if qp in LANGS else DEFAULT_LANG
    except Exception:
        return DEFAULT_LANG


def current_lang() -> str:
    try:
        if "lang" in st.session_state:
            return st.session_state.lang
    except Exception:
        pass
    return peek_lang()


def is_zh() -> bool:
    return current_lang() == LANG_ZH


def t(key: str, **kwargs) -> str:
    if is_zh():
        text = ZH.get(key, ZH.get(key.strip()))
        if text is None:
            # Match equivalent Markdown strings even if source formatting differs
            # only by line breaks or surrounding whitespace.
            normalized = " ".join(key.split())
            text = next((value for source, value in ZH.items()
                         if " ".join(source.split()) == normalized), key)
    else:
        text = key
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            return text
    return text


def init_language() -> None:
    if "lang" not in st.session_state:
        st.session_state.lang = peek_lang()
    if "lang_pills" not in st.session_state:
        st.session_state.lang_pills = "繁" if st.session_state.lang == LANG_ZH else "EN"
    if "lang" not in st.query_params:
        st.query_params["lang"] = st.session_state.lang


def _on_lang_change() -> None:
    picked = st.session_state.get("lang_pills")
    st.session_state.lang = LANG_ZH if picked == "繁" else LANG_EN
    st.query_params["lang"] = st.session_state.lang


def render_language_toggle() -> None:
    st.pills(
        t("Language"),
        ["EN", "繁"],
        key="lang_pills",
        on_change=_on_lang_change,
        label_visibility="collapsed",
        help=t("English / 繁體中文"),
    )


def lang_key(name: str) -> str:
    """Widget key that rebuilds labels when the language changes.

    Streamlit selectboxes keep the last formatted option text if the key is
    unchanged, so each language gets its own key. The selected value is copied
    across so the choice itself is preserved.
    """
    wk = f"{name}__{current_lang()}"
    if wk not in st.session_state:
        for lang in LANGS:
            other = f"{name}__{lang}"
            if other != wk and other in st.session_state:
                st.session_state[wk] = st.session_state[other]
                break
        else:
            if name in st.session_state:
                st.session_state[wk] = st.session_state[name]
    return wk


def plotly_font() -> str:
    if is_zh():
        return "Microsoft JhengHei, PingFang HK, Noto Sans TC, Trebuchet MS, sans-serif"
    return "Trebuchet MS, Segoe UI, sans-serif"


def language_css() -> str:
    family = (
        '-apple-system, BlinkMacSystemFont, "PingFang HK", "PingFang TC", '
        '"Microsoft JhengHei", "Noto Sans TC", "Trebuchet MS", Roboto, Ubuntu, sans-serif'
    )
    extra = ""
    if is_zh():
        extra = """
  .watchlist-group-title { text-transform: none; letter-spacing: 0.02em; font-size: 0.82rem; }
  div.st-key-nav_pills [data-testid="stMarkdownContainer"] p { font-size: 0.88rem; }
  [data-testid="stDialog"]:has(.chart-guide-marker) [role="dialog"] h2 {font-size:0!important;line-height:0;}
  [data-testid="stDialog"]:has(.chart-guide-marker) [role="dialog"] h2::after {
    content:"如何閱讀此圖表";font-size:1.45rem;line-height:1.3;color:#131722;
    display:block;font-weight:700;letter-spacing:-0.02em;
  }
  [data-testid="stDialog"]:has(.study-path-marker) [role="dialog"] h2 {font-size:0!important;line-height:0;}
  [data-testid="stDialog"]:has(.study-path-marker) [role="dialog"] h2::after {
    content:"你的學習路徑";font-size:1.45rem;line-height:1.3;color:#131722;
    display:block;font-weight:700;letter-spacing:-0.02em;
  }
"""
    return f"""
<style>
  html, body, [data-testid="stAppViewContainer"], .stApp {{
    font-family: {family};
  }}
  div.st-key-lang_pills {{ min-width: 5.5rem; }}
  div.st-key-lang_pills [data-testid="stButtonGroup"] {{
    background: #ffffff;
    border: 1px solid #e0e3eb;
    border-radius: 999px;
    padding: 2px;
    gap: 0;
    box-shadow: 0 1px 2px rgba(19, 23, 34, 0.04);
  }}
  div.st-key-lang_pills button {{
    min-height: 1.85rem !important;
    padding: 0.12rem 0.55rem !important;
    border-radius: 999px !important;
    font-weight: 750 !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.02em;
  }}
  {extra}
</style>
"""


# ---------------------------------------------------------------------------
# Navigation, search, watchlist
# ---------------------------------------------------------------------------
ZH.update({
    "StockScope · Stock market for beginner": "StockScope · 股市入門",
    "StockScope Learn | Beginner Stock Academy": "StockScope 學習｜股票入門學堂",
    "Home": "首頁",
    "Market Overview": "市場概覽",
    "Screener": "選股器",
    "Live Quotes": "實時報價",
    "Returns & Risk": "回報與風險",
    "Stock Research": "個股研究",
    "Search": "搜尋",
    "Search stocks or indices": "搜尋股票或指數",
    "Search a ticker or company in the starter list, or a main US index such as SPX.":
        "搜尋入門名單內的股份代號或公司名稱，或主要美股指數如 SPX。",
    "Matches": "搜尋結果",
    "Open": "開啟",
    "Type a ticker or company name, for example AAPL or Apple.":
        "請輸入股份代號或公司名稱，例如 AAPL 或蘋果。",
    "No match in the starter list. Try a US ticker such as AAPL, MSFT, or SPX.":
        "入門名單沒有相符項目。請試試美股代號，例如 AAPL、MSFT 或 SPX。",
    "Watchlist": "自選",
    "{n_idx} indices · {n_stocks} stocks & funds": "{n_idx} 隻指數 · {n_stocks} 隻股票及基金",
    "Add a company or fund to your watchlist": "將公司或基金加入自選",
    "Add ticker": "加入代碼",
    "Name or ticker, e.g. NVDA": "名稱或代號，例如 NVDA",
    "Add symbol": "加入自選",
    "Could not add that symbol.": "未能加入該代碼。",
    "Market indices": "市場指數",
    "Stocks & funds": "股票及基金",
    "Manage watchlist": "管理自選",
    "Remove": "移除",
    "Remove from watchlist": "移出自選",
    "Your list starts here. Use ＋ to add a company or fund.": "自選由這裏開始。按 ＋ 加入公司或基金。",
    "Select a row to update the chart. Yahoo Finance quotes may be delayed.":
        "點選列項以更新圖表。Yahoo Finance 報價或會延遲。",
    "Add {proxy} (tracks this index) to Watchlist": "將 {proxy}（追蹤此指數）加入自選",
    "Open {name} page": "開啟 {name} 頁面",
    "Show {name} ({symbol}) on chart. Price {last}; daily change {change}.":
        "在圖表顯示 {name}（{symbol}）。最新價 {last}；當日升跌 {change}。",
    " Selected.": " 已選取。",
    "Currently shown on the chart": "目前顯示於圖表",
    "Show {symbol} on the chart": "在圖表顯示 {symbol}",
    "{ticker} already sits in Indices.": "{ticker} 已在指數一欄。",
    "{ticker} is already on your watchlist.": "{ticker} 已在自選內。",
    "Added {ticker} to Watchlist.": "已將 {ticker} 加入自選。",
    "Add this symbol to Watchlist": "將此代碼加入自選",
    "Add {proxy} to Watchlist": "將 {proxy} 加入自選",
})

# ---------------------------------------------------------------------------
# Chart controls and quotes
# ---------------------------------------------------------------------------
ZH.update({
    "Line": "線圖",
    "Candle": "K線",
    "Area": "面積圖",
    "Baseline": "基準線",
    "Chart type": "圖表類型",
    "Range": "週期",
    "All Time": "全部",
    "1 month": "1個月",
    "3 months": "3個月",
    "6 months": "6個月",
    "1 year": "1年",
    "2 years": "2年",
    "5 years": "5年",
    "point": "點",
    "USD": "美元",
    "Add ＋": "加入 ＋",
    "Open stock details": "開啟個股詳情",
    "Loading chart…": "正在載入圖表…",
    "Loading index chart…": "正在載入指數圖表…",
    "Loading index quotes…": "正在載入指數報價…",
    "Updating quotes…": "正在更新報價…",
    "No bars for this range yet. Markets may be closed, or Yahoo did not return data.":
        "此週期暫未有K線。市場或已休市，或 Yahoo 未有傳回數據。",
    "Range {range} · last bar {as_of}. Regular US hours only — nights, weekends, and holidays are hidden so the line stays continuous. Yahoo Finance / yfinance; may be delayed.":
        "週期 {range} · 最新一根K線 {as_of}。只顯示美股正常交易時段——夜市、週末及假期已隱藏，令走勢保持連續。數據來自 Yahoo Finance / yfinance，或會延遲。",
    "Stock market for beginner.": "股市入門。",
    "US stock market main indices": "美股主要指數",
    "Weekend: the regular US session is usually closed": "週末：美股正常交易時段一般休市",
    "Pre-market (clock estimate)": "盤前（按時鐘估算）",
    "Regular session (clock estimate)": "正常交易時段（按時鐘估算）",
    "After hours (clock estimate)": "盤後（按時鐘估算）",
    "Outside the regular session": "非正常交易時段",
    "{session} · quotes via Yahoo Finance, may be delayed.": "{session} · 報價來自 Yahoo Finance，或會延遲。",
    "Back to home": "返回首頁",
    "Full chart": "全圖",
    "Exit full chart": "退出全圖",
    "Full chart uses the same data as the index page. Weekends and closed hours stay hidden. Yahoo Finance; may be delayed.":
        "全圖使用與指數頁相同的數據。週末及休市時段保持隱藏。Yahoo Finance，或會延遲。",
    "Same four chart types as Home. Closed-market hours are hidden so the line stays continuous.":
        "圖表類型與首頁相同。休市時段已隱藏，令走勢保持連續。",
    "Session open": "即市開市",
    "Session high": "即市最高",
    "Session low": "即市最低",
    "Range open": "區間開市",
    "Range high": "區間最高",
    "Range low": "區間最低",
    "Prev close": "前收",
    "What this index is": "這是甚麼指數",
    "How it has moved": "近期走勢",
    "5-year range": "5年高低區間",
    "Low {lo}": "最低 {lo}",
    "Last {last}": "最新 {last}",
    "High {hi}": "最高 {hi}",
    "The other US indices": "其他美股指數",
    "Index": "指數",
    "Last": "最新價",
    "Chg%": "升跌幅",
    "Start = 100": "起始＝100",
    "Each line starts at 100 one year ago, so you can compare path, not the raw index level.":
        "每條線在一年前由100起計，方便比較走勢，而非比較指數點位。",
    "Names inside this index": "指數成分例子",
    "{proxy} is a fund that tracks {display}. The names below are well-known members, not a complete list.":
        "{proxy} 是追蹤 {display} 的基金。下列為常見成分股，並非完整名單。",
    "How to read this page": "如何閱讀本頁",
    "- **Full chart** hides the notes and enlarges the same quote chart.\n"
    "- **＋ {proxy}** adds a fund that follows this index to your watchlist. You cannot buy the index itself.\n"
    "- Header change is versus the **previous close**, not versus the left edge of the chart.\n"
    "- This is a classroom summary, not a trading terminal.":
        "- **全圖**會隱藏說明並放大同一報價圖表。\n"
        "- **＋ {proxy}** 把追蹤此指數的基金加入自選。指數本身不能直接買賣。\n"
        "- 頁頂升跌是對比**前收**，不是對比圖表左端。\n"
        "- 這是課堂摘要，並非交易終端機。",
    "Close: %{y:,.2f}<extra></extra>": "收市：%{y:,.2f}<extra></extra>",
    "Volume: %{y:,.0f}<extra></extra>": "成交量：%{y:,.0f}<extra></extra>",
    "Volume": "成交量",
})

# ---------------------------------------------------------------------------
# Indices, sectors, company names
# ---------------------------------------------------------------------------
ZH.update({
    "S&P 500": "標普500",
    "NASDAQ 100": "納斯達克100",
    "Dow Jones": "道瓊斯",
    "Broad view of large US companies": "涵蓋美國大型公司的廣泛指標",
    "Largest non-financial Nasdaq companies": "納斯達克最大的非金融公司",
    "30 major US industrial companies": "30間主要美國工業公司",
    "About 500 large US companies": "約500間美國大型公司",
    "About 100 large non-financial Nasdaq names": "約100間納斯達克大型非金融公司",
    "30 large US companies": "30間美國大型公司",
    "The S&P 500 is a single number that follows 500 large companies listed in the United States. When this number rises, that slice of the market is generally up; when it falls, that slice is generally down. You cannot buy the index itself. A fund such as SPY is a common way to follow it in a brokerage account.":
        "標普500是追蹤約500間在美國上市大型公司的指數。指數上升，表示這批股份整體偏升；指數下跌，表示整體偏跌。指數本身不能直接買賣。常見做法是透過 SPY 等交易所買賣基金（ETF），在證券戶口跟蹤。",
    "The Nasdaq 100 follows the largest non-financial companies listed on Nasdaq. Technology names have a heavy weight, so this index can move more than the S&P 500 on tech news. A fund such as QQQ is a common way to follow it.":
        "納斯達克100追蹤在納斯達克上市、市值最大的非金融公司。科技股權重較高，科技消息往往令這指數的波幅大於標普500。常見做法是透過 QQQ 等交易所買賣基金跟蹤。",
    "The Dow Jones Industrial Average follows 30 well-known US companies. It is a short list, so one member can move the number more than in the S&P 500. A fund such as DIA is a common way to follow it.":
        "道瓊斯工業平均指數追蹤30間知名美國公司。成分股數目較少，單一公司對指數的影響可以大於標普500。常見做法是透過 DIA 等交易所買賣基金跟蹤。",
    "Technology": "科技",
    "Tech / consumer": "科技／消費",
    "Financials": "金融",
    "Health care": "醫療保健",
    "Consumer": "消費",
    "Consumer / media": "消費／媒體",
    "Industrials": "工業",
    "Energy": "能源",
    "Market benchmark": "市場基準",
    "Other": "其他",
    "Apple Inc": "蘋果",
    "Microsoft": "微軟",
    "NVIDIA": "英偉達",
    "Alphabet A": "字母控股A",
    "Amazon": "亞馬遜",
    "Meta Platforms": "元平台",
    "Broadcom": "博通",
    "Oracle": "甲骨文",
    "Salesforce": "賽富時",
    "AMD": "超微半導體",
    "Qualcomm": "高通",
    "Intel": "英特爾",
    "Cisco": "思科",
    "Adobe": "奧多比",
    "IBM": "IBM",
    "JPMorgan Chase": "摩根大通",
    "Bank of America": "美國銀行",
    "Goldman Sachs": "高盛",
    "Morgan Stanley": "摩根士丹利",
    "Visa": "威士",
    "Mastercard": "萬事達",
    "PayPal": "PayPal",
    "Berkshire Hathaway B": "伯克希爾哈撒韋B",
    "Eli Lilly": "禮來",
    "Johnson & Johnson": "強生",
    "UnitedHealth Group": "聯合健康",
    "AbbVie": "艾伯維",
    "Merck": "默沙東",
    "Pfizer": "輝瑞",
    "Intuitive Surgical": "直覺外科",
    "Walmart": "沃爾瑪",
    "Costco": "好市多",
    "Home Depot": "家得寶",
    "Nike": "耐克",
    "McDonald's": "麥當勞",
    "Coca-Cola": "可口可樂",
    "Procter & Gamble": "寶潔",
    "Walt Disney": "華特迪士尼",
    "Netflix": "奈飛",
    "Caterpillar": "卡特彼勒",
    "GE Aerospace": "通用電氣航空航天",
    "RTX": "RTX",
    "Honeywell": "霍尼韋爾",
    "UPS": "UPS",
    "Deere & Company": "迪爾",
    "Exxon Mobil": "埃克森美孚",
    "Chevron": "雪佛龍",
    "SLB": "斯倫貝謝",
    "SPDR S&P 500 ETF": "標普500 ETF",
    "Invesco Nasdaq-100 ETF": "納斯達克100 ETF",
    "SPDR Dow Jones ETF": "道瓊斯 ETF",
    "Apple": "蘋果",
    "Alphabet": "字母控股",
    "Tesla": "特斯拉",
    "S&P 500 ETF proxy": "標普500 ETF 代替品",
    "Nasdaq-100 ETF proxy": "納斯達克100 ETF 代替品",
    "Developed markets ETF proxy": "發達市場 ETF 代替品",
    "Emerging markets ETF proxy": "新興市場 ETF 代替品",
    "Japan equity ETF proxy": "日本股票 ETF 代替品",
    "China large-cap ETF proxy": "中國大型股 ETF 代替品",
    "Vanguard Total Bond Market ETF (US aggregate bonds)": "Vanguard 總債券市場 ETF（美國綜合債券）",
    "iShares 0-3 Month Treasury Bond ETF (short-term US Treasuries)": "iShares 0-3個月美國國債 ETF（短期美債）",
})

# ---------------------------------------------------------------------------
# Market tools
# ---------------------------------------------------------------------------
ZH.update({
    "The wider market at a glance: group heatmaps, leading stocks, daily movers and volume.":
        "一覽大市：行業熱力圖、領先股份、當日升跌股份及成交量。",
    "Find stocks by return, volatility and trading activity, then export your shortlist.":
        "按回報、波幅及交投篩選股票，再匯出候選名單。",
    "Follow intraday price, candles and volume, with a short list of symbols to monitor.":
        "跟進即市價格、K線及成交量，並監察一組代碼。",
    "Compare historical performance, volatility and drawdowns across stocks and ETFs.":
        "比較股票及交易所買賣基金的歷史表現、波幅及回撤。",
    "Explore one stock or index through price history, return metrics and company fundamentals.":
        "以價格走勢、回報數據及公司基本面研究一隻股票或指數。",
    "Look-back window": "回看區間",
    "Group filter": "分類篩選",
    "All groups": "全部分類",
    "Could not load daily history. Check the network or Yahoo Finance, then retry.":
        "未能載入日線歷史。請檢查網絡或 Yahoo Finance，然後重試。",
    "Loading the starter universe from Yahoo Finance…": "正在從 Yahoo Finance 載入入門名單…",
    "Symbols loaded": "已載入代碼",
    "Starter watch universe, not the whole US market.": "入門觀察名單，並非整個美股市場。",
    "Average return · {period}": "平均回報 · {period}",
    "Share with a positive return": "錄得正回報的比例",
    "Median annualized volatility": "年率化波幅中位數",
    "As of {date} · {period} · {n} starter symbols": "截至 {date} · {period} · {n} 隻入門代碼",
    "Not enough history in this window to draw the monthly heatmap.": "此區間歷史不足，未能繪製每月熱力圖。",
    "Today's movers in the starter list": "入門名單今日升跌股份",
    "Stocks watched": "觀察股份",
    "Up": "上升",
    "Down": "下跌",
    "Flat": "平市",
    "Gainers · top 10": "升幅榜 · 首10",
    "Losers · bottom 10": "跌幅榜 · 後10",
    "Day change": "當日升跌",
    "Not enough data for a gainer list.": "數據不足，未能列出升幅榜。",
    "Not enough data for a loser list.": "數據不足，未能列出跌幅榜。",
    "Volume leaders": "成交量領先",
    "Highest volume in the latest session": "最近一個交易時段成交量最高",
    "Shares": "股數",
    "%{y}: %{x:,.0f} shares<extra></extra>": "%{y}：%{x:,.0f} 股<extra></extra>",
    "Starter universe": "入門名單",
    "Ticker": "代碼",
    "Company": "公司",
    "Group": "分類",
    "Period return (%)": "期內回報（%）",
    "Ann. volatility (%)": "年率化波幅（%）",
    "Max drawdown (%)": "最大回撤（%）",
    "Avg volume": "平均成交量",
    "As of": "截至",
    "Download this table as CSV": "下載此表為 CSV",
    "Narrow the starter list by return and risk": "按回報與風險收窄入門名單",
    "Minimum period return (%)": "最低期內回報（%）",
    "Maximum annualized volatility (%)": "最高年率化波幅（%）",
    "Sort by": "排序",
    "Symbols that match: **{n}**": "符合條件的代碼：**{n}**",
    "Download screener CSV": "下載選股結果 CSV",
    "**What the numbers mean:** period return uses the first and last valid close in the window; "
    "annualized volatility is the daily-return standard deviation × √252; "
    "max drawdown is the worst drop from a peak close.":
        "**數字含義：**期內回報用區間內首個及最後一個有效收市價；"
        "年率化波幅為每日回報標準差 × √252；"
        "最大回撤是由高位收市價計起的最大跌幅。",
    "Compare return and volatility": "比較回報與波幅",
    "Symbols to compare": "比較代碼",
    "Up to about eight names keeps the chart readable.": "選約八隻以內，圖表較易閱讀。",
    "Pick at least one symbol.": "請至少選一隻代碼。",
    "No history for those symbols in this window.": "此區間沒有這些代碼的歷史數據。",
    "Rebased performance · {period}": "還原表現 · {period}",
    "Date": "日期",
    "Rebased (start = 100)": "還原（起始＝100）",
    "Rebased level (start of window = 100)": "還原水平（區間起始＝100）",
    "This is not the share price. Each series is rebased to 100 at the start of the window so you can compare percentage paths.":
        "這不是股價。每條序列在區間開始時還原為100，方便比較百分比走勢。",
    "Return vs risk": "回報對風險",
    "Past return and volatility describe history. They are not a forecast.":
        "過往回報及波幅只描述歷史，並非預測。",
    "Symbol": "代碼",
    "Custom symbol": "自訂代碼",
    "History window": "歷史區間",
    "Loading this symbol…": "正在載入此代碼…",
    "Yahoo did not return history for this symbol.": "Yahoo 未有傳回此代碼的歷史數據。",
    "Last close": "最新收市",
    "Period return": "期內回報",
    "Ann. volatility": "年率化波幅",
    "Max drawdown": "最大回撤",
    "Daily OHLC candles. Weekends and holidays are hidden. Green = close ≥ open. Scale is zoomed to this window.":
        "每日開市／最高／最低／收市 K線。週末及假期已隱藏。綠色＝收市 ≥ 開市。縱軸已放大至此區間。",
    "Add to watchlist": "加入自選",
    "Open live quotes": "開啟實時報價",
    "Optional Yahoo fundamentals (often incomplete)": "Yahoo 基本面（往往不完整，可選）",
    "Reading fundamentals…": "正在讀取基本面…",
    "Market cap": "市值",
    "P/E (TTM)": "市盈率（TTM）",
    "Forward P/E": "預測市盈率",
    "Price / book": "市賬率",
    "Revenue growth": "營業額增長",
    "Profit margin": "溢利率",
    "Return on equity": "股本回報率",
    "Revenue": "營業額",
    "Free cash flow": "自由現金流",
    "52-week high": "52週最高",
    "52-week low": "52週最低",
    "Field": "項目",
    "Value": "數值",
    "Yahoo did not return fundamentals. Price and volume still work.":
        "Yahoo 未有傳回基本面。價格及成交量仍可使用。",
    "Confirm anything important in company filings. Yahoo fields vary by name and update schedule.":
        "重要資料請以公司披露文件核實。Yahoo 欄位因股份而異，更新時間亦不固定。",
    "Top 15 in this window": "此區間表現首15",
    "Period return": "期內回報",
    "Group monthly returns (0% = unchanged · equal-weighted inside each group)":
        "分類每月回報（0%＝不變 · 分類內平均加權）",
    "Month": "月份",
    "Monthly %": "每月%",
    "Group: %{y}<br>Month: %{x}<br>Avg return: %{z:.2f}%<extra></extra>":
        "分類：%{y}<br>月份：%{x}<br>平均回報：%{z:.2f}%<extra></extra>",
})

# ---------------------------------------------------------------------------
# Live quotes
# ---------------------------------------------------------------------------
ZH.update({
    "This is a classroom feed, not an execution quote.": "這是課堂行情，並非可執行報價。",
    "Bar size": "K線週期",
    "1 min": "1分鐘",
    "5 min": "5分鐘",
    "15 min": "15分鐘",
    "30 min": "30分鐘",
    "60 min": "60分鐘",
    "Auto refresh": "自動重新整理",
    "Manual": "手動",
    "Every 15s": "每15秒",
    "Every 30s": "每30秒",
    "Every 60s": "每60秒",
    "Include pre/post": "包括盤前／盤後",
    "↻ Refresh now": "↻ 立即重新整理",
    "Also watch (keep to six names to limit requests)": "同時監察（最多六隻，以免過多請求）",
    "Each row is the latest returned minute bar, not a time-and-sales print.":
        "每列是最新傳回的分鐘K線，並非逐筆成交。",
    "Refresh is how often this app asks again. It is not a promise of a live or 15-minute-delayed feed. "
    "Yahoo / yfinance can lag, skip bars, or throttle.":
        "重新整理只表示本應用再次請求的頻率，並不保證實時或延遲15分鐘行情。"
        "Yahoo / yfinance 可能滯後、缺K線或限流。",
    "New York time: {now} · {session} · auto refresh: {refresh}. "
    "The session label does not check exchange holidays.":
        "紐約時間：{now} · {session} · 自動重新整理：{refresh}。"
        "交易時段標籤並不核對交易所假期。",
    "Could not load minute bars. Network, Yahoo, or rate limits are the usual causes.":
        "未能載入分鐘K線。常見原因是網絡、Yahoo 或限流。",
    "Technical error": "技術錯誤",
    "{symbol} did not return {interval} bars. "
    "If the US session is closed, wait for the next trading day, or turn off pre/post and retry.":
        "{symbol} 未有傳回 {interval} K線。"
        "若美股已休市，請待下一個交易日，或關閉盤前／盤後後重試。",
    "Latest bar timestamp is slightly ahead of this clock; check again on the next refresh":
        "最新K線時間略早於本機時鐘；請待下次重新整理再看",
    "Latest bar timestamp is close to now (not a live-data guarantee)":
        "最新K線時間接近現在（並非實時數據保證）",
    "Latest bar looks stale; the session may be closed or the feed may have paused":
        "最新K線看似過時；可能已休市或行情暫停",
    "{status} · bar time {bar_time} · about {age:.1f} minutes from this clock.":
        "{status} · K線時間 {bar_time} · 距本機時鐘約 {age:.1f} 分鐘。",
    "Last returned price": "最新傳回價格",
    "Close of the minute bar, not a trade print.": "分鐘K線收市價，並非逐筆成交價。",
    "Vs previous bar": "對上一根K線",
    "Bar volume": "K線成交量",
    "Bars returned": "已傳回K線數",
    "Intraday OHLC candles including pre/post-market hours. ":
        "即市開市／最高／最低／收市 K線，包括盤前／盤後。",
    "Intraday OHLC candles on regular US hours only (nights hidden). ":
        "即市開市／最高／最低／收市 K線，只顯示美股正常交易時段（夜市已隱藏）。",
    "Green = that bar closed ≥ open. This is a classroom feed, not an exchange plot.":
        "綠色＝該根K線收市 ≥ 開市。這是課堂行情，並非交易所圖表。",
    "Latest minute rows": "最新分鐘數據",
    "Download minute CSV": "下載分鐘 CSV",
    "Watchlist bars": "自選K線",
    "Pick at least one extra symbol above.": "請在上方至少再選一隻代碼。",
    "No data": "沒有數據",
    "Fresh timestamp": "時間較新",
    "Check update status": "請核對更新狀態",
    "Request failed": "請求失敗",
    "Bar chg (%)": "K線升跌幅（%）",
    "Bar time (ET)": "K線時間（美東）",
    "Age (min)": "時差（分鐘）",
    "Status": "狀態",
    "Age is only the gap between the bar timestamp and this clock, not the true exchange-to-screen delay.":
        "時差只是K線時間與本機時鐘的差距，並非真正的交易所至畫面延遲。",
})

# ---------------------------------------------------------------------------
# Footer, methods, learning launcher
# ---------------------------------------------------------------------------
ZH.update({
    "StockScope · classroom prototype · verify definitions and data rights yourself. "
    "This tool is not investment advice.":
        "StockScope · 課堂原型 · 請自行核實定義及數據權利。本工具並不構成投資建議。",
    "Your study path": "你的學習路徑",
    "Build your market knowledge, one lesson at a time.": "一課一課建立市場知識。",
    "{done} of 8 lessons completed": "已完成 8 課中的 {done} 課",
    "Your progress is saved in this browser session.": "進度保存在今次瀏覽器工作階段。",
    "Study path": "學習路徑",
    "Open your study path": "開啟學習路徑",
    "Back to markets": "返回市場",
    "Start here": "由這裏開始",
    "Data & methods": "數據與方法",
    "10–12 min": "10–12分鐘",
    "8–10 min": "8–10分鐘",
    "15–25 min": "15–25分鐘",
    "25–35 min": "25–35分鐘",
    "15–20 min": "15–20分鐘",
    "6–8 min": "6–8分鐘",
    "24 questions": "24題",
    "Sources & downloads": "來源與下載",
    "Learning Home": "學習主頁",
    "01 Stock Market Basics": "01 股票市場基礎",
    "02 Reading Stock Charts": "02 閱讀股票圖表",
    "02A Candlestick Patterns": "02A K線形態",
    "02B Technical Indicators": "02B 技術指標",
    "03 How Orders Work": "03 買賣盤如何運作",
    "04 Researching a Company": "04 研究一間公司",
    "05 Why Stock Prices Move": "05 股價為何變動",
    "06 Risk & Investor Protection": "06 風險與投資者保障",
    "Final Quiz": "綜合測驗",
    "Data & Methods": "數據與方法",
    "Stock Market Basics": "股票市場基礎",
    "Reading Stock Charts": "閱讀股票圖表",
    "Candlestick Patterns": "K線形態",
    "Technical Indicators": "技術指標",
    "How Orders Work": "買賣盤如何運作",
    "Researching a Company": "研究一間公司",
    "Why Stock Prices Move": "股價為何變動",
    "Risk & Investor Protection": "風險與投資者保障",
})

# ---------------------------------------------------------------------------
# Chart help
# ---------------------------------------------------------------------------
ZH.update({
    "How to read this chart": "如何閱讀此圖表",
    "Price chart: line": "價格圖：線圖",
    "Price chart: candles and volume": "價格圖：K線及成交量",
    "Price chart: area": "價格圖：面積圖",
    "Price chart: baseline": "價格圖：基準線",
    "Group monthly returns": "分類每月回報",
    "Top performers in this window": "此區間表現領先",
    "Daily movers: highest changes": "當日升跌：升幅最大",
    "Daily movers: lowest changes": "當日升跌：跌幅最大",
    "Trading volume leaders": "成交量領先",
    "Compare performance: everyone starts at 100": "比較表現：全部由100起計",
    "Return versus price swings": "回報對價格上落",
    "Intraday candles: one trading day": "即市K線：一個交易日",
    "Historical daily candles": "歷史日K線",
    "MADE-UP EXAMPLE · Follow the drawing notes: 1 → 2 → 3.":
        "虛構例子 · 請按圖註 1 → 2 → 3 閱讀。",
    "Annotated example. {summary} Follow the three numbered drawing notes.":
        "註解例子。{summary} 請跟從三個編號圖註。",
    "Read more · step-by-step explanation": "閱讀更多 · 逐步說明",
    "What am I looking at?": "我在看甚麼？",
    "How to read it": "如何閱讀",
    "A simple example": "簡單例子",
    "What can I learn?": "可以學到甚麼？",
    "Keep in mind": "請記住",
    "Want to learn more?": "想學多一點？",
    "Lesson {lesson} →": "課堂 {lesson} →",
    "Open Lesson {lesson}": "開啟課堂 {lesson}",
    "Close with ×, press Esc, or click outside the panel to return to your chart.":
        "按 ×、Esc，或點擊面板外，即可返回圖表。",
    "How to read: {title}": "如何閱讀：{title}",
    "**Bars underneath:** when volume is available, these count shares traded in each time block. Taller means more shares traded. Green/red compares that block's close with its open, rather than the whole line's reference. Index volume can be missing or zero.":
        "**下方柱狀：**有成交量時，這些柱代表每個時段成交的股數。越高代表成交越多。綠／紅是比較該時段收市與開市，而非整條線的參考價。指數成交量可以缺失或為零。",
    "Explore prices, timeframes and volume, one step at a time.": "逐步認識價格、週期及成交量。",
    "Learn to recognize candle shapes and read them in context.": "學習辨認K線形態，並在市況中閱讀。",
    "Build confidence reading prices, timeframes and volume.": "建立閱讀價格、週期及成交量的信心。",
    "Learn what chart values and price changes tell you.": "了解圖表數字及價格變動說明甚麼。",
    "Understand percentage returns and how market groups fit together.": "理解百分比回報，以及市場分類如何組成。",
    "Learn how returns help compare stocks over the same period.": "學習如何用回報在同一期間比較股票。",
    "Explore news, expectations and other reasons prices change.": "認識消息、預期及其他令價格變動的原因。",
    "Explore why prices fall and what evidence to check next.": "認識價格下跌的原因，以及下一步應核對甚麼證據。",
    "Learn what trading volume shows alongside price.": "了解成交量在價格以外說明甚麼。",
    "Understand returns, benchmarks and percentage comparisons.": "理解回報、基準及百分比比較。",
    "Explore different kinds of risk and ways to recognize them.": "認識不同風險，以及如何辨認。",
    "Read candle bodies and wicks, then explore common patterns.": "閱讀K線實體及影線，再認識常見形態。",
    "Explore candle structures, trend context and confirmation.": "認識K線結構、趨勢背景及確認。",
})

ZH.update({
    "This line shows how one stock's price, or one index's level, changed over time. An index is a score that follows a group of stocks, rather than a share you can buy directly.":
        "這條線顯示一隻股票的價格，或一隻指數的點位，如何隨時間變動。指數是追蹤一組股票的分數，並不是可以直接買入的股份。",
    "Read from left to right: earlier times are on the left, later times on the right. The numbers on the side show the price or index level.":
        "由左至右閱讀：較早時間在左，較後時間在右。旁邊數字是價格或指數點位。",
    "A rising section means the value increased during that part of the chart. A falling section means it decreased. Hover over the line to read a value and time.":
        "上升段表示該段時間數值上升；下跌段表示下跌。把游標移到線上可看到數值及時間。",
    "The whole line's green/red colour compares its latest value with the previous close when available, otherwise the first value shown. A red line can still have rising sections.":
        "整條線的綠／紅，是比較最新值與前收（若有），否則與圖上第一個值比較。紅線仍然可以有上升段。",
    "1D means one trading day; 5D means five trading days; 1M means one month; 6M means six months; 1Y means one year. All Time uses the available history.":
        "1D 是一個交易日；5D 是五個交易日；1M 是一個月；6M 是六個月；1Y 是一年。「全部」使用可取得的歷史。",
    "A stock moves from $100 on the left to $110 on the right. Its price rose $10, or 10%, during that window. An index moving from 7,000 to 7,070 rose 70 points, or 1%.":
        "一隻股票由左面 100 美元升至右面 110 美元，期內升了 10 美元，即 10%。指數由 7,000 點升至 7,070 點，即升 70 點或 1%。",
    "Spot the overall direction, turning points, and when larger moves happened. Use the numbers as well as the shape.":
        "找出整體方向、轉折點，以及較大升跌出現的時間。數字與形態都要看。",
    "The vertical scale is zoomed in, so a small change can look large. The change beside the chart heading is against the previous close, which can differ from the change across your selected window.":
        "縱軸已放大，細小變動看起來可以很大。圖表標題旁的升跌是對比前收，可能與所選區間的升跌不同。",
    "Each candle summarises prices during one time block. This could be five minutes, one day, or one week, depending on the selected range.":
        "每根K線總結一個時段的價格。可以是五分鐘、一日或一週，視乎所選週期。",
    "Read the time along the bottom and the price or index level on the side. Hover over a candle to see its four numbers.":
        "底部是時間，旁邊是價格或指數點位。把游標移到K線上可看到四個數字。",
    "Open is the price at the start of the block. Close is the price at its end. High is the highest price reached; Low is the lowest.":
        "開市是時段開始時的價格，收市是結束時的價格。最高是期間最高價；最低是期間最低價。",
    "The thick body runs between open and close. The thin lines, called wicks, reach the high and low.":
        "粗的實體連接開市與收市。幼線稱為影線，伸延至最高及最低。",
    "Green means the close was at least as high as the open. Red means it was lower. This compares the start and end of that candle, not necessarily the previous day.":
        "綠色表示收市不低於開市；紅色表示收市低於開市。這是比較該根K線的開與收，不一定是對比前一日。",
    "When available, bars below the candles show volume: the number of shares traded in each block. Taller bars mean more shares changed hands.":
        "若有數據，K線下方的柱是成交量：每個時段成交的股數。柱越高，代表轉手股數越多。",
    "A candle opens at $100, reaches a high of $105 and a low of $98, then closes at $103. Its body is green, from $100 to $103; its wicks reach $98 and $105.":
        "一根K線開市 100 美元，最高 105 美元，最低 98 美元，收市 103 美元。實體為綠色，由 100 至 103 美元；影線伸至 98 及 105 美元。",
    "See both the direction and the range of movement inside each time block. Compare nearby volume bars to see when trading was busier.":
        "同時看每個時段的方向及上落幅度。比較附近成交量柱，可知何時交投較活躍。",
    "A green candle can still be below yesterday's close. A large candle or busy volume bar does not tell you what happens next. Index values are points, not a stock's dollar price; index volume can be missing or zero.":
        "綠色K線仍可以低於昨日收市。大K線或高成交量並不告訴你下一步會怎樣。指數以點計，不是股票美元價；指數成交量可以缺失或為零。",
    "This is a price line with the space beneath it shaded. The top edge of the shaded area is the value to read.":
        "這是一條價格線，下方有陰影。陰影的上沿才是要讀的數值。",
    "Follow the top edge from left to right to see how the price or index level changed. Read its value using the scale on the side.":
        "沿上沿由左至右看價格或指數如何變動。用旁邊的刻度讀數。",
    "The shading makes the shape easier to see. It does not show how many shares were bought or how much money entered the market.":
        "陰影只是方便看出形態，並不代表買了多少股或有多少資金入市。",
    "Green/red compares the latest value with the previous close when available, otherwise the first value in this window. Hover to see an exact value and time.":
        "綠／紅是比較最新值與前收（若有），否則與本區間第一個值比較。把游標移上去可看精確數值及時間。",
    "If the top edge rises from $50 to $55, the stock rose $5, or 10%, across those two points. A larger shaded area does not mean more money was invested.":
        "若上沿由 50 美元升至 55 美元，股票在這兩點之間升了 5 美元，即 10%。陰影面積較大，並不代表投入了更多資金。",
    "Quickly see the overall direction and periods of larger price movement.":
        "快速看出整體方向，以及價格上落較大的時段。",
    "The scale is zoomed in rather than starting at zero. Compare the numbers, not the amount of shaded space. Historical movement does not predict the next move.":
        "刻度已放大，並非由零起計。請比較數字，而非陰影面積。歷史走勢並不能預測下一步。",
    "This view compares the price with a reference level, called the baseline. Here that is the previous close when available, otherwise the first price in this window.":
        "此視圖把價格與一條參考水平（基準線）比較。這裏的基準線是前收（若有），否則是本區間第一個價格。",
    "Find the horizontal baseline. Green sections are above it; red sections are below it.":
        "找出橫向基準線。綠色在線上，紅色在線下。",
    "Read time along the bottom and price or index points on the side. Hover to check exact values.":
        "底部是時間，旁邊是價格或指數點位。把游標移上去核對精確數值。",
    "Crossing the baseline only means the value moved from one side of this reference to the other. It is not a buy or sell instruction.":
        "穿越基準線只表示數值由參考的一邊走到另一邊，並不是買入或賣出指示。",
    "Yesterday's close was $100. A price of $102 appears above the baseline in green; $98 appears below it in red. Moving from $98 to $99 is a rise, even though both values remain red.":
        "昨日收市為 100 美元。102 美元在基準線之上顯示綠色；98 美元在線下顯示紅色。由 98 升至 99 仍是上升，即使兩點都保持紅色。",
    "See when the price was above or below the reference and how far it moved away.":
        "看出價格何時高於或低於參考，以及偏離多遠。",
    "The baseline can be outside the visible price range. The reference is not a guaranteed fair price or a level the stock must return to.":
        "基準線可以在可見價格範圍之外。參考價並非保證的合理價，股票也不一定會回到該水平。",
})

ZH.update({
    "This colour grid compares groups of stocks month by month. A return is the percentage change in value over a period.":
        "這張顏色網格按月比較各類股票。回報是一段時間內價值的百分比變動。",
    "Choose a group from the labels down the left, then a month along the bottom. Their meeting point is one coloured cell.":
        "由左邊標籤選一個分類，再由底部選一個月份。相交的一格就是一個顏色格。",
    "Green means an average gain; red means an average loss. Colours near the middle of the colour scale mean a smaller change near zero. Use the colour key and hover for the exact percentage.":
        "綠色代表平均上升；紅色代表平均下跌。接近色階中間的顏色表示接近零的較小變動。請看色階，並把游標移上去看精確百分比。",
    "Each cell is the simple average of available stock returns in that group: each included stock counts equally. The benchmark row contains funds that follow the wider market.":
        "每一格是該分類內可用股票回報的簡單平均：每隻計入的股票權重相同。基準列是跟蹤大市的基金。",
    "Two stocks in a group return +10% and −2% in a month. Their average is +4%, so that group's cell shows a 4% gain for that month. It does not mean every stock gained 4%.":
        "同一分類兩隻股票某月分別錄得 +10% 及 −2%。平均為 +4%，該格便顯示該月升 4%。這不代表每隻股票都升了 4%。",
    "Compare which groups rose or fell in the same month, and whether a group's results changed from month to month.":
        "比較同一個月哪些分類升或跌，以及同一分類是否每月結果不同。",
    "A monthly percentage is not the whole-window return; the latest month may still be in progress. These are this app's stock groups, not official sector indices. Missing data is not a zero return.":
        "每月百分比不是整個區間的回報；最近一個月可能尚未完結。這些是本應用的股票分類，並非官方行業指數。缺失數據並不代表零回報。",
    "These bars rank up to 15 stocks or funds by their percentage price change over the selected look-back window.":
        "這些柱按所選回看區間的價格百分比變動，排列最多15隻股票或基金。",
    "The short names on the side are ticker symbols: for example, AAPL means Apple. The bottom scale shows percentage change.":
        "旁邊短名是股份代號：例如 AAPL 即蘋果。底部刻度是百分比變動。",
    "A bar to the right of zero is a gain and is green. A bar to the left is a loss and is red. Compare lengths, then hover for the exact result.":
        "零的右邊是升幅，顯示綠色；左邊是跌幅，顯示紅色。先比較長度，再把游標移上去看精確結果。",
    "Check the selected window first: a one-month result and a one-year result describe different periods.":
        "先核對所選區間：一個月與一年的結果描述的是不同時段。",
    "A +20% bar means a price rose from $100 to $120 over that window. A +5% bar means $100 became $105. This does not mean the first stock costs more per share.":
        "+20% 的柱表示該區間價格由 100 美元升至 120 美元；+5% 表示 100 美元變成 105 美元。這不代表第一隻股票的每股價格較高。",
    "See which names in the displayed list had the highest returns during the same window.":
        "看出顯示名單中，同一區間回報最高的代碼。",
    "Top means highest in the available list, not guaranteed profit. If every result is negative, even the top names can show losses. A high past return is not a forecast.":
        "「領先」只是在現有名單中最高，並非保證獲利。若全部結果都是負數，領先者也可以是虧損。過往高回報並非預測。",
    "This chart shows up to 10 stocks with the highest latest daily percentage changes in the app's starter list.":
        "此圖顯示入門名單中，最新每日升跌幅最高的最多10隻股票。",
    "Each row is a stock, identified by its ticker symbol. The percentage compares its latest daily close with its previous trading day's close.":
        "每一列是一隻股票，以股份代號識別。百分比是比較最新每日收市與上一個交易日收市。",
    "Green/right of zero means a rise; red/left of zero means a fall. Hover to read the exact percentage.":
        "綠色／零的右邊是上升；紅色／零的左邊是下跌。把游標移上去讀精確百分比。",
    "These are daily changes, even when the page's look-back window is one year. Check the page's data date.":
        "即使頁面回看區間是一年，這些仍是每日升跌。請核對頁面的數據日期。",
    "A stock closes at $50, then $51 the next trading day. Its daily change is +2%. That is different from its return over the whole year.":
        "一隻股票收市 50 美元，下一個交易日收市 51 美元，當日升跌為 +2%。這與全年回報不同。",
    "Find stocks with the strongest latest daily changes in this list, then investigate what happened.":
        "找出此名單中最新每日升跌最大的股票，再查發生了甚麼事。",
    "Highest is a ranking, not a promise that all the bars are positive. A move does not explain its cause or predict tomorrow's price.":
        "「最高」只是排名，並不保證所有柱都是正數。升跌並不解釋原因，也不能預測明日價格。",
    "This chart shows up to 10 stocks with the lowest latest daily percentage changes in the app's starter list.":
        "此圖顯示入門名單中，最新每日升跌幅最低的最多10隻股票。",
    "Read the ticker symbol on the side and the percentage change on the bottom. The comparison is with the previous trading day's close.":
        "旁邊是股份代號，底部是百分比變動。比較基準是上一個交易日收市。",
    "A red bar to the left of zero is a loss. A green bar to the right is a gain. Hover to see the exact number.":
        "零左邊的紅柱是下跌；右邊的綠柱是上升。把游標移上去看精確數字。",
    "Lowest means the weakest changes within this list. On a strong day, a stock can be in this ranking while still showing a small gain.":
        "「最低」是此名單內最弱的變動。在升市日子，上榜股份仍可以錄得小幅上升。",
    "A price falls from $80 to $76 between daily closes. It lost $4, which is 5% of $80, so its bar is −5%.":
        "每日收市由 80 美元跌至 76 美元，跌了 4 美元，即 80 美元的 5%，柱便是 −5%。",
    "Spot stocks with weaker daily results and compare how large their moves were.":
        "找出當日較弱的股票，並比較其升跌幅度。",
    "A fall does not automatically mean a stock is cheap, or that it must bounce back. This chart covers the starter list rather than every stock in the market.":
        "下跌並不自動代表股票便宜，也不代表一定反彈。此圖只覆蓋入門名單，並非市場所有股票。",
    "Volume counts the number of shares traded. These bars show the busiest stocks in the starter list's latest available daily session.":
        "成交量計算成交股數。這些柱顯示入門名單在最近一個可取得的每日交易時段交投最活躍的股票。",
    "Read the ticker on the side. A longer bar means more shares traded. On the scale, k means thousand and M means million.":
        "旁邊是股份代號。柱越長代表成交股數越多。刻度上 k 是千，M 是百萬。",
    "Here the colour shows the latest daily price change: green for a rise or no change, red for a fall. The bar's length shows share count, not price change.":
        "顏色顯示最新每日價格升跌：綠色為升或平，紅色為跌。柱的長度是股數，不是價格變動。",
    "Hover over a bar for its share count. Every trade has both a buyer and a seller.":
        "把游標移到柱上看股數。每宗成交都有買家也有賣家。",
    "A volume of 2M means 2 million shares changed hands. It does not mean $2 million was invested, or that there were 2 million different investors.":
        "成交量 2M 代表 200 萬股轉手。這不代表投資了 200 萬美元，也不代表有 200 萬名不同投資者。",
    "See which names attracted more trading activity in the latest session.":
        "看出最近一個交易時段交投較多的代碼。",
    "Busy trading alone does not show whether a price will rise. Large and small companies naturally trade different share counts, and a session still in progress has an incomplete total.":
        "交投活躍本身並不說明價格會否上升。大小公司成交股數本來不同；若時段尚未完結，總數也不完整。",
    "Each line is a stock, fund or index reset to 100 at its first available date in the selected window. This makes percentage changes easier to compare even when original prices differ.":
        "每條線是一隻股票、基金或指數，在所選區間第一個可取得日期還原為100。即使原價不同，也較易比較百分比變動。",
    "Read dates along the bottom. Match each line's colour to the name in the legend, then read the level on the side.":
        "底部是日期。用圖例顏色對應名稱，再讀旁邊的水平。",
    "100 is the starting point. Above 100 means a gain since that start; below 100 means a loss. The dashed line marks 100.":
        "100 是起點。高於 100 表示由該日起計有升幅；低於 100 表示有跌幅。虛線標示 100。",
    "Subtract 100 from a level to get the percentage change from that series' start. Hover over a date to compare the lines there.":
        "水平減 100 即是該序列由起點計的百分比變動。把游標移到某一日期，可比較當日各線。",
    "Imagine each line began as $100: a level of 120 means a 20% gain; 90 means a 10% loss. A stock at 120 on this chart does not necessarily have a $120 share price.":
        "假設每條線由 100 美元開始：120 代表升 20%；90 代表跌 10%。圖上 120 並不一定代表股價是 120 美元。",
    "Compare gains and losses and how smooth or bumpy each path was. Two lines can end together but have very different journeys.":
        "比較升跌，以及每條路徑是平穩還是上落大。兩條線可以同期結束，過程卻很不同。",
    "The result depends on the starting date and available data. The chart uses adjusted historical prices where supplied; it does not include your fees or taxes. Past winners can become future losers.":
        "結果取決於起始日期及可取得數據。圖表在有提供時使用經調整歷史價；並未計入你的費用或稅項。過往贏家可以變成未來輸家。",
    "Each dot is one selected stock or fund. It combines its past return with how much its daily returns moved around, called volatility.":
        "每一點是一隻已選股票或基金。它把過往回報，與每日回報上落幅度（稱為波幅）放在一起。",
    "Up/down shows the total return over your selected window. Above zero means a gain; below zero means a loss.":
        "上下顯示所選區間的總回報。零以上是升；零以下是跌。",
    "Left/right shows annualized volatility: daily price-change variability expressed on a common yearly scale. Farther right means more variable daily returns in this history.":
        "左右顯示年率化波幅：把每日價格變動的上落，用同一年化尺度表達。越右代表這段歷史中每日回報越不穩定。",
    "Read the ticker beside a dot to identify it. Colours identify groups, not good or bad investments. Hover for more details.":
        "點旁的股份代號用作識別。顏色代表分類，不是好或壞投資。把游標移上去看更多詳情。",
    "Max drawdown in the hover details means the largest fall from an earlier high within the window. It is different from volatility.":
        "游標詳情中的最大回撤，是區間內由較早高位計起的最大跌幅。這與波幅不同。",
    "A dot at 20 on the bottom and +10 on the side had 20% annualized volatility and gained 10% over the selected window. Another dot at 40 and +5 had more variable daily returns but a smaller total gain in that history.":
        "底部 20、旁邊 +10 的點，年率化波幅為 20%，所選區間升了 10%。另一點在 40 及 +5，每日回報上落較大，但該段歷史總升幅較小。",
    "Compare the return achieved with the amount of price movement along the way, rather than looking at gains alone.":
        "把所取得的回報，與過程中的價格上落一併比較，不要只看升幅。",
    "20% volatility is not a 20% chance of losing money, a predicted 20% loss, or a limit on losses. This chart does not measure every kind of risk or predict future returns.":
        "20% 波幅不是有 20% 機會虧錢，也不是預測會虧 20%，更不是虧損上限。此圖並不量度所有風險，也不能預測未來回報。",
    "Intraday means within a trading day. Each candle summarises one block of time, such as one minute or five minutes, set by Bar size.":
        "即市是指同一個交易日之內。每根K線總結一個時段，例如1分鐘或5分鐘，由「K線週期」設定。",
    "Time runs left to right in New York time. The side scale shows price, or index points for an index. Hover to see open, high, low and close.":
        "時間由左至右，以紐約時間顯示。旁邊刻度是價格，指數則是點。把游標移上去看開市、最高、最低及收市。",
    "Open is the start of a block, close its end, high its highest value and low its lowest. The body connects open and close; thin wicks show the extremes.":
        "開市是時段開始，收市是結束，最高是期間最高，最低是期間最低。實體連接開與收；幼影線顯示極端。",
    "Green means close was at least open; red means close was below open. Bars below show shares traded in the same block when volume is available.":
        "綠色表示收市不低於開市；紅色表示收市低於開市。下方柱在有成交量時顯示同一時段成交股數。",
    "Vs previous bar compares the latest block's close with the block before it. Include pre/post adds trading before and after regular US hours. Refresh asks for another data update.":
        "「對上一根K線」比較最新時段收市與前一時段。包括盤前／盤後會加入美股正常時段以外的交易。重新整理會再請求一次數據。",
    "With 5 min selected, one candle opens at $100, reaches $102, falls to $99 and ends at $101. It is green. If the previous candle closed at $100, Vs previous bar is +1%.":
        "選5分鐘時，一根K線開市 100 美元，最高 102 美元，最低 99 美元，收市 101 美元，顯示綠色。若上一根收市 100 美元，「對上一根K線」為 +1%。",
    "See how the day unfolded, when prices moved more, and when trading was busier.":
        "看出當日如何展開、價格何時上落較大，以及何時交投較活躍。",
    "The newest candle may still be forming. Refresh does not guarantee a real-time feed. Zero or missing index volume can mean no volume was supplied; it does not prove that no underlying stocks traded.":
        "最新一根K線可能仍在形成。重新整理並不保證實時行情。指數成交量為零或缺失，可能只是沒有提供成交量，並不證明成分股沒有成交。",
    "This chart shows one selected stock or index over the History window. Each candle summarises one trading day.":
        "此圖顯示所選股票或指數在歷史區間的走勢。每根K線總結一個交易日。",
    "Read dates at the bottom and prices, or index points, on the side. Hover for the day's open, high, low and close.":
        "底部是日期，旁邊是價格或指數點位。把游標移上去看當日開市、最高、最低及收市。",
    "The body connects the opening and closing values; the thin wicks reach the day's high and low. Green means close was at least open, red means it was lower.":
        "實體連接開市與收市；幼影線伸至當日最高及最低。綠色表示收市不低於開市，紅色表示較低。",
    "Volume bars below show shares traded that day when supplied. Taller bars mean more shares changed hands.":
        "下方成交量柱在有提供時顯示當日成交股數。柱越高，轉手股數越多。",
    "Period return above the chart compares the first and last close in this window. Volatility describes how variable daily returns were. Max drawdown is the worst fall from an earlier high in the window.":
        "圖表上方的期內回報比較本區間首個及最後收市。波幅描述每日回報上落有多大。最大回撤是區間內由較早高位計起的最大跌幅。",
    "A day's open is $100, high $106, low $97 and close $104: a green body runs from $100 to $104. Separately, if a past peak of $120 later fell to $90, that fall was a 25% drawdown.":
        "某日開市 100 美元，最高 106 美元，最低 97 美元，收市 104 美元：綠色實體由 100 至 104 美元。另外，若曾經高見 120 美元其後跌至 90 美元，該段跌幅即 25% 回撤。",
    "See the longer price history and compare its gains, daily movement and past declines.":
        "查看較長的價格歷史，並比較升幅、每日上落及過往跌幅。",
    "Historical prices can be adjusted for stock splits and dividends, so they may differ from the prices originally quoted. Index volume can be unavailable. A past drawdown is not a limit on future losses.":
        "歷史價格可因股份拆細及股息而調整，因此可能與當初報價不同。指數成交量可以無法提供。過往回撤並非未來虧損上限。",
})

# Chart example notes
ZH.update({
    "Read time across, price up the side, then compare the first and last values.":
        "橫軸看時間，縱軸看價格，再比較首尾數值。",
    "Read the top edge. The shaded space is decoration, not money or trading volume.":
        "讀上沿。陰影只是裝飾，不是資金或成交量。",
    "Colour compares price with the reference line. A price can rise while staying below it.":
        "顏色比較價格與參考線。價格可以上升，但仍低於參考線。",
    "The body shows start to finish; the thin wicks show the highest and lowest prices.":
        "實體顯示由開到收；幼影線顯示最高及最低價。",
    "One candle is one time block. Here it is five minutes, not a whole day.":
        "一根K線是一個時段。這裏是五分鐘，不是一整天。",
    "One candle is one trading day. Its colour compares that day's close with its open.":
        "一根K線是一個交易日。顏色比較當日收市與開市。",
    "Read one cell at a time: group + month + average percentage change.":
        "一次讀一格：分類 + 月份 + 平均百分比變動。",
    "The bar measures percentage change, not the stock's dollar price.":
        "柱量度的是百分比變動，不是股票美元價。",
    "These are daily percentage changes, even when your look-back window is a year.":
        "即使回看區間是一年，這些仍是每日百分比變動。",
    "A bar left of zero shows a loss. Compare the percentages, not just the colours.":
        "零左邊的柱是跌幅。請比較百分比，不要只看顏色。",
    "A longer bar means more shares traded, not more profit or more dollars invested.":
        "較長的柱代表成交股數較多，不是較多溢利或投入了更多資金。",
    "Everyone begins at 100. A level of 120 means +20%; 90 means −10%.":
        "全部由100開始。120 代表 +20%；90 代表 −10%。",
    "Read both directions: up/down is past return; left/right is how variable daily returns were.":
        "兩個方向都要看：上下是過往回報；左右是每日回報上落有多大。",
    "Price ($)": "價格（美元）",
    "Time →": "時間 →",
    "$100 reference": "100美元參考",
    "Find the": "先找出",
    "$100 reference.": "100美元參考。",
    "Above = green": "線上＝綠色",
    "Below = red": "線下＝紅色",
    "$98 → $99 rises,": "98→99美元是上升，",
    "but stays red!": "但仍是紅色！",
    "Read the top edge.": "讀上沿。",
    "Shading ≠ volume!": "陰影≠成交量！",
    "Read from earlier": "由較早",
    "to later →": "讀到較後 →",
    "Higher on the page": "頁面較高",
    "= higher price.": "＝價格較高。",
    "That's a +{change:.0f}% change.": "即是 +{change:.0f}% 變動。",
    "Start": "起點",
    "Close ${close}": "收市 ${close}",
    "Open ${open}": "開市 ${open}",
    "High ${high}": "最高 ${high}",
    "Low ${low}": "最低 ${low}",
    "Day 1": "第1日",
    "Day 2": "第2日",
    "Body = start": "實體＝由開",
    "to finish.": "到收。",
    "Thin wicks show": "幼影線顯示",
    "the high + low.": "最高 + 最低。",
    "Taller volume bar": "較高的成交量柱",
    "= more shares traded.": "＝成交股數較多。",
    "Jan": "1月",
    "Feb": "2月",
    "Mar": "3月",
    "Tech": "科技",
    "Choose a group": "選一個分類",
    "+ a month.": "+ 一個月。",
    "Green = up": "綠色＝升",
    "Red = down": "紅色＝跌",
    "(+10% − 2%) ÷ 2": "(+10% − 2%) ÷ 2",
    "= +4% group average": "＝+4% 分類平均",
    "One cell = one group, one month": "一格＝一個分類、一個月",
    "Stock {letter}": "股票 {letter}",
    "Shares traded (M = million)": "成交股數（M＝百萬）",
    "Price change (%)": "價格變動（%）",
    "2M = 2m shares": "2M＝200萬股",
    "NOT $2m of money.": "不是200萬美元。",
    "Longer = more": "越長＝越多",
    "shares traded.": "成交股數。",
    "$100 → $120": "100→120美元",
    "means +20%.": "即 +20%。",
    "Longer = bigger": "越長＝越大",
    "percentage change.": "百分比變動。",
    "$50 → $51": "50→51美元",
    "means +2% today.": "即今日 +2%。",
    "Compare daily": "比較每日",
    "percentage moves.": "百分比升跌。",
    "$80 → $76": "80→76美元",
    "means −5% today.": "即今日 −5%。",
    "Left of zero": "零的左邊",
    "= a price fall.": "＝價格下跌。",
    "Each row is": "每一列是",
    "one stock.": "一隻股票。",
    "Starting level = 100": "起始水平＝100",
    "Start together": "一齊由",
    "at 100.": "100開始。",
    "120 means +20%": "120 即 +20%",
    "since the start.": "由起點計。",
    "90 means −10%.": "90 即 −10%。",
    "Not a share price!": "不是股價！",
    "Past return (%)": "過往回報（%）",
    "Annualized volatility (%)": "年率化波幅（%）",
    "Up / down": "上／下",
    "= past return.": "＝過往回報。",
    "Further right": "越向右",
    "= bigger swings.": "＝上落越大。",
    "A: 20% volatility": "A：20% 波幅",
    "+10% past return": "+10% 過往回報",
    "A LITTLE CHART FIELD NOTE": "圖表閱讀小筆記",
    "Made-up numbers · learn the picture, not a prediction": "虛構數字 · 學看圖，不是預測",
    "Fictional figures. {summary} Follow notes 1, 2 and 3 and their arrows.":
        "虛構數字。{summary} 請跟從註 1、2、3 及其箭嘴。",
    "Annotated teaching example: {topic}": "註解教學例子：{topic}",
})

# ---------------------------------------------------------------------------
# Learn chrome and lesson titles
# ---------------------------------------------------------------------------
ZH.update({
    "STOCKSCOPE LEARN · BEGINNER STOCK ACADEMY": "STOCKSCOPE 學習 · 股票入門學堂",
    "STOCKSCOPE LEARN · START HERE": "STOCKSCOPE 學習 · 由這裏開始",
    "LESSON 01 · THE BASICS": "第01課 · 基礎",
    "LESSON 02 · READ THE CHART": "第02課 · 閱讀圖表",
    "LESSON 03 · HOW TRADING WORKS": "第03課 · 交易如何運作",
    "LESSON 05 · WHAT MOVES PRICES": "第05課 · 價格為何變動",
    "LESSON 06 · RISK & INVESTOR PROTECTION": "第06課 · 風險與投資者保障",
    "FINAL ASSESSMENT · BEGINNER PATHWAY": "綜合評估 · 入門路徑",
    "DATA NOTES · TRANSPARENCY": "數據說明 · 透明度",
    "Learn · Market Basics": "學習 · 市場基礎",
    "← Hide study path": "← 隱藏學習路徑",
    "☰ Show study path": "☰ 顯示學習路徑",
    "Navigation": "導航",
    "Course progress": "課程進度",
    "Completed {pct}%": "已完成 {pct}%",
    "Knowledge checks passed at least once": "知識檢查至少通過一次",
    "{n}/{total} lessons passed": "{n}/{total} 課已通過",
    "Data sources": "數據來源",
    "Yahoo Finance / yfinance (prototype)": "Yahoo Finance / yfinance（原型）",
    "Choose a history window on each chart page.": "每個圖表頁可選擇歷史區間。",
    "For learning; not investment advice.": "供學習用；並不構成投資建議。",
    "Start with the basics, learn to read charts, and understand the business behind the numbers. Choose a lesson from your study path or try the historical market challenge below.":
        "由基礎開始，學習閱讀圖表，並理解數字背後的業務。從學習路徑選一課，或試試下方的歷史市況挑戰。",
    "Read the market": "閱讀市場",
    "Explore price, volume and chart patterns. Learn what each chart can tell you and what still needs checking.":
        "認識價格、成交量及圖表形態。了解每張圖能說明甚麼，以及仍需核對甚麼。",
    "Understand a business": "理解一盤生意",
    "Discover how companies earn money and connect revenue, profit and cash flow.":
        "了解公司如何賺錢，並把營業額、溢利及現金流連起來。",
    "Think about risk": "思考風險",
    "Compare possible returns with uncertainty, verify information and protect your account.":
        "把可能回報與不確定性比較，核實資料，並保障戶口。",
    "Learning units": "學習單元",
    "{n} units": "{n} 個單元",
    "From basic concepts to investor protection": "由基本概念到投資者保障",
    "Interactive charts": "互動圖表",
    "3+ types": "3種以上",
    "Line · bar · scatter": "線圖 · 柱狀圖 · 散點圖",
    "Your progress": "你的進度",
    "Completed lessons": "已完成課堂",
    "Knowledge checks: {mastered}/{total} lessons passed at least once. You can retry. Passing a check and marking a lesson complete are separate actions.":
        "知識檢查：{mastered}/{total} 課至少通過一次。可以重試。通過檢查與標記完成是兩件獨立事情。",
    "REAL-WORLD CHALLENGE": "真實挑戰",
    "Historical Market Challenge": "歷史市況挑戰",
    "Read real historical prices, make your own judgement, then reveal what happened. This exercise does not show that indicators can reliably predict prices.":
        "閱讀真實歷史價格，自行判斷，再揭示後來發生的事。此練習並不證明指標可以可靠預測價格。",
    "Chart challenge | What happens next?": "圖表挑戰｜下一步會怎樣？",
    "Study historical candles, volume, SMA 5 / SMA 20 and MACD (12, 26, 9). Make your judgement, then reveal the next 20 trading days. Signal markers appear only after submission.":
        "研讀歷史K線、成交量、5天／20天簡單移動平均線及 MACD（12, 26, 9）。先作判斷，再揭示其後20個交易日。訊號標記只在提交後出現。",
    "Chart colours:": "圖表顏色：",
    "Green = up": "綠色＝升",
    "Red = down": "紅色＝跌",
    "Amber = SMA 5": "琥珀色＝5天簡單移動平均線",
    "Blue = SMA 20": "藍色＝20天簡單移動平均線",
    "Volume uses each candle’s colour. MACD histogram colours show positive/negative values, not the stock’s direction.":
        "成交量沿用該根K線顏色。MACD 柱狀圖顏色顯示正負值，不是股票方向。",
    "Your judgement": "你的判斷",
    "Question: Compared with the signal day's close, where will the close be 20 trading days later?":
        "問題：對比訊號日收市，20個交易日後的收市會在哪裏？",
    "Classification: above +1% = rise; below −1% = fall; −1% to +1% = little change.":
        "分類：高於 +1%＝升；低於 −1%＝跌；−1% 至 +1%＝變化不大。",
    "Choose your judgement:": "選擇你的判斷：",
    "Rise": "上升",
    "Fall": "下跌",
    "Little change": "變化不大",
    "Reveal what happened": "揭示後來如何",
    "Choose an answer before revealing the result.": "揭示結果前請先選擇答案。",
    "Try challenge 01 again": "再試挑戰01",
    "YOUR LEARNING PATH": "你的學習路徑",
    "A beginner path of {n} learning units": "共 {n} 個入門學習單元",
    "Each lesson includes concepts, examples, exploration or practice. Study in order or revisit any topic.":
        "每課包括概念、例子、探索或練習。可按順序學習，或重溫任何主題。",
    "Open lesson →": "開啟課堂 →",
    "✓ Completed": "✓ 已完成",
    "TOOLS FOR LEARNING": "學習工具",
    "Quizzes and data tools": "測驗與數據工具",
    "Review the course in the final quiz or download cleaned historical data for study.":
        "用綜合測驗重溫課程，或下載整理後的歷史數據供學習。",
    "Check your understanding of stock basics, charts, company research, returns and risk.":
        "檢查你對股票基礎、圖表、公司研究、回報及風險的理解。",
    "Start final quiz →": "開始綜合測驗 →",
    "Review data sources, definitions and limitations; export a learning dataset.":
        "查看數據來源、定義及限制；匯出學習數據集。",
    "Open Data & Methods →": "開啟數據與方法 →",
    "START HERE": "由這裏開始",
    "New to stocks? Remember these three ideas": "剛接觸股票？記住這三點",
    "Price is not value": "價格不是價值",
    "A share price quotes one unit. Comparing share prices alone does not value companies.":
        "股價報的是一股的價格。只比較股價，並不能為公司估值。",
    "Consider returns and risk together": "回報與風險要一併考慮",
    "Past gains do not guarantee future gains. Check variability, drawdowns and the time window.":
        "過往升幅不保證未來升幅。請查看上落、回撤及時間區間。",
    "Data needs context": "數據需要背景",
    "Charts describe what happened; a line alone rarely proves why.":
        "圖表描述已發生的事；單靠一條線很少能證明原因。",
    "Learning goal: ask better questions instead of memorising a supposedly guaranteed signal.":
        "學習目標：提出更好的問題，而不是背誦據說保證有效的訊號。",
    "✓ Lesson completed": "✓ 課堂已完成",
    "Mark lesson complete": "標記課堂完成",
    "Lesson marked complete.": "已標記課堂完成。",
    "Submit answer": "提交答案",
    "Check understanding": "檢查理解",
    "Choose a stock": "選擇股票",
    "Choose a stock / ETF": "選擇股票／ETF",
    "Real stock / ETF": "真實股票／ETF",
    "History range": "歷史區間",
    "Choose one indicator": "選擇一項指標",
    "Choose a company": "選擇公司",
    "Create a downloadable dataset": "建立可下載數據集",
    "Choose symbols": "選擇代碼",
    "Candles only": "只顯示K線",
    "MA | Simple Moving Average (SMA 5 / SMA 20)": "MA｜簡單移動平均線（SMA 5／SMA 20）",
    "EMA | Exponential Moving Average (EMA 12 / EMA 26)": "EMA｜指數移動平均線（EMA 12／EMA 26）",
    "Bollinger Bands (20, 2)": "保力加通道（20, 2）",
    "Support and Resistance": "支持及阻力",
    "Fibonacci Retracement": "斐波那契回撤",
    "VWAP (concept)": "VWAP（概念）",
    "Ichimoku Cloud (concept)": "一目均衡表（概念）",
    "OBV (On Balance Volume)": "OBV（能量潮）",
    "ADX (trend strength)": "ADX（趨勢強度）",
    "Stochastic": "隨機指數",
    "Choose one tool at a time. SMA, EMA, Bollinger Bands, Support and Resistance, and Fibonacci Retracement appear on the price chart. RSI, MACD, Stochastic, ADX and OBV appear below it.":
        "每次只選一項工具。SMA、EMA、保力加通道、支持及阻力、斐波那契回撤顯示在價格圖上。RSI、MACD、隨機指數、ADX及OBV顯示在下方。",
    "No market data was returned. Check your connection or try again later.":
        "未有傳回市場數據。請檢查網絡，或稍後再試。",
    "Market data could not be loaded. You can still read the lesson; check your connection or try again later to use the charts.":
        "未能載入市場數據。你仍可閱讀課堂；請檢查網絡，或稍後再試以使用圖表。",
    "Last 5 days": "最近5日",
    "Last month": "最近一個月",
    "Last 3 months": "最近3個月",
    "Last 6 months": "最近6個月",
    "Last year": "最近一年",
    "Last 5 years": "最近5年",
    "Last 10 years": "最近10年",
    "All available history": "全部可取得歷史",
})

# Lesson guide
ZH.update({
    "About 10–12 minutes": "約10–12分鐘",
    "About 8–10 minutes": "約8–10分鐘",
    "About 15–25 minutes": "約15–25分鐘",
    "About 25–35 minutes": "約25–35分鐘",
    "About 15–20 minutes": "約15–20分鐘",
    "About 6–8 minutes": "約6–8分鐘",
    "Explain share ownership, primary and secondary markets, market participants, how prices form, returns and key risks.":
        "解釋股份擁有權、一級及二級市場、市場參與者、價格如何形成、回報及主要風險。",
    "Start with why companies issue shares, then learn who participates and how stocks differ from other investments.":
        "先了解公司為何發行股份，再認識誰參與市場，以及股票與其他投資有何不同。",
    "Build number skills by calculating market capitalization, ownership percentage and a simple total return.":
        "透過計算市值、持股百分比及簡單總回報，建立數字能力。",
    "Complete the knowledge check and explain your reasoning using price, share count and risk.":
        "完成知識檢查，並用價格、股數及風險解釋你的理由。",
    "If someone says a company is more expensive just because its share price is higher, what other information would you check?":
        "若有人只因股價較高便說公司較貴，你還會核對哪些資料？",
    "Identify open, high, low and close (OHLC), explain volume, and understand why a chart cannot prove what happens next.":
        "辨認開市、最高、最低及收市（OHLC），解釋成交量，並理解圖表為何不能證明下一步。",
    "Learn the meaning of open, high, low, close and trading volume.":
        "學習開市、最高、最低、收市及成交量的含義。",
    "Choose a security and hover over candles and volume bars to compare dates.":
        "選擇一隻證券，把游標移到K線及成交量柱上比較日期。",
    "Explain what a sudden increase in volume can mean; try again if needed.":
        "解釋成交量突然增加可以代表甚麼；有需要可再試。",
    "Besides colour, what information should you check when reading a candlestick chart?":
        "閱讀K線圖時，除了顏色，還應核對哪些資料？",
    "Recognise common single-candle, two-candle, three-candle and continuation patterns. Explain why trend, location and confirmation matter.":
        "辨認常見單根、兩根、三根及持續形態。解釋趨勢、位置及確認為何重要。",
    "Learn bodies, upper and lower wicks, and proportions; then explore single and multiple-candle patterns.":
        "學習實體、上影線、下影線及比例；再認識單根及多根K線形態。",
    "Compare synthetic candle examples, then look for similar structures in real historical prices.":
        "比較教學用K線例子，再在真實歷史價格中找相似結構。",
    "Answer pattern and context questions, review explanations and try again.":
        "回答形態及背景問題，查看解釋，然後再試。",
    "When you recognise a pattern, which three types of context would you check?":
        "辨認出形態後，你會核對哪三類背景？",
    "Understand SMA, EMA, RSI, MACD, Stochastic, Bollinger Bands, ADX and OBV, plus support and resistance, Fibonacci retracement, VWAP and Ichimoku Cloud.":
        "理解簡單移動平均線、指數移動平均線、相對強弱指數、MACD、隨機指數、保力加通道、平均動向指數及能量潮，以及支持位與阻力位、斐波那契回撤、成交量加權平均價及一目均衡表。",
    "Start with the question each indicator answers, then learn its calculation, settings, interpretation and limitations.":
        "先問每個指標回答甚麼問題，再學習其計算、設定、解讀及限制。",
    "Switch overlays and indicator panes on historical candlesticks. Compare signals with the trend and possible failure cases.":
        "在歷史K線上切換疊加及指標視窗。把訊號與趨勢及可能失效的情況比較。",
    "Use chart evidence to distinguish direction, momentum, volatility and price/volume relationships.":
        "用圖表證據分辨方向、動力、波幅及價量關係。",
    "Which signals use the same price data, and which observations still need independent evidence?":
        "哪些訊號用同一組價格數據，哪些觀察仍需要獨立證據？",
    "Describe a trade's main steps and the trade-offs between market, limit and stop orders.":
        "描述一宗交易的主要步驟，以及市價盤、限價盤與止蝕盤的取捨。",
    "Work through securities, brokers, order types, costs and execution records.":
        "認識證券、經紀、盤種、費用及成交紀錄。",
    "Use fictional bid and ask quotes to calculate the spread and compare price control with execution priority.":
        "用虛構買入價及賣出價計算買賣差價，並比較價格控制與成交優先。",
    "Choose an order approach for a scenario and review why execution is uncertain.":
        "為情景選擇下盤方式，並複習為何成交並不確定。",
    "Why can a limit order control the acceptable price without guaranteeing a fill?":
        "為何限價盤可以控制可接受價格，卻不保證成交？",
    "Build a picture of a business from its model, three financial statements, key ratios and reliable sources.":
        "由業務模式、三份財務報表、主要比率及可靠來源，建立對一盤生意的認識。",
    "Use a familiar business to understand revenue, costs and profit, then read the income statement, balance sheet and cash flow statement.":
        "用熟悉的生意理解營業額、成本及溢利，再閱讀損益表、資產負債表及現金流量表。",
    "Explore consistent fictional company accounts and change ratio inputs to see the effect.":
        "瀏覽前後一致的虛構公司賬目，並改動比率輸入看效果。",
    "Investigate a case where revenue rises but cash flow falls, then choose the next evidence to check.":
        "調查營業額上升但現金流下跌的個案，再選擇下一步要核對的證據。",
    "Which evidence most changed your view of the company, and what is still missing?":
        "哪項證據最改變你對公司的看法，還缺了甚麼？",
    "Distinguish company, industry, economic and market influences. Avoid confusing events happening together with proof of cause.":
        "分辨公司、行業、經濟及市場影響。避免把同時發生的事件當成因果證明。",
    "Learn how earnings, interest rates, expectations, competition, liquidity and unexpected events can matter.":
        "了解盈利、利率、預期、競爭、流動性及突發事件可以如何影響。",
    "Compare actual results, earlier expectations and forward guidance in a case study.":
        "在個案中比較實際業績、較早預期及前瞻指引。",
    "Explain why a stock can fall even when profit grows.":
        "解釋為何溢利增長，股票仍可以下跌。",
    "If a stock rises after a news story, what else would you check before explaining the cause?":
        "若股票在一則新聞後上升，解釋原因前你還會核對甚麼？",
    "Recognise market risks, behavioural biases and investment scam warning signs, and know where to check information.":
        "辨認市場風險、行為偏差及投資騙局警號，並知道到哪裏核對資料。",
    "Explore the risk map, account security and common scam signals.":
        "認識風險地圖、戶口安全及常見騙局訊號。",
    "Work through a pre-investment checklist for a hypothetical situation.":
        "就假設情況走一次投資前清單。",
    "Assess a social-media investment group promising high returns and demanding an urgent transfer.":
        "評估一個承諾高回報並要求緊急轉賬的社交媒體投資群組。",
    "What three things would you verify before making an investment?":
        "作出投資前，你會核實哪三件事？",
})

# Lesson 1 headings / tabs
ZH.update({
    "Lesson 01 | Understanding the Stock Market": "第01課｜認識股票市場",
    "Start with what owning a share means, then explore issuance, trading, pricing, investment products, participants, returns and risks.":
        "先由持有股份代表甚麼開始，再認識發行、買賣、定價、投資產品、參與者、回報及風險。",
    "THE BIG PICTURE": "整體圖景",
    "Build a map of the market": "建立市場地圖",
    "Begin with ownership and financing, move to markets and investment products, and finish with returns, risks and readiness.":
        "由擁有權及融資開始，再到市場及投資產品，最後談回報、風險及準備。",
    "Companies and shares": "公司與股份",
    "Companies divide ownership into shares. Buying a stock gives you part of the company's equity; it is different from lending it money.":
        "公司把擁有權分成股份。買入股票即持有公司部分股本權益；這與借錢給公司不同。",
    "Ownership": "擁有權",
    "Issuance and trading": "發行與買賣",
    "Companies raise capital by issuing securities. Investors trade existing shares in the secondary market, where orders and expectations help form prices.":
        "公司透過發行證券集資。投資者在二級市場買賣已發行股份，買賣盤及預期有助形成價格。",
    "Market mechanics": "市場機制",
    "Returns and risk": "回報與風險",
    "Returns may come from price changes and dividends. Risks include falling prices, a weakening business, limited liquidity and concentrated holdings.":
        "回報可來自價格變動及股息。風險包括價格下跌、業務轉弱、流動性有限及持倉過於集中。",
    "Investment judgement": "投資判斷",
    "Lesson sections": "課堂章節",
    "01 · Financial Statements": "01 · 財務報表",
    "02 · Ratio Translator": "02 · 比率翻譯",
    "03 · Company Detective": "03 · 公司偵探",
    "04 · Research a Real Company": "04 · 研究一間真實公司",
    "01 What a share represents": "01 股份代表甚麼",
    "02 How markets work": "02 市場如何運作",
    "03 Common investment products": "03 常見投資產品",
    "04 Prices and returns": "04 價格與回報",
    "05 Risk and getting started": "05 風險與起步",
    "OWNERSHIP": "擁有權",
    "A share is part of a company's ownership": "股份是公司擁有權的一部分",
    "It is not a debt promise or a fixed-income product.": "它不是債務承諾，也不是固定收益產品。",
    "TRY THE NUMBERS": "試算數字",
    "Use a fictional company to understand market capitalization": "用虛構公司理解市值",
    "Change the share price and number of shares to see why unit price differs from total equity market value.":
        "改動股價及股數，看出單位價格為何不同於股本總市值。",
    "MARKET STRUCTURE": "市場結構",
    "From issuing shares to completing a trade": "由發行股份到完成一宗交易",
    "Separate issuers, investors, brokers, trading venues and regulators.":
        "分清發行人、投資者、經紀、交易場所及監管機構。",
    "INVESTMENT VEHICLES": "投資工具",
    "Stocks, bonds, indices and ETFs are different": "股票、債券、指數及交易所買賣基金並不相同",
    "Understand what you own before comparing price and risk.": "比較價格及風險前，先搞清楚你持有甚麼。",
    "PRICE & RETURN": "價格與回報",
    "Price is a trading outcome; return has several components": "價格是成交結果；回報有多個組成部分",
    "A market price reflects transactions and expectations at a moment in time, not a direct reading of intrinsic value.":
        "市價反映某一刻的成交及預期，並不是內在價值的直接讀數。",
    "TRY A RETURN EXAMPLE": "試算回報例子",
    "Try it: price changes plus dividends": "試一試：價格變動加股息",
    "Assume a $20 purchase price. Change the current price and dividends per share to see a simple total return.":
        "假設買入價 20 美元。改動現價及每股股息，看簡單總回報。",
    "RISK & READINESS": "風險與準備",
    "Set boundaries before choosing products": "選擇產品前先設界限",
    "Risk includes timing, costs, liquidity and behaviour as well as price movement.":
        "風險包括時機、費用、流動性及行為，不只是價格上落。",
    "KEY TERMS": "關鍵用語",
    "Quick glossary": "速查詞彙",
    "QUICK CHECK": "快速檢查",
    "Check your understanding": "檢查你的理解",
    "Assumed market capitalization": "假設市值",
    "Share price × shares outstanding": "股價 × 已發行股份",
    "Market value of this holding": "此持股市值",
    "Assumed current price × shares held": "假設現價 × 持股數目",
    "Ownership percentage": "持股百分比",
    "Shares held ÷ shares outstanding": "持股數目 ÷ 已發行股份",
    "Assumed purchase price": "假設買入價",
    "Cost per share before fees": "未計費用的每股成本",
    "Issuer": "發行人",
    "A company raises capital through securities and discloses important business and financial information under applicable rules.":
        "公司透過證券集資，並按適用規則披露重要業務及財務資料。",
    "Investors": "投資者",
    "Individuals, funds, pension plans and institutions submit orders according to their goals and constraints.":
        "個人、基金、退休計劃及機構按其目標及限制下盤。",
    "Brokers and trading venues": "經紀與交易場所",
    "Brokers receive and route orders. Exchanges and other venues provide matching and execution mechanisms.":
        "經紀接收及傳送買賣盤。交易所及其他場所提供配對及成交機制。",
    "Goals and time horizon": "目標與投資年期",
    "Write down what the money is for and when it is needed. Necessary short-term spending leaves less room for large price swings.":
        "寫下資金用途及何時需要。短期必要開支，承受價格大上大落的空間較少。",
    "Cash and debt": "現金與負債",
    "Consider emergency funds, everyday costs and expensive debt before exposing essential money to volatile assets.":
        "在把必需資金投放於波幅大的資產前，先考慮應急錢、日常開支及高息負債。",
    "Understand the product": "理解產品",
    "Explain what you own, how returns arise and what could go wrong.":
        "解釋你持有甚麼、回報如何產生，以及甚麼可能出錯。",
    "Diversification and concentration": "分散與集中",
    "Spreading across businesses, industries and asset classes can reduce some concentration risk, but cannot guarantee profit or prevent a broad decline.":
        "分散於不同業務、行業及資產類別，可減低部分集中風險，但不能保證獲利，也不能防止大市下跌。",
    "Costs and liquidity": "費用與流動性",
    "Compare commissions, spreads, fund expenses, taxes and currency costs. Thinly traded securities can be difficult to sell at a desired price.":
        "比較佣金、買賣差價、基金開支、稅項及匯兌成本。交投淡靜的證券，可能難以按理想價格賣出。",
    "Verify sources": "核實來源",
    "Check filings, announcements, fund documents and intermediary registration. Be wary of guaranteed returns, urgent transfers and secret tips.":
        "核對披露文件、公告、基金文件及中介人註冊。小心保證回報、緊急轉賬及秘密貼士。",
})

# Lesson 02–06 / quiz / data headings
ZH.update({
    "Lesson 02 | Reading Stock Charts": "第02課｜閱讀股票圖表",
    "Look beyond red and green. Read the open, high, low, close and volume behind a candle.":
        "不要只看紅綠。閱讀K線背後的開市、最高、最低、收市及成交量。",
    "LOOK CLOSER": "再看清楚",
    "Read price and volume together": "一併閱讀價格與成交量",
    "What can this chart tell you?": "這張圖能告訴你甚麼？",
    "Five chart essentials": "圖表五要點",
    "Daily volume": "每日成交量",
    "Taller bars mean more reported shares traded. Green means close at/above open; red means close below open.":
        "較高的柱代表呈報成交股數較多。綠色＝收市不低於開市；紅色＝收市低於開市。",
    "Volume describes activity; direction needs price action and context.":
        "成交量描述交投活躍程度；方向需要價格走勢及背景。",
    "A day's volume rises sharply. What is the most careful interpretation?":
        "某日成交量急升。最審慎的解讀是甚麼？",
    "The price must rise tomorrow.": "明日價格一定上升。",
    "Trading is busier; direction needs other evidence.": "交投較活躍；方向需要其他證據。",
    "Company profit has definitely increased.": "公司溢利肯定已增加。",
    "STEP 2 · REAL MARKET": "步驟2 · 真實市場",
    "Practise on historical prices": "用歷史價格練習",
    "Illustrations teach structure; real charts develop observation. Describe the prior trend first and avoid forcing an unclear shape into a pattern name.":
        "圖解教結構；真實圖表練觀察。先描述先前趨勢，避免把不清楚的形態硬套名稱。",
    "STEP 3 · PRACTICE": "步驟3 · 練習",
    "Candlestick pattern check": "K線形態檢查",
    "Answer first, then read the explanations. Get at least 5 correct to pass this chapter. You can try again.":
        "先作答，再看解釋。至少答對5題才通過本章。可以重試。",
    "A REPEATABLE METHOD": "可重複的方法",
    "A repeatable chart-reading routine": "可重複的圖表閱讀步驟",
    "Use the same order each time: describe the evidence, suggest an explanation, then look for opposing evidence and risks.":
        "每次用同一順序：描述證據、提出解釋，再尋找相反證據及風險。",
    "KNOWLEDGE CHECK": "知識檢查",
    "Chapter check | Understand, then explain": "本章檢查｜先理解，再解釋",
    "Get at least 6 correct to pass. Submit to see answers and explanations. You can retry.":
        "至少答對6題才通過。提交後可看答案及解釋。可以重試。",
    "Lesson 03 | How Does a Stock Trade Happen?": "第03課｜一宗股票交易如何發生？",
    "Follow a trade from choosing a security to checking the fill. Explore brokers, quotes, order types, costs and records. These are simulations, with no broker connection.":
        "由選擇證券到核對成交，跟進一宗交易。認識經紀、報價、盤種、費用及紀錄。這些是模擬，並無連接經紀。",
    "THE WORKFLOW": "流程",
    "The 6 basic steps of a trade": "一宗交易的6個基本步驟",
    "ORDER TYPES": "盤種",
    "How do three common order types differ?": "三種常見盤種有何分別？",
    "ACCOUNT BASICS": "戶口基礎",
    "Cash accounts, margin accounts and fractional shares": "現金戶口、保證金戶口及碎股",
    "TRY IT": "試一試",
    "Practice quote | Execution or price control?": "練習報價｜成交優先還是價格控制？",
    "These are fictional teaching prices, not current quotes for any security.":
        "這些是虛構教學價格，並非任何證券的現價。",
    "Cash account": "現金戶口",
    "Purchases generally use available account funds. Understand settlement, when cash is available and your broker's rules.":
        "買入一般使用戶口可用資金。了解交收、現金何時可用，以及經紀規則。",
    "Account basics": "戶口基礎",
    "Margin account": "保證金戶口",
    "May allow borrowing from a broker or leveraged exposure. Interest, maintenance requirements, margin calls and forced sales can apply.":
        "或可向經紀借貸或使用槓桿。可能涉及利息、維持按金、追繳保證金及強制平倉。",
    "More complex": "較複雜",
    "Fractional shares": "碎股",
    "Some brokers let you buy less than one share. Not all securities or order types qualify; transfers, voting and execution can differ.":
        "部分經紀容許買入少於一股。並非所有證券或盤種都適用；轉倉、投票及成交可以不同。",
    "Check broker terms": "請核對經紀條款",
    "THREE STATEMENTS · ONE STORY": "三份報表 · 同一個故事",
    "Three statements answer three different questions": "三份報表回答三個不同問題",
    "The Income statement covers profit over a period. The Balance sheet shows assets, liabilities and equity on a reporting date. The Cash flow statement tracks cash over a period. All examples use Orange Grove Drinks.":
        "損益表涵蓋一段期間的溢利。資產負債表顯示報告日的資產、負債及股東權益。現金流量表追蹤一段期間的現金。所有例子以橙園飲品為教學公司。",
    "METRIC TRANSLATOR": "指標翻譯",
    "Translate financial terms into everyday questions": "把財務用語譯成日常問題",
    "Ask what the measure answers, then look at the formula. Choose a measure and change the example numbers to see the result.":
        "先問這個指標回答甚麼，再看法。選一項指標並改動例子數字看結果。",
    "CASE INVESTIGATION": "個案調查",
    "When numbers disagree, investigate before deciding": "數字不一致時，先調查再決定",
    "Real company data often gives mixed signals. Your first job is to find the next useful piece of evidence.":
        "真實公司數據往往訊號混雜。第一步是找出下一件有用的證據。",
    "APPLY TO A REAL COMPANY": "套用到真實公司",
    "Apply the method to a real company": "把方法套用到真實公司",
    "Start with official filings. Data summaries can help locate numbers, but do not cover everything.":
        "由官方披露文件開始。數據摘要有助找到數字，但不能涵蓋一切。",
    "Lesson 05 | Why Do Stock Prices Move?": "第05課｜股價為何變動？",
    "Prices reflect current performance, future expectations, funding costs and market sentiment. Explore several possible causes.":
        "價格反映當前表現、未來預期、資金成本及市場氣氛。認識多種可能原因。",
    "CASE PRACTICE": "個案練習",
    "Case study | Why might a stock fall after good earnings?": "個案｜為何業績好，股票仍可能跌？",
    "This is a fictional teaching scenario.": "這是虛構教學情景。",
    "Lesson 06 | Risk & Investor Protection": "第06課｜風險與投資者保障",
    "Learn to recognize risk, reduce avoidable mistakes and protect your account and judgment.":
        "學習辨認風險、減少可避免的錯誤，並保障戶口及判斷。",
    "RISK MAP": "風險地圖",
    "Six risks every beginner should recognize": "每個初學者都應辨認的六種風險",
    "PROTECT YOURSELF": "保護自己",
    "Before-investing self-check": "投資前自我檢查",
    "RED FLAGS": "警號",
    "Warning signs to recognize": "要辨認的警號",
    "Promises of high returns with little or no risk": "承諾高回報而幾乎沒有風險",
    "Every investment has risk. Guaranteed high returns with almost no risk are a warning sign.":
        "每項投資都有風險。保證高回報而幾乎沒有風險，本身就是警號。",
    "Pressure to act immediately": "催促立刻行動",
    "Urgency, secrecy, very short deadlines or pressure to borrow money are reasons to pause and verify.":
        "緊急、保密、極短限期或催促借錢，都是應暫停並核實的理由。",
    "Social-media stock groups and fake experts": "社交媒體股票群組及假專家",
    "Strangers may impersonate professionals, brokers or regulators, or promote prices before selling. Group chats, screenshots and celebrity pictures are not verification.":
        "陌生人可能冒充專業人士、經紀或監管機構，或先推高價格再賣出。群組對話、截圖及名人相片都不是核實。",
    "Pay first to withdraw or recover losses": "先付款才能提款或追回虧損",
    "Unfreezing fees and recovery fees may be another scam. Do not send further funds or sensitive information to the requester.":
        "解凍費及追回費可能是另一場騙局。不要再向對方匯款或提供敏感資料。",
    "Final Quiz | Connect What You Have Learned": "綜合測驗｜把所學連起來",
    "24 scenario questions cover stocks, candles, indicators, orders, statements, price drivers and investor protection. Submit to see each result, its explanation and the lesson to revisit.":
        "24道情景題涵蓋股票、K線、指標、買賣盤、報表、價格驅動因素及投資者保障。提交後可看每題結果、解釋及應重溫的課堂。",
    "Data & Methods | Understand and Verify": "數據與方法｜理解與核實",
    "The lessons use historical market data for interaction and explain definitions, calculations and limitations.":
        "課堂用歷史市場數據作互動，並解釋定義、計算及限制。",
    "CURRICULUM SCOPE": "課程範圍",
    "What does the course cover?": "課程涵蓋甚麼？",
    "DATA SOURCE": "數據來源",
    "Sources and use limitations": "來源及使用限制",
    "Data structure": "數據結構",
    "Daily data contains date, symbol, open, high, low, close and volume. Several securities across dates form the dataset.":
        "每日數據包括日期、代碼、開市、最高、最低、收市及成交量。多隻證券跨越多個日期組成數據集。",
    "7 fields": "7個欄位",
    "Measure definitions": "指標定義",
    "Period return uses the first and last valid closes. Annualized volatility approximates daily-return standard deviation × √252. Maximum drawdown is the largest decline from an earlier peak.":
        "期內回報用首個及最後有效收市價。年率化波幅約為每日回報標準差 × √252。最大回撤是由較早高位計起的最大跌幅。",
    "Checkable calculations": "可核對的計算",
    "Single candlesticks": "單根K線",
    "Two-candle patterns": "兩根K線形態",
    "Three-candle patterns": "三根K線形態",
    "Continuation patterns": "持續形態",
    "Long bullish candle": "長陽線",
    "Long bearish candle": "長陰線",
    "Bullish Marubozu": "上升光頭光腳",
    "Bearish Marubozu": "下跌光頭光腳",
    "Doji": "十字星",
    "Long-legged Doji": "長腳十字星",
    "Dragonfly Doji": "蜻蜓十字星",
    "Gravestone Doji": "墓碑十字星",
    "Spinning Top": "紡錘線",
    "Hammer": "錘頭",
    "Hanging Man": "上吊線",
    "Inverted Hammer": "倒錘頭",
    "Shooting Star": "射擊之星",
    "Bullish Engulfing": "上升吞噬",
    "Bearish Engulfing": "下跌吞噬",
    "Piercing Line": "刺透線",
    "Dark Cloud Cover": "烏雲蓋頂",
    "Bullish Harami": "上升孕育",
    "Bearish Harami": "下跌孕育",
    "Morning Star": "晨星",
    "Evening Star": "暮星",
    "Three White Soldiers": "三白兵",
    "Three Black Crows": "三黑鴉",
    "Rising Three Methods": "上升三法",
    "Falling Three Methods": "下跌三法",
    "Bullish price action": "看好價格走勢",
    "Bearish price action": "看淡價格走勢",
    "Neutral / indecision": "中性／猶豫",
    "Context": "背景",
    "Read the preceding trend": "先看先前趨勢",
    "Later confirmation": "其後確認",
    "Not an automatic trade signal": "不是自動買賣訊號",
    "Price (USD)": "價格（美元）",
    "Candles (green up / red down)": "K線（綠升紅跌）",
    "SMA 5 (5-day simple moving average)": "5天簡單移動平均線",
    "SMA 20 (20-day simple moving average)": "20天簡單移動平均線",
    "Volume (candle colours)": "成交量（沿用K線顏色）",
    "MACD histogram (positive green / negative red)": "MACD 柱狀圖（正綠負紅）",
    "MACD line": "MACD 線",
    "Signal line": "訊號線",
    "SMA 5 crosses above SMA 20": "5天簡單移動平均線升穿20天線",
    "MACD line crosses above signal line": "MACD 線升穿訊號線",
    "Submit quiz and view each result": "提交測驗並查看每題結果",
    "Market order": "市價盤",
    "Limit order": "限價盤",
    "Stop order": "止蝕盤",
    "Stocks, bonds, indices, ETFs, exchanges and market capitalization.":
        "股票、債券、指數、交易所買賣基金、交易所及市值。",
    "Candles, volume, quotes and timeframes.": "K線、成交量、報價及週期。",
    "Single and multiple-candle patterns with trend context and confirmation.":
        "單根及多根K線形態，連同趨勢背景及確認。",
    "Understand averages, momentum, volatility and volume alongside prices.":
        "連同價格理解平均線、動力、波幅及成交量。",
    "Brokers, order types, bid-ask spreads, costs and execution.":
        "經紀、盤種、買賣差價、費用及成交。",
    "Financial statements, key ratios and reliable sources.":
        "財務報表、主要比率及可靠來源。",
    "Earnings, rates, expectations and market influences.":
        "盈利、利率、預期及市場影響。",
    "Scams, overconfidence, leverage and unreliable information.":
        "騙局、過度自信、槓桿及不可靠資料。",
    "Core concepts": "核心概念",
    "Pattern workshop": "形態工作坊",
    "Charting extension": "圖表延伸",
    "Trade mechanics": "交易機制",
    "Company research": "公司研究",
    "Case studies": "個案",
    "Safety and discipline": "安全與紀律",
    "Choose an answer before revealing the result.": "揭示結果前請先選擇答案。",
})


# ---------------------------------------------------------------------------
# Lesson 02A — complete fixed UI and quiz copy (Hong Kong Traditional Chinese)
# ---------------------------------------------------------------------------
ZH.update({
    'Lesson 02A | Candlestick Patterns': '課堂 02A｜K 線形態',
    'Explore single and multiple-candle structures, their context and traditional interpretations. Patterns describe price action, not guaranteed outcomes.': '認識單根及多根 K 線形態、形成背景及傳統解讀。形態只描述價格走勢，並不代表結果必然如此。',
    'LESSON 02A · CANDLESTICK PATTERNS': '課堂 02A · K 線形態',
    'Traditional interpretation': '傳統解讀',
    'Recognition checklist': '形態辨識清單',
    'Common interpretation': '常見解讀',
    'Candle structure': 'K 線結構',
    'Read the preceding trend': '先觀察之前的趨勢',
    'Later confirmation': '其後走勢確認',
    'Not an automatic trade signal': '並非自動交易訊號',
    'Practice in this order: ① Check the earlier trend. ② Compare the body and wicks. ③ Notice where the pattern appears. ④ Check whether the next candles support the idea.': '請按以下次序練習：① 檢查之前的趨勢。② 比較實體及影線。③ 留意形態出現的位置。④ 檢查其後的 K 線是否支持這個判斷。',
    'Date': '日期',
    'Adjusted price (USD)': '經調整價格（美元）',
    'STEP 2 · REAL MARKET': '第 2 步 · 真實市場',
    'Practise on historical prices': '利用歷史價格練習',
    'Illustrations teach structure; real charts develop observation. Describe the prior trend first and avoid forcing an unclear shape into a pattern name.': '示意圖用來學習形態結構；真實圖表則有助訓練觀察能力。先描述之前的趨勢，不要勉強把不清晰的形狀歸類為某種形態。',
    'STEP 3 · PRACTICE': '第 3 步 · 練習',
    'Candlestick pattern check': 'K 線形態測驗',
    'Answer first, then read the explanations. Get at least 5 correct to pass this chapter. You can try again.': '請先作答，再閱讀解釋。答對至少 5 題即可通過本課；你可以重新嘗試。',
    'A Hammer and a Hanging Man look similar. What mainly distinguishes them?': '鎚頭線與上吊線看起來相似，主要分別是甚麼？',
    'The candle color': 'K 線顏色',
    'The trend before the pattern': '形態出現之前的趨勢',
    'The share price': '股價水平',
    'A Hammer is usually discussed after a decline; a Hanging Man after a rise. Their shapes are similar, so the earlier trend matters more than color.': '鎚頭線通常出現在下跌之後；上吊線則通常出現在上升之後。兩者形狀相似，因此之前的趨勢比 K 線顏色更重要。',
    'What is the most careful basic reading of a Doji?': '對十字線最審慎的基本解讀是甚麼？',
    'The price must reverse': '價格必定會反轉',
    'Open and close are close together: neither side made much net progress in that interval': '開市價與收市價十分接近：在該時段內，買賣雙方都沒有取得明顯的淨進展',
    'Trading volume is at its highest': '成交量處於最高水平',
    'A Doji describes an open and close close together. It does not choose the next direction. Check the earlier trend and later candles.': '十字線表示開市價與收市價十分接近，並不能指出下一步的價格方向。應檢查之前的趨勢及其後的 K 線。',
    'What is the typical Bullish Engulfing structure?': '典型的看漲吞噬形態有甚麼結構？',
    'A small green body fits inside the previous red body': '一根較小的綠色實體完全位於前一根紅色實體之內',
    'A later green body covers the previous red body': '其後一根綠色實體覆蓋前一根紅色實體',
    'Three candles with falling closes': '連續三根收市價下跌的 K 線',
    'A typical Bullish Engulfing has a bearish body followed by a larger bullish body. Context and confirmation still matter.': '典型的看漲吞噬形態，先出現看跌實體，其後出現較大的看漲實體。形成背景及後續確認仍然重要。',
    'What is the classic three-candle Morning Star structure?': '經典的三根 K 線早晨之星形態是甚麼結構？',
    'A long red candle, a small body, then a strong green candle': '一根長紅色 K 線、一根小實體 K 線，然後一根強勢綠色 K 線',
    'Three long green candles': '連續三根長綠色 K 線',
    'Three Doji candles': '連續三根十字線',
    'A Morning Star is a possible recovery after a decline: strong selling, then hesitation, then an upward recovery in the third candle.': '早晨之星可能代表下跌後出現復甦：先有強烈沽售，其後市場猶豫，最後第三根 K 線向上反彈。',
    'What can a long upper wick tell you?': '較長的上影線可以反映甚麼？',
    'The price will definitely fall': '價格必定會下跌',
    'The price reached higher levels but did not hold them; check the trend, location and later candles': '價格曾升至較高水平，但未能維持；應檢查趨勢、形態位置及其後的 K 線',
    'Company profits must be falling': '公司盈利必定正在下跌',
    'An upper wick shows that price went higher during the interval and fell back before the close. It cannot prove what comes next.': '上影線表示價格在該時段曾經上升，但收市前回落。它不能證明之後會發生甚麼。',
    'Why check later candles after spotting a pattern?': '發現某種形態後，為何仍要檢查其後的 K 線？',
    'A pattern name cannot decide the future; later price action adds evidence': '形態名稱不能決定未來；其後的價格走勢可提供更多證據',
    'To make the chart colors look better': '令圖表顏色看起來更美觀',
    'Every pattern finishes within two candles': '所有形態都會在兩根 K 線內完成',
    'Later price action can support or weaken the first interpretation, without guaranteeing a result. Waiting may also mean missing part of a move.': '其後的價格走勢可以支持或削弱最初的解讀，但不會保證結果。等待確認亦可能錯過部分行情。',
    'What is a responsible way to use candlestick patterns?': '如何負責任地運用 K 線形態？',
    'Buy immediately whenever a bullish pattern appears': '每當出現看漲形態便立即買入',
    'Use them as clues alongside trend, key levels, volume, risk and other evidence': '把形態視為線索，並同時考慮趨勢、關鍵價位、成交量、風險及其他證據',
    'Choose only the prettiest historical examples': '只挑選圖形最漂亮的歷史例子',
    'Patterns describe price action. They are not standalone trading instructions. Use context, clear risk limits and independent checks.': '形態只描述價格走勢，並不是獨立的交易指示。應考慮整體背景、清晰的風險限額及其他獨立核查。',
    'You answered {score}/{total} correctly and passed the pattern check.': '你答對 {score}/{total} 題，已通過形態測驗。',
    'You answered {score}/{total} correctly. Read the explanations and try again. Any earlier pass stays recorded.': '你答對 {score}/{total} 題。請閱讀解釋後再試。之前已取得的通過紀錄會保留。',
    'All': '全部',
    'Single candlesticks': '單根 K 線形態',
    'Two-candle patterns': '雙根 K 線形態',
    'Three-candle patterns': '三根 K 線形態',
    'Continuation patterns': '持續形態',
    'Long bullish candle': '長陽線', 'Long bearish candle': '長陰線',
    'Bullish Marubozu': '看漲光頭光腳線', 'Bearish Marubozu': '看跌光頭光腳線',
    'Doji': '十字線', 'Long-legged Doji': '長腳十字線', 'Dragonfly Doji': '蜻蜓十字線',
    'Gravestone Doji': '墓碑十字線', 'Spinning Top': '紡錘線', 'Hammer': '鎚頭線',
    'Hanging Man': '上吊線', 'Inverted Hammer': '倒鎚頭線', 'Shooting Star': '射擊之星',
    'Bullish Engulfing': '看漲吞噬形態', 'Bearish Engulfing': '看跌吞噬形態',
    'Piercing Line': '刺透形態', 'Dark Cloud Cover': '烏雲蓋頂',
    'Bullish Harami': '看漲孕線', 'Bearish Harami': '看跌孕線',
    'Tweezer Bottom': '鑷底形態', 'Tweezer Top': '鑷頂形態', 'Inside Bar': '內包線',
    'Morning Star': '早晨之星', 'Evening Star': '黃昏之星',
    'Morning Doji Star': '十字早晨之星', 'Evening Doji Star': '十字黃昏之星',
    'Three White Soldiers': '紅三兵', 'Three Black Crows': '三隻烏鴉',
    'Three Inside Up': '三內升形態', 'Three Inside Down': '三內跌形態',
    'Rising Three Methods': '上升三法', 'Falling Three Methods': '下降三法',
    'Bullish price action': '看漲價格走勢', 'Bearish price action': '看跌價格走勢',
    'Strong bullish momentum within the bar': '單根 K 線內呈現強勁看漲動能',
    'Strong bearish momentum within the bar': '單根 K 線內呈現強勁看跌動能',
    'Neutral / indecision': '中性／方向未明',
    'Indecision / movement in both directions': '方向未明／價格雙向波動',
    'Potentially bullish in suitable context': '在合適背景下可能偏向看漲',
    'Potentially bearish in suitable context': '在合適背景下可能偏向看跌',
    'Potentially bullish after a decline': '下跌後可能偏向看漲',
    'Potentially bearish after a rally': '上升後可能偏向看跌',
    'Possible stabilisation after a decline': '下跌後可能出現企穩',
    'Possible weakness after a rally': '上升後可能轉弱',
    'Potentially bullish after a decline': '下跌後可能偏向看漲',
    'Potentially bearish after a rally': '上升後可能偏向看跌',
    'Possible consolidation within an uptrend': '上升趨勢中的可能整固',
    'Possible consolidation within a downtrend': '下降趨勢中的可能整固',
    'Possible consolidation within an uptrend': '上升趨勢中的可能整固',
    'Possible consolidation within a downtrend': '下降趨勢中的可能整固',
    'Successive bullish price action': '連續出現看漲價格走勢',
    'Successive bearish price action': '連續出現看跌價格走勢',
    'Neutral / contracting range': '中性／波幅收窄',
})

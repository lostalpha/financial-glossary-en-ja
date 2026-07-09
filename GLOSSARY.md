# 金融 英日用語・用例集 / Financial Glossary (EN–JA)

投資・アセットマネジメント分野の英日対訳用語集。AI翻訳への読み込みを前提に、用語対訳に加え、翻訳メモ・避けるべき誤訳・**機関別（誰の言い回しか）の対訳用例**を収録。

**153 語 / 20 カテゴリ / 用例 183 件**　（自動生成: `glossary/terms/*.yaml` が正。編集はそちらで行い `make glossary` で再生成）

## 目次

- [Fixed income](#fixed-income) （7）
- [Interest rates](#interest-rates) （3）
- [Macroeconomics](#macroeconomics) （15）
- [Central banking & monetary policy](#central-banking-monetary-policy) （5）
- [Equity investing](#equity-investing) （3）
- [Fund operations](#fund-operations) （4）
- [Performance measurement](#performance-measurement) （6）
- [Risk management](#risk-management) （3）
- [Asset management business](#asset-management-business) （3）
- [ESG & sustainable investing](#esg-sustainable-investing) （5）
- [Stewardship & engagement](#stewardship-engagement) （4）
- [Regulation & governance](#regulation-governance) （4）
- [Alternative investments](#alternative-investments) （5）
- [Derivatives](#derivatives) （6）
- [Market structure & trading](#market-structure-trading) （5）
- [Foreign exchange](#foreign-exchange) （15）
- [Asset allocation & portfolio construction](#asset-allocation-portfolio-construction) （15）
- [Corporate finance & valuation](#corporate-finance-valuation) （15）
- [Banking, credit & ratings](#banking,-credit-ratings) （15）
- [Retail investing & pensions](#retail-investing-pensions) （15）

## Fixed income

### Convexity — コンベクシティ
*別訳: コンベクシティー, 凸性 ｜ レジスター: technical*

- **定義**: 債券価格と利回りの関係の曲がり具合を表す指標で、利回りの変化に応じてデュレーションがどう変化するかを捉える。
- **翻訳メモ**: Standard term is コンベクシティ (also spelled コンベクシティー). The translated 凸性 appears in academic/quant texts but is rare in practitioner writing. 'Positive/negative convexity' = 正／負のコンベクシティ. Mortgage bonds' 'negative convexity' = 負のコンベクシティ. Do not translate as 凹凸 or 湾曲.
- **避ける訳**: 凹凸, 湾曲度
- **用例**:
  - EN: Mortgage-backed securities exhibit negative convexity, which hurts holders when rates fall sharply.
    - JA（運用会社）: 住宅ローン担保証券（MBS）は負のコンベクシティを持ち、金利が大きく低下する局面では保有者に不利に働く。 〔運用会社 証券化商品レポート〕
    - JA（運用会社）: MBSは負のコンベクシティ（凸性）を有するため、金利急低下時には価格の上昇が抑えられる。 〔証券会社 クオンツリサーチ資料〕

### Coupon — クーポン
*別訳: 表面利率, 利率 ｜ レジスター: technical*

- **定義**: 債券の保有者に定期的に支払われる利息、または額面に対する年利率。
- **翻訳メモ**: For the stated rate use 表面利率 (formal/prospectus term) or クーポン（レート）; for the payment itself use 利払い or クーポン. 'Coupon rate' = 表面利率. 'Zero-coupon bond' = ゼロクーポン債 (never 無利札債). Do not use 割引券/優待券 — those are unrelated everyday meanings of 'coupon'.
- **避ける訳**: 割引券, 優待券, 利札
- **用例**:
  - EN: The bond carries a fixed coupon of 2.0 percent paid semi-annually.
    - JA（運用会社）: 本債券は年2.0％の固定クーポンを半年ごとに支払う。 〔運用会社 商品説明資料〕
    - JA（当局）: 当該利付国債の表面利率は2.0％で、利払いは年2回である。 〔財務省 国債発行関連資料〕

### Credit spread — クレジットスプレッド
*別訳: 信用スプレッド, 対国債スプレッド ｜ レジスター: technical*

- **定義**: 信用リスクのある債券と、同程度の残存期間を持つ無リスク債との利回り差。
- **翻訳メモ**: クレジットスプレッド is the market-standard katakana term; 信用スプレッド is a more formal/regulator variant. 'Spreads widened/tightened' = スプレッドが拡大／縮小した (タイト化 is also used for tightening in dealer talk). When the benchmark is government bonds, 対国債スプレッド is idiomatic. Do not render as 与信差.
- **避ける訳**: 与信差, 信用格差
- **用例**:
  - EN: Credit spreads on investment-grade corporate bonds widened sharply during the risk-off episode.
    - JA（運用会社）: リスクオフ局面で、投資適格社債のクレジットスプレッドが急拡大した。 〔運用会社 クレジットマーケットレポート〕
    - JA（中央銀行）: 投資適格の事業債について、対国債の信用スプレッドが大きく拡大した。 〔日本銀行 金融システムレポート〕

### Duration — デュレーション
*別訳: 修正デュレーション, 平均回収期間 ｜ レジスター: technical*

- **定義**: 金利変化に対する債券価格の感応度を年数で表した指標。
- **翻訳メモ**: Almost always transliterated as デュレーション in professional fixed-income writing; do not translate to 期間 or 存続期間. 'Modified duration' = 修正デュレーション, 'Macaulay duration' = マコーレー・デュレーション. In portfolio contexts 'duration' as risk positioning is デュレーション（金利リスク量）. Only very old textbooks use 平均回収期間.
- **避ける訳**: 期間, 存続期間, 継続期間
- **用例**:
  - EN: We reduced the portfolio's duration ahead of the expected rate hikes.
    - JA（運用会社）: 利上げを見込み、ポートフォリオのデュレーションを短期化した。 〔運用会社 債券レポート〕
    - JA（GPIF）: 当ファンドは金利上昇を予想し、デュレーションを引き下げる（短くする）運用を行った。 〔GPIF 業務概況書〕

### Japanese government bond — 日本国債
*略: JGB ｜ 別訳: 国債, 利付国債 ｜ レジスター: formal*

- **定義**: 日本政府が発行する債券。
- **翻訳メモ**: Within Japanese-domestic documents the bare 国債 already means JGB; use the full 日本国債 only when contrast with foreign sovereigns matters (e.g., 米国債 vs 日本国債). '10-year JGB' = 10年物国債 or 新発10年国債 (the latter for the on-the-run/newly-issued issue). JGB as an acronym is often kept in market reports. Do not write 日本政府債券 as a term.
- **避ける訳**: 日本政府債券, 日本公債
- **用例**:
  - EN: The 10-year JGB yield rose above 1 percent for the first time in over a decade.
    - JA（報道）: 新発10年国債利回りが十数年ぶりに1％を超えた。 〔日本経済新聞 記事〕
    - JA（運用会社）: 10年物国債金利は10年余りぶりに1％を上回る水準まで上昇した。 〔運用会社 債券マーケットレポート〕

### Roll-down — ロールダウン
*別訳: ロールダウン効果, 利回り曲線上のロールダウン ｜ レジスター: technical*

- **定義**: 順イールドの利回り曲線上で、残存期間の短縮に伴い債券の利回りが低下し、価格が上昇することで得られる収益。
- **翻訳メモ**: Transliterated as ロールダウン (often ロールダウン効果 for 'roll-down effect'). Frequently paired as キャリー・ロールダウン (carry and roll-down) in strategy reports; keep both terms. Do not translate literally as 転がり落ち. Presupposes 順イールド (upward-sloping curve) — note this when the source implies it.
- **避ける訳**: 転がり落ち, 巻き戻し
- **用例**:
  - EN: Investors can capture attractive carry and roll-down in the belly of the curve.
    - JA（運用会社）: イールドカーブの中期ゾーンでは、魅力的なキャリーとロールダウンを享受できる。 〔運用会社 債券ストラテジーレポート〕
    - JA（運用会社）: カーブの中期年限では、キャリー・ロールダウン効果による収益が見込める。 〔証券会社 リサーチ資料〕

### Yield to maturity — 最終利回り
*略: YTM ｜ 別訳: 満期利回り, 終利 ｜ レジスター: technical*

- **定義**: 債券を満期まで保有し、すべてのキャッシュフローを同じ利回りで再投資した場合に得られる年率換算の総合利回り。
- **翻訳メモ**: 最終利回り is the standard Japanese term (contrast with 直接利回り = current yield, 応募者利回り = subscriber yield). 満期利回り is a more literal variant seen in academic texts. Do not confuse with 表面利率 (coupon) or 直利 (current yield). YTM abbreviation is common in analytics.
- **避ける訳**: 満期収益率, 表面利回り
- **用例**:
  - EN: At the current price, the bond offers a yield to maturity of 3.2 percent.
    - JA（運用会社）: 現在の価格では、本債券の最終利回りは3.2％となる。 〔運用会社 債券レポート〕
    - JA（運用会社）: 当該銘柄の満期利回り（YTM）は3.2％と算出される。 〔証券会社 リサーチ資料〕

## Interest rates

### Breakeven inflation rate — ブレークイーブン・インフレ率
*略: BEI ｜ 別訳: 期待インフレ率（BEI）, 損益分岐インフレ率 ｜ レジスター: technical*

- **定義**: 同一満期の名目債の利回りと物価連動債の実質利回りの差で、市場が織り込む期待インフレ率の指標として用いられる。
- **翻訳メモ**: The standard term is ブレークイーブン・インフレ率（BEI）; BOJ and reports frequently gloss it as 市場が織り込む期待インフレ率. 損益分岐インフレ率 is a literal rendering that appears occasionally but is less idiomatic. Do not translate 'breakeven' here as 損益分岐点 (that is the unrelated business break-even point).
- **避ける訳**: 損益分岐点インフレ, 採算インフレ率
- **用例**:
  - EN: The 10-year breakeven inflation rate edged up to 1.5 percent, suggesting firmer inflation expectations.
    - JA（運用会社）: 10年物のブレークイーブン・インフレ率（BEI）は1.5％まで上昇し、期待インフレ率の底堅さを示した。 〔運用会社 債券マーケットレポート〕
    - JA（中央銀行）: 10年のBEI（市場が織り込む期待インフレ率）は1.5％へ上昇した。 〔日本銀行 調査論文〕

### Real yield — 実質利回り
*別訳: 実質金利 ｜ レジスター: technical*

- **定義**: インフレの影響を調整した後の債券利回りで、通常は物価連動債で直接観察される。
- **翻訳メモ**: 実質利回り for a specific security's yield; 実質金利 when referring to the real rate at the macro level (e.g., real policy rate). 'Real yield on TIPS' = 物価連動国債（TIPS）の実質利回り. Contrast 名目利回り／名目金利 (nominal). Keep 実質 vs 名目 distinction strict — a frequent mistranslation pitfall.
- **避ける訳**: 現実利回り, リアル利回り
- **用例**:
  - EN: Rising real yields weighed on equity valuations and gold prices.
    - JA（運用会社）: 実質利回りの上昇が、株式のバリュエーションや金価格の重しとなった。 〔運用会社 マーケットレポート〕
    - JA（報道）: 実質金利の上昇を背景に、株価や金の価格には下押し圧力がかかった。 〔日本経済新聞 記事〕

### Term premium — タームプレミアム
*別訳: 期間プレミアム, 期間上乗せ分 ｜ レジスター: technical*

- **定義**: 短期債を繰り返し保有する代わりに長期債を保有することに対して、投資家が要求する上乗せ利回り。
- **翻訳メモ**: Both タームプレミアム (katakana, market-standard) and 期間プレミアム (translated, common in BOJ/academic writing) are widely used; choose per house style. BOJ research papers frequently use タームプレミアム with 期間プレミアム in parentheses. Avoid 満期プレミアム.
- **避ける訳**: 満期プレミアム, 期限割増金
- **用例**:
  - EN: The recent rise in long-term yields largely reflects a higher term premium rather than changes in rate expectations.
    - JA（中央銀行）: 足もとの長期金利の上昇は、金利見通しの変化よりもタームプレミアムの上昇を主に反映している。 〔日本銀行 調査論文〕
    - JA（運用会社）: 最近の長期金利上昇は、利上げ観測というより期間プレミアムの拡大による部分が大きい。 〔運用会社 金利ストラテジーレポート〕

## Macroeconomics

### business sentiment — 業況判断
*略: DI ｜ 別訳: 景況感, 業況判断指数 ｜ レジスター: formal*

- **定義**: 企業が自社の景気の良し悪しをどう見ているかを示す判断で、多くは指数化される。
- **翻訳メモ**: In 短観 context use 業況判断（指数）/DI; in general economic commentary 景況感 is more natural. The diffusion index is 業況判断DI. Choose per register.
- **避ける訳**: ビジネス感情, 企業感情
- **用例**:
  - EN: Business sentiment among large manufacturers deteriorated for the first time in a year amid weak overseas demand.
    - JA（中央銀行）: 大企業・製造業の業況判断指数は、海外需要の弱さを背景に1年ぶりに悪化した。 〔日本銀行 全国企業短期経済観測調査〕
    - JA（報道）: 大企業製造業の景況感は外需の低迷で1年ぶりに悪化した。 〔ロイター 経済ニュース〕

### consumer price index — 消費者物価指数
*略: CPI ｜ 別訳: CPI, 全国消費者物価指数 ｜ レジスター: formal*

- **定義**: 家計が購入する財・サービスの価格変動を総合的に測定する物価指数。
- **翻訳メモ**: Standard rendering is 消費者物価指数; abbreviation CPI is widely used untranslated in Japanese text. 総務省 (MIC) publishes the official series, so its terminology is authoritative.
- **避ける訳**: 消費価格インデックス, 消費者価格指標
- **用例**:
  - EN: The consumer price index rose 3.0 percent from a year earlier, exceeding the central bank's target.
    - JA（当局）: 消費者物価指数は前年同月比で3.0％上昇し、日本銀行の目標を上回った。 〔総務省 消費者物価指数公表資料〕
    - JA（報道）: 全国CPIは前年比3.0％の上昇となり、日銀の物価目標を超えた。 〔日本経済新聞 記事〕

### core CPI — コアCPI
*別訳: 生鮮食品を除く総合, コア指数 ｜ レジスター: formal*

- **定義**: 変動の大きい生鮮食品を除いて基調的な物価の動きを捉える消費者物価指数。
- **翻訳メモ**: In Japan, コアCPI conventionally means CPI excluding fresh food (生鮮食品を除く総合), which differs from the US definition (ex food and energy). The latter is コアコアCPI in Japanese. Preserve this distinction.
- **避ける訳**: 核CPI, 中心CPI
- **用例**:
  - EN: Core CPI, which excludes fresh food, climbed 2.5 percent, staying above 2 percent for the twenty-third straight month.
    - JA（中央銀行）: 生鮮食品を除く総合（コアCPI）は2.5％上昇し、23か月連続で2％を上回った。 〔日本銀行 展望レポート〕
    - JA（報道）: 生鮮食品を除くコアCPIは前年比2.5％上昇し、23カ月連続で2％台を維持した。 〔ロイター 経済ニュース〕

### current account — 経常収支
*別訳: 経常収支バランス ｜ レジスター: formal*

- **定義**: 貿易・サービス収支に加え、所得収支などを含む対外経済取引の総合的な収支。
- **翻訳メモ**: 経常収支 is the fixed term; 財務省 publishes the 国際収支統計. Do not confuse with 貿易収支 (trade balance), which is only one component. 'Account' here is never 口座.
- **避ける訳**: 当座勘定, 経常口座, カレントアカウント
- **用例**:
  - EN: The current account surplus widened to a record on strong primary income from overseas investments.
    - JA（当局）: 経常収支の黒字は、海外投資からの所得収支の増加を背景に過去最大に拡大した。 〔財務省 国際収支統計〕
    - JA（報道）: 経常黒字は第一次所得収支の伸びで過去最高を更新した。 〔ブルームバーグ 経済ニュース〕

### deflation — デフレ
*別訳: デフレーション, 物価下落 ｜ レジスター: formal*

- **定義**: 経済全体で物価が持続的に下落する状態。
- **翻訳メモ**: デフレ is the common form; デフレーション is the full loanword. 政府・日銀 often use デフレからの脱却 (exit from deflation). Distinguish from 景気後退 (recession) and ディスインフレ (disinflation).
- **避ける訳**: 不況, 物価安定
- **用例**:
  - EN: The government declared that the economy was no longer in deflation, though it stopped short of proclaiming a full exit.
    - JA（当局）: 政府は、経済がもはやデフレの状況にはないとしつつ、デフレ脱却の宣言には至らないとの見解を示した。 〔内閣府 月例経済報告〕
    - JA（報道）: 政府はデフレではない状態としながらも、デフレ脱却の判断は見送った。 〔日本経済新聞 記事〕

### gross domestic product — 国内総生産
*略: GDP ｜ 別訳: GDP ｜ レジスター: formal*

- **定義**: 一定期間に国内で生産された財・サービスの付加価値の総額。
- **翻訳メモ**: 国内総生産 is the formal term; GDP is used interchangeably and often preferred in running text. 内閣府 (Cabinet Office) is the official source for the 四半期別GDP速報 (QE).
- **避ける訳**: 国民総生産, グロス国内生産
- **用例**:
  - EN: Real gross domestic product expanded at an annualized 1.8 percent in the first quarter.
    - JA（当局）: 実質国内総生産（GDP）は第1四半期に年率1.8％のプラス成長となった。 〔内閣府 四半期別GDP速報〕
    - JA（報道）: 1〜3月期の実質GDPは年率換算で1.8％増だった。 〔日本経済新聞 記事〕

### industrial production — 鉱工業生産
*略: IP ｜ 別訳: 鉱工業生産指数, 生産指数 ｜ レジスター: formal*

- **定義**: 鉱業・製造業などの生産活動の動向を示す指数。
- **翻訳メモ**: 鉱工業生産 or 鉱工業生産指数; 経済産業省 (METI) publishes it. Note 鉱 (mining) is part of the standard compound; do not drop it to just 工業生産.
- **避ける訳**: 産業生産, 工業製造
- **用例**:
  - EN: Industrial production rebounded 1.4 percent in June, led by automobiles and electronic parts.
    - JA（当局）: 6月の鉱工業生産指数は、自動車や電子部品を中心に前月比1.4％上昇した。 〔経済産業省 鉱工業生産指数〕
    - JA（報道）: 鉱工業生産は自動車などがけん引し、6月は1.4％のプラスに反発した。 〔時事通信 経済記事〕

### leading indicators — 景気先行指数
*略: LEI ｜ 別訳: 先行指数, 景気動向指数（先行） ｜ レジスター: formal*

- **定義**: 景気の動きに先立って変化する傾向のある指標を合成し、景気の先行きを示す指数。
- **翻訳メモ**: 内閣府 景気動向指数 comprises 先行指数 (leading), 一致指数 (coincident), 遅行指数 (lagging). 景気先行指数 or 先行指数 for leading. Do not translate as 主要指標.
- **避ける訳**: 主要指標, リーディング指標
- **用例**:
  - EN: The index of leading indicators fell for a second month, pointing to a possible slowdown ahead.
    - JA（当局）: 景気動向指数の先行指数は2か月連続で低下し、先行きの減速を示唆した。 〔内閣府 景気動向指数〕
    - JA（報道）: 景気先行指数が2カ月連続で下がり、景気の減速懸念が強まった。 〔日本経済新聞 記事〕

### nominal versus real — 名目と実質
*別訳: 名目・実質, 名目値と実質値 ｜ レジスター: formal*

- **定義**: 現在の価格で測った値（名目）と物価変動の影響を除いた値（実質）との区別。
- **翻訳メモ**: 名目 = nominal, 実質 = real; these are fixed prefixes attached to terms (名目GDP, 実質賃金). Never invert. 実質 always implies inflation adjustment.
- **避ける訳**: 公称と本当, リアルとノミナル
- **用例**:
  - EN: While nominal wages rose, real wages fell once inflation was taken into account.
    - JA（当局）: 名目賃金は増加した一方、物価上昇を考慮した実質賃金は減少した。 〔内閣府 月例経済報告〕
    - JA（報道）: 名目では伸びたものの、実質ベースの賃金は物価高で目減りした。 〔日本経済新聞 記事〕

### output gap — 需給ギャップ
*別訳: GDPギャップ, 需給バランス ｜ レジスター: formal*

- **定義**: 現実の生産水準と潜在的な生産水準との乖離を示す指標で、需要と供給の過不足を表す。
- **翻訳メモ**: 日本銀行 uses 需給ギャップ; 内閣府 publishes essentially the same concept as GDPギャップ. Choose the term matching the cited institution. A positive gap means demand exceeds supply.
- **避ける訳**: 産出ギャップ, アウトプットギャップ
- **用例**:
  - EN: The output gap turned positive, signaling that demand is outpacing the economy's supply capacity.
    - JA（中央銀行）: 需給ギャップはプラスに転じ、需要が供給力を上回っていることを示した。 〔日本銀行 展望レポート〕
    - JA（当局）: 内閣府が公表するGDPギャップはプラス圏となり、需要超過が続いている。 〔内閣府 月例経済報告〕

### potential growth rate — 潜在成長率
*別訳: 潜在成長力 ｜ レジスター: formal*

- **定義**: 労働や資本などの生産要素を最大限活用した場合に持続可能な経済成長率。
- **翻訳メモ**: 潜在成長率 is standard for both 日本銀行 and 内閣府. Distinct from 需給ギャップ; keep separate. Avoid confusing with 実質成長率 (actual real growth).
- **避ける訳**: 可能成長率, ポテンシャル成長率
- **用例**:
  - EN: Japan's potential growth rate is estimated at around 0.5 percent, constrained by a shrinking workforce.
    - JA（中央銀行）: 日本の潜在成長率は、労働力人口の減少を背景に0.5％程度と推計されている。 〔日本銀行 展望レポート〕
    - JA（運用会社）: 潜在成長率は0.5％前後にとどまるとみられ、人手不足が制約要因となっている。 〔野村アセットマネジメント 経済見通し〕

### real wages — 実質賃金
*別訳: 実質賃金指数 ｜ レジスター: formal*

- **定義**: 物価変動の影響を除いた、購買力ベースでみた賃金。
- **翻訳メモ**: 実質賃金 is the fixed term; contrast with 名目賃金. 厚生労働省 毎月勤労統計 is the source. Falling 実質賃金 amid nominal gains is a recurring news theme; keep the 名目/実質 distinction explicit.
- **避ける訳**: 本当の賃金, リアル賃金
- **用例**:
  - EN: Real wages declined for a fourth straight month as inflation continued to outpace pay increases.
    - JA（当局）: 実質賃金は、物価上昇が賃金の伸びを上回る状態が続き、4か月連続で減少した。 〔厚生労働省 毎月勤労統計調査〕
    - JA（報道）: 実質賃金は物価高に賃上げが追いつかず、4カ月連続でマイナスとなった。 〔NHK 経済ニュース〕

### Tankan survey — 日銀短観
*略: Tankan ｜ 別訳: 全国企業短期経済観測調査, 短観 ｜ レジスター: formal*

- **定義**: 日本銀行が四半期ごとに実施する企業の景況感などに関する統計調査。
- **翻訳メモ**: Formal name is 全国企業短期経済観測調査, universally shortened to 短観 or 日銀短観. Do not translate 'Tankan' phonetically differently; it is a fixed proper noun.
- **避ける訳**: タンカン調査, 短期観測
- **用例**:
  - EN: The Bank of Japan's Tankan survey showed the headline index for large manufacturers improving to plus 13.
    - JA（中央銀行）: 日銀短観では、大企業製造業の業況判断指数がプラス13に改善した。 〔日本銀行 全国企業短期経済観測調査〕
    - JA（報道）: 日銀が発表した短観で、大企業・製造業の景況感はプラス13に上向いた。 〔日本経済新聞 記事〕

### trade balance — 貿易収支
*別訳: 貿易黒字・赤字, 財の収支 ｜ レジスター: formal*

- **定義**: 一定期間における財の輸出額と輸入額の差額。
- **翻訳メモ**: 貿易収支 covers goods only; a surplus is 貿易黒字, a deficit 貿易赤字. Distinct from 経常収支. 財務省 貿易統計 is the official source.
- **避ける訳**: トレードバランス, 取引収支
- **用例**:
  - EN: The trade balance swung to a deficit as surging energy import costs outweighed export gains.
    - JA（当局）: 貿易収支は、エネルギー輸入額の増加が輸出の伸びを上回り、赤字に転じた。 〔財務省 貿易統計〕
    - JA（報道）: 貿易収支は資源高による輸入増で赤字となった。 〔日本経済新聞 記事〕

### unemployment rate — 失業率
*別訳: 完全失業率 ｜ レジスター: formal*

- **定義**: 労働力人口に占める、仕事に就いておらず求職活動をしている人の割合。
- **翻訳メモ**: 総務省 publishes the official series as 完全失業率; general reporting often shortens to 失業率. Use 完全失業率 when citing the statistic precisely.
- **避ける訳**: 無職率, 失職率
- **用例**:
  - EN: The unemployment rate held steady at 2.5 percent, near a three-decade low.
    - JA（当局）: 完全失業率は2.5％で横ばいとなり、約30年ぶりの低水準近辺にとどまった。 〔総務省 労働力調査〕
    - JA（報道）: 失業率は2.5％と前月から横ばいで、歴史的な低水準が続いている。 〔共同通信 経済記事〕

## Central banking & monetary policy

### Negative interest rate policy — マイナス金利政策
*略: NIRP ｜ 別訳: マイナス金利付き量的・質的金融緩和 ｜ レジスター: formal*

- **定義**: 中央銀行が、金融機関の当座預金の一部に対してマイナスの金利を適用する政策。
- **翻訳メモ**: Standard term マイナス金利政策 across all registers. The BOJ's formal 2016 framework name is マイナス金利付き量的・質的金融緩和 — use the full form when translating the program's official title. 'To apply a negative rate' is マイナス金利を適用する. Do not translate as 負の金利政策 (calque) except in academic math contexts.
- **避ける訳**: 負の金利政策, 陰性金利政策
- **用例**:
  - EN: The Bank of Japan ended its negative interest rate policy in March 2024.
    - JA（報道）: 日本銀行は2024年3月にマイナス金利政策を解除した。 〔日本経済新聞 記事〕
    - JA（中央銀行）: 日本銀行は、金融機関の当座預金の一部に適用してきたマイナス金利を解除することを決定した。 〔日本銀行（金融政策決定会合 声明文）〕
    - JA（運用会社）: 日銀はマイナス金利付き量的・質的金融緩和を終了し、政策金利をプラス圏へ引き上げた。 〔運用会社 金利ストラテジーレポート〕

### Policy interest rate — 政策金利
*別訳: 誘導目標金利, 政策金利の誘導目標 ｜ レジスター: formal*

- **定義**: 中央銀行が金融政策を運営するために設定する短期の基準金利。
- **翻訳メモ**: Standard rendering is 政策金利 in virtually all registers. For the Fed, 'federal funds rate target' becomes フェデラルファンド（FF）金利の誘導目標; the act of raising/lowering is 利上げ / 利下げ. When the sentence stresses the target range, use 誘導目標 or 誘導目標レンジ. Avoid the literal 方針金利.
- **避ける訳**: 方針金利, 政策的利子率
- **用例**:
  - EN: The Federal Reserve raised its policy interest rate by 25 basis points.
    - JA（報道）: 米連邦準備制度理事会（FRB）は政策金利を0.25％引き上げた。 〔日本経済新聞 記事〕
    - JA（運用会社）: FRBはフェデラルファンド金利の誘導目標を25ベーシスポイント引き上げた。 〔運用会社 マクロ経済レポート〕
    - JA（当局）: 連邦準備制度は政策金利を0.25％ポイント引き上げることを決定した。 〔IMF 対外報告書 邦訳〕

### Quantitative and qualitative monetary easing — 量的・質的金融緩和
*略: QQE ｜ 別訳: 量的・質的緩和, 異次元緩和 ｜ レジスター: formal*

- **定義**: 日本銀行が実施した、マネタリーベースの量的拡大と資産買入れの質的な変化を組み合わせた大規模金融緩和策。
- **翻訳メモ**: Official BOJ term is 量的・質的金融緩和 (keep the nakaguro between 量的 and 質的). News often shortens to 量的・質的緩和 or uses the colloquial 異次元緩和 ('different-dimension easing'), which is journalistic and should not appear in official/institutional translation. QQE is the standard abbreviation.
- **避ける訳**: 量的および質的な緩和政策, 数量的質的緩和
- **用例**:
  - EN: Under quantitative and qualitative monetary easing, the Bank expanded the monetary base at an annual pace of about 80 trillion yen.
    - JA（中央銀行）: 量的・質的金融緩和のもとで、日本銀行はマネタリーベースを年間約80兆円のペースで拡大した。 〔日本銀行（金融政策決定会合 声明文）〕
    - JA（報道）: いわゆる異次元緩和のもと、日銀はマネタリーベースを年約80兆円増やしてきた。 〔ロイター 記事〕

### Tapering — テーパリング
*別訳: 資産買入れの段階的縮小, 量的緩和の縮小 ｜ レジスター: formal*

- **定義**: 中央銀行が緩和的な姿勢を維持しつつ、資産買入れのペースを段階的に縮小すること。
- **翻訳メモ**: テーパリング is the standard katakana term in news and market reports. Official/formal documents often spell out 資産買入れの段階的な縮小 or 国債買入れの減額 (the BOJ's own 2024 wording). Distinguish from 出口戦略 (exit strategy, broader) and from 量的引き締め／QT (balance-sheet shrinkage, which is stronger). Do not translate as 先細り.
- **避ける訳**: 先細り, テーパー
- **用例**:
  - EN: The central bank signaled it would begin tapering its bond purchases later this year.
    - JA（中央銀行）: 中央銀行は年内に国債買入れの減額を開始する方針を示した。 〔日本銀行（金融政策決定会合 声明文）〕
    - JA（報道）: 中銀は年内に債券買い入れのテーパリング（段階的縮小）に着手すると示唆した。 〔ロイター 記事〕

### Yield curve control — イールドカーブ・コントロール
*略: YCC ｜ 別訳: 長短金利操作, 長短金利操作付き量的・質的金融緩和 ｜ レジスター: formal*

- **定義**: 中央銀行が短期の政策金利に加え、長期金利の水準やレンジを目標として国債利回りを操作する金融政策の枠組み。
- **翻訳メモ**: The BOJ's own official term is 長短金利操作 (with イールドカーブ・コントロール given parenthetically). In BOJ statements use 長短金利操作; the katakana イールドカーブ・コントロール and the abbreviation YCC dominate in market and news writing. Do not expand the acronym literally as 利回り曲線制御.
- **避ける訳**: 利回り曲線制御, 収益率曲線管理
- **用例**:
  - EN: The Bank will continue with yield curve control, allowing 10-year JGB yields to move within a certain range.
    - JA（中央銀行）: 日本銀行は、10年物国債金利が一定の範囲内で推移することを許容しつつ、長短金利操作を継続する。 〔日本銀行（金融政策決定会合 声明文）〕
    - JA（報道）: 日銀は、10年物国債利回りが一定レンジ内で動くことを容認し、イールドカーブ・コントロール（YCC）を続ける方針だ。 〔ロイター 記事〕
    - JA（運用会社）: 日銀は10年金利の変動幅を一定程度許容しつつYCCを維持するとみられる。 〔運用会社 債券ストラテジーレポート〕

## Equity investing

### Dividend yield — 配当利回り
*別訳: 予想配当利回り, 株式配当利回り ｜ レジスター: formal*

- **定義**: 株式の年間配当金を株価で割って算出する、株価に対する配当の割合。
- **翻訳メモ**: 配当利回り applies to STOCKS. Do NOT use for fund payouts: an investment trust's distribution yield is 分配金利回り, a different term. Conflating 配当利回り and 分配金利回り is a common and serious error. 'Forward/expected' is 予想配当利回り.
- **避ける訳**: 分配金利回り, 利子利回り
- **用例**:
  - EN: The stock offers a dividend yield of around 3.5%.
    - JA（報道）: 同社株式の配当利回りは約3.5％となっています。 〔株式市況記事（報道）〕
    - JA（運用会社）: 予想配当利回りは3.5％程度で推移している。 〔個別銘柄レポート（運用会社）〕

### Price-to-book ratio — 株価純資産倍率
*略: PBR, P/B ｜ 別訳: PBR, 株価純資産倍率（PBR） ｜ レジスター: formal*

- **定義**: 1株当たり純資産に対して株価が何倍かを示す、株式の割安・割高を判断するバリュエーション指標。
- **翻訳メモ**: PBR is widely used untranslated in Japanese; the full term is 株価純資産倍率. Note the 'book value' here (純資産, shareholders' equity) is company-level and unrelated to a fund's 純資産総額. Expressed in 倍 (times), e.g. 1.2倍. A PBR below 1 (1倍割れ) is a notable topic in Japanese markets.
- **避ける訳**: 株価収益率, PER
- **用例**:
  - EN: Many Japanese companies still trade below a price-to-book ratio of one.
    - JA（報道）: 日本企業の多くは依然としてPBR（株価純資産倍率）1倍を下回る水準で取引されている。 〔株式市況記事（報道）〕
    - JA（運用会社）: 当該銘柄のPBRは0.8倍と、純資産価値を下回っている。 〔個別銘柄レポート（運用会社）〕

### Return on equity — 自己資本利益率
*略: ROE ｜ 別訳: ROE, 株主資本利益率 ｜ レジスター: formal*

- **定義**: 当期純利益を自己資本で割って算出する、株主資本をどれだけ効率的に利益に結び付けているかを示す収益性の指標。
- **翻訳メモ**: ROE is very commonly used untranslated. Full term is 自己資本利益率 (or 株主資本利益率). Expressed as a percentage (％). Distinguish from ROA (総資産利益率). Japanese corporate governance discussions frequently reference ROE 8％ as a benchmark.
- **避ける訳**: 総資産利益率, ROA
- **用例**:
  - EN: The company targets a return on equity of at least 10%.
    - JA（報道）: 同社はROE（自己資本利益率）10％以上を目標に掲げている。 〔株式市況記事（報道）〕
    - JA（運用会社）: 当該企業の自己資本利益率（ROE）は改善傾向にある。 〔個別銘柄レポート（運用会社）〕

## Fund operations

### Net asset value per unit — 基準価額
*略: NAV per unit ｜ 別訳: 1万口当たり基準価額 ｜ レジスター: formal*

- **定義**: 投資信託の1口（通常は1万口）当たりの値段で、純資産総額を総口数で割って算出される。
- **翻訳メモ**: Translate 'NAV per unit' as 基準価額, NOT 純資産総額. 基準価額 is the per-unit price quoted daily on fact sheets; 純資産総額 is fund size. Japanese funds usually quote per 10,000 units (1万口当たり). Never render as 純資産価値 in this context.
- **避ける訳**: 純資産総額, 純資産価値, 基準価格
- **用例**:
  - EN: The fund's net asset value per unit was 12,345 yen as of the end of the month.
    - JA（運用会社）: 当ファンドの基準価額は月末時点で12,345円となりました。 〔投資信託 月次レポート（運用会社）〕
    - JA（運用会社）: 基準価額（1万口当たり）は月末時点で12,345円でした。 〔交付目論見書（運用会社）〕

### Rebalancing — リバランス
*別訳: 資産配分の調整, リバランシング ｜ レジスター: formal*

- **定義**: 資産の売買を通じて、ポートフォリオの各資産の構成比率を目標配分に戻す調整のこと。
- **翻訳メモ**: リバランス (katakana) is the standard term used by GPIF and asset managers alike. 資産配分の調整 works as a plain gloss. GPIF describes bringing weights back to the policy allocation (基本ポートフォリオ) via リバランス. Do not translate as 再調整 alone, which is vaguer.
- **避ける訳**: 再均衡, 組み替え
- **用例**:
  - EN: The fund rebalances its portfolio back to target weights on a quarterly basis.
    - JA（運用会社）: 当ファンドは四半期ごとにポートフォリオを目標比率へリバランスします。 〔投資信託 月次レポート（運用会社）〕
    - JA（GPIF）: 資産構成割合を基本ポートフォリオに近づけるためリバランスを行う。 〔GPIF 業務概況書〕

### Total net assets — 純資産総額
*略: AUM ｜ 別訳: 純資産額, ファンドの純資産 ｜ レジスター: formal*

- **定義**: ファンドの保有資産の時価総額から負債を差し引いた総額で、ファンドの規模を表す。
- **翻訳メモ**: 純資産総額 is the whole-fund figure (fund size / AUM), NOT the per-unit price. Do not conflate with 基準価額. Often stated in 億円 or 百万円 units in Japanese reports. 'AUM' at firm level may also be 運用資産残高.
- **避ける訳**: 基準価額, 総資産
- **用例**:
  - EN: Total net assets of the fund reached 250 billion yen.
    - JA（運用会社）: ファンドの純資産総額は2,500億円に達しました。 〔投資信託 月次レポート（運用会社）〕
    - JA（運用会社）: 純資産総額は2,500億円となった。 〔運用報告書（運用会社）〕

### Trust fee — 信託報酬
*別訳: 運用管理費用, 運用管理費用（信託報酬） ｜ レジスター: formal*

- **定義**: 投資信託の運用にかかる年間の管理費用で、信託財産から日々差し引かれ、運用会社・受託会社・販売会社に配分される。
- **翻訳メモ**: 信託報酬 is the standard term; disclosure documents increasingly write 運用管理費用（信託報酬）. Usually expressed as an annual rate (年率) including consumption tax (税込). Do not translate as 手数料 alone (that suggests one-off sales commission, 販売手数料).
- **避ける訳**: 販売手数料, 手数料
- **用例**:
  - EN: The trust fee is 0.55% per annum (including tax) of net assets.
    - JA（運用会社）: 信託報酬は純資産総額に対して年率0.55％（税込）です。 〔交付目論見書（運用会社）〕
    - JA（運用会社）: 運用管理費用（信託報酬）は年0.55％（税込）となります。 〔投資信託 販売用資料（販売会社）〕

## Performance measurement

### Active share — アクティブシェア
*別訳: アクティブ・シェア ｜ レジスター: formal*

- **定義**: ポートフォリオの構成銘柄がベンチマークとどれだけ異なるかを示す割合で、アクティブ運用の度合いを表す。
- **翻訳メモ**: Rendered in katakana アクティブシェア (or with a middle dot アクティブ・シェア); no established kanji translation. Distinct from トラッキングエラー: active share measures holdings difference, not return volatility. Keep the term in katakana and add a brief gloss on first use if the audience is retail.
- **避ける訳**: アクティブ比率
- **用例**:
  - EN: A high active share suggests the manager deviates substantially from the index.
    - JA（運用会社）: アクティブシェアが高いことは、運用者がインデックスから大きく乖離していることを示唆します。 〔投資信託 運用レポート（運用会社）〕
    - JA（運用会社）: アクティブ・シェアの水準から、指数対比での銘柄選択の積極度が読み取れる。 〔運用戦略説明資料（運用会社）〕

### Alpha — アルファ
*略: α ｜ 別訳: 超過収益, 超過リターン ｜ レジスター: formal*

- **定義**: ベンチマークやリスク要因から説明される水準を上回る超過収益（超過リターン）。
- **翻訳メモ**: アルファ in katakana is standard; α symbol common in reports. When the meaning is simply excess return, 超過収益 / 超過リターン is natural. Distinguish from ベータ (market exposure). Do not translate as 利益.
- **避ける訳**: 利益, 利回り
- **用例**:
  - EN: The strategy seeks to generate consistent alpha through stock selection.
    - JA（運用会社）: 当戦略は銘柄選択を通じて安定的なアルファ（超過収益）の獲得を目指します。 〔投資信託 運用レポート（運用会社）〕
    - JA（運用会社）: 銘柄選択によって超過リターンの獲得を狙う。 〔運用戦略説明資料（運用会社）〕

### Benchmark — ベンチマーク
*別訳: 指標, 運用基準指標 ｜ レジスター: formal*

- **定義**: ファンドやポートフォリオの運用成果を測る基準となる指標（インデックス）。
- **翻訳メモ**: ベンチマーク is standard and widely used as-is in katakana. When 'benchmark index' is meant, ベンチマーク（指標）or 対象インデックス may fit. GPIF uses ベンチマーク for its policy indices. Avoid translating as 基準 alone, which is ambiguous.
- **避ける訳**: 基準価額, 基準
- **用例**:
  - EN: The fund aims to outperform its benchmark over the medium to long term.
    - JA（運用会社）: 当ファンドは中長期的にベンチマークを上回る運用成果を目指します。 〔投資信託 月次レポート（運用会社）〕
    - JA（GPIF）: 各資産のベンチマーク収益率を上回ることを目標とする。 〔GPIF 業務概況書〕

### Information ratio — インフォメーション・レシオ
*略: IR ｜ 別訳: インフォメーションレシオ, 情報比 ｜ レジスター: formal*

- **定義**: ベンチマークに対する超過収益をトラッキングエラーで割った、アクティブ運用のリスク調整後リターンの指標。
- **翻訳メモ**: Katakana インフォメーション・レシオ is standard; GPIF explains it as 超過収益率をトラッキングエラーで除した値. Abbreviation IR can clash with 投資家向け広報 (Investor Relations), so avoid the bare 'IR' in Japanese without context. Do not conflate with シャープ・レシオ (uses total risk, not tracking error).
- **避ける訳**: 情報比率, IR（投資家向け広報）
- **用例**:
  - EN: A higher information ratio indicates more efficient active management.
    - JA（運用会社）: インフォメーション・レシオが高いほど、効率的なアクティブ運用であることを示します。 〔投資信託 運用レポート（運用会社）〕
    - JA（GPIF）: 超過収益率をトラッキングエラーで除したインフォメーション・レシオで運用効率を評価する。 〔GPIF 業務概況書〕

### Sharpe ratio — シャープ・レシオ
*別訳: シャープレシオ, シャープ比率 ｜ レジスター: formal*

- **定義**: リスクフリー・レートを上回る超過収益を収益率の標準偏差で割った、リスク調整後リターンの指標。
- **翻訳メモ**: Standard katakana rendering is シャープ・レシオ (middle dot) or シャープレシオ. Higher is better (risk-adjusted efficiency). Do not translate 'ratio' as 比率 in the compound name; keep レシオ. Explain as リスク1単位当たりの超過リターン if a gloss is needed.
- **避ける訳**: 鋭い比率, シャープ比
- **用例**:
  - EN: The fund achieved a Sharpe ratio of 1.2 over the past three years.
    - JA（運用会社）: 当ファンドは過去3年間でシャープ・レシオ1.2を達成しました。 〔投資信託 運用レポート（運用会社）〕
    - JA（運用会社）: 過去3年のシャープレシオは1.2であった。 〔運用報告書（運用会社）〕

### Total return — トータルリターン
*略: TR ｜ 別訳: 総収益率, 配当込みリターン ｜ レジスター: formal*

- **定義**: 一定期間における値上がり益と配当・分配金などのインカムを合わせた投資全体の収益率。
- **翻訳メモ**: トータルリターン (katakana) is standard; for indices, 配当込み (dividends-included) is the key qualifier, e.g. 配当込みTOPIX. Contrast with 価格リターン (price return). In fund fact sheets, 分配金再投資後の基準価額 conveys the same idea for trusts.
- **避ける訳**: 合計利回り, 総利益
- **用例**:
  - EN: On a total return basis, the fund gained 15% over the year.
    - JA（運用会社）: トータルリターンベースで、当ファンドは1年間で15％上昇しました。 〔投資信託 月次レポート（運用会社）〕
    - JA（運用会社）: 分配金再投資後のトータルリターンは年間で15％となった。 〔運用報告書（運用会社）〕

## Risk management

### Beta — ベータ
*略: β ｜ 別訳: ベータ値, 市場感応度 ｜ レジスター: formal*

- **定義**: 個別証券やポートフォリオが市場全体の変動に対してどの程度反応するかを示す感応度の指標。
- **翻訳メモ**: ベータ / ベータ値 in katakana is standard; β symbol common. 市場感応度 works as an explanatory gloss. A beta of 1 means market-equivalent sensitivity (市場並み). Do not confuse with アルファ.
- **避ける訳**: 利回り
- **用例**:
  - EN: The fund has a beta of 0.9 relative to the TOPIX.
    - JA（運用会社）: 当ファンドのTOPIXに対するベータは0.9です。 〔投資信託 月次レポート（運用会社）〕
    - JA（運用会社）: TOPIX対比のベータ値は0.9となっている。 〔運用報告書（運用会社）〕

### Maximum drawdown — 最大ドローダウン
*略: MaxDD ｜ 別訳: 最大下落率, 最大資産下落率 ｜ レジスター: formal*

- **定義**: 一定期間において、資産価値が過去の最高値から最安値まで下落した最大の下落幅（率）。
- **翻訳メモ**: 最大ドローダウン (katakana) is common in performance reports; 最大下落率 is a plainer alternative. Expressed as a negative percentage. Do not translate as 最大損失 (that implies realised loss, not peak-to-trough).
- **避ける訳**: 最大損失, 最大引き下げ
- **用例**:
  - EN: The strategy's maximum drawdown during the period was -18%.
    - JA（運用会社）: 当戦略の期間中の最大ドローダウンは-18％でした。 〔投資信託 運用レポート（運用会社）〕
    - JA（運用会社）: 期間中の最大下落率はマイナス18％となった。 〔運用報告書（運用会社）〕

### Tracking error — トラッキングエラー
*略: TE ｜ 別訳: 超過収益率の標準偏差, 追跡誤差 ｜ レジスター: formal*

- **定義**: ポートフォリオの収益率とベンチマークの収益率の差（超過収益率）の標準偏差で、指標への連動度合いを示すリスク指標。
- **翻訳メモ**: GPIF often defines it as 超過収益率の標準偏差; asset managers use katakana トラッキングエラー. 追跡誤差 appears in academic contexts. Keep as a risk measure; do not confuse with アクティブリターン (the excess return itself).
- **避ける訳**: 追跡エラー, 誤差
- **用例**:
  - EN: The portfolio is managed to keep tracking error within 1% per annum.
    - JA（運用会社）: 当ポートフォリオはトラッキングエラーを年率1％以内に抑えて運用します。 〔投資信託 月次レポート（運用会社）〕
    - JA（GPIF）: 超過収益率の標準偏差（トラッキングエラー）を一定範囲内に管理している。 〔GPIF 業務概況書〕

## Asset management business

### Assets under management (AUM) — 運用資産残高
*略: AUM ｜ 別訳: 運用資産額, 預り資産残高 ｜ レジスター: formal*

- **定義**: 運用会社が顧客に代わって運用する投資資産の時価総額。
- **翻訳メモ**: Standard rendering is 運用資産残高; 残高 conveys the point-in-time balance. 預り資産残高 is used when emphasising client-entrusted assets (retail/brokerage). AUM is often kept as-is in Japanese text after first defining it. Avoid the loanword アセット・アンダー・マネジメント; abbreviation AUM is acceptable inline.
- **避ける訳**: 管理資産, 資産運用
- **用例**:
  - EN: The firm's assets under management grew to 250 trillion yen at the end of the fiscal year.
    - JA（GPIF）: 当法人の運用資産残高は、年度末時点で250兆円に増加した。 〔GPIF 業務概況書〕
    - JA（運用会社）: 当社の運用資産残高（AUM）は期末に250兆円となった。 〔運用会社 統合報告書〕
  - EN: AUM is a key indicator of an asset manager's scale.
    - JA（当局）: 運用資産残高は、運用会社の規模を示す重要な指標である。 〔金融庁 モニタリングレポート〕
    - JA（報道）: 運用資産残高（AUM）は運用会社の事業規模を測る主要指標だ。 〔日本経済新聞〕

### Discretionary investment management — 投資一任
*略: DIM ｜ 別訳: 投資一任契約, 投資一任業務 ｜ レジスター: formal*

- **定義**: 顧客が運用会社に投資判断とその執行を全面的に委ねる契約形態。
- **翻訳メモ**: 投資一任 is the precise legal term under the Financial Instruments and Exchange Act (金融商品取引法); the full contract form is 投資一任契約. Do not use the loanword. 'Discretionary investment management business' = 投資運用業／投資一任業務.
- **避ける訳**: 任意運用, 裁量投資
- **用例**:
  - EN: The pension fund entered into a discretionary investment management contract with the manager.
    - JA（運用会社）: 当該年金基金は運用会社と投資一任契約を締結した。 〔運用会社 開示資料〕
    - JA（報道）: 年金基金は運用会社と投資一任契約を結んだ。 〔日本経済新聞〕
  - EN: Discretionary investment management is regulated under the Financial Instruments and Exchange Act.
    - JA（当局）: 投資一任業務は金融商品取引法に基づき規制される。 〔金融庁 監督指針〕

### Investment mandate — 運用委託
*別訳: 運用受託, 投資マンデート, 運用委託契約 ｜ レジスター: formal*

- **定義**: 資産保有者が定めた目的や制約に従って運用会社に資産運用を委ねる権限および運用指針。
- **翻訳メモ**: From the asset owner's side use 運用委託; from the manager's side 運用受託. GPIF speaks of 運用受託機関 (external managers). The loanword マンデート/投資マンデート appears in industry jargon but a translated form is preferred in formal text. 'Mandate award' = 運用委託先の選定.
- **避ける訳**: 投資命令, 運用指示のみ
- **用例**:
  - EN: The fund awarded a global equity mandate to three external managers.
    - JA（GPIF）: 当法人はグローバル株式の運用を3社の運用受託機関に委託した。 〔GPIF 業務概況書〕
    - JA（運用会社）: 同基金はグローバル株式のマンデートを3社の外部運用会社に委託した。 〔運用会社 開示資料〕
  - EN: The investment mandate specifies the benchmark and risk limits.
    - JA（運用会社）: 運用委託契約では、ベンチマークとリスク許容度を定めている。 〔運用会社 統合報告書〕

## ESG & sustainable investing

### ESG integration — ESGインテグレーション
*別訳: ESGの統合, ESG要素の投資判断への組込み ｜ レジスター: formal*

- **定義**: 環境・社会・ガバナンスの要素を投資分析および投資判断に体系的に組み込むこと。
- **翻訳メモ**: The loanword ESGインテグレーション is standard among asset managers and GPIF. A descriptive translation ESGの統合／ESG要素の投資プロセスへの組込み is used when explaining the concept. ESG itself is always left as ESG (not translated). Keep インテグレーション as katakana.
- **避ける訳**: ESG融合, 環境社会統治統合
- **用例**:
  - EN: ESG integration is applied across all actively managed equity strategies.
    - JA（運用会社）: ESGインテグレーションは、すべてのアクティブ運用の株式戦略に適用される。 〔運用会社 スチュワードシップ報告〕
    - JA（GPIF）: 全てのアクティブ株式運用においてESG要素を投資判断に組み込んでいる。 〔GPIF ESG活動報告〕
  - EN: The manager describes its approach to ESG integration in the report.
    - JA（運用会社）: 同社は報告書の中でESGインテグレーションへの取組みを説明している。 〔運用会社 統合報告書〕

### Materiality — マテリアリティ
*別訳: 重要性, 重要課題 ｜ レジスター: formal*

- **定義**: 投資判断や企業価値に影響を及ぼすほど重要なESG課題や財務事項を特定するという考え方。
- **翻訳メモ**: In accounting/disclosure contexts, 重要性 is standard. In ESG/sustainability contexts the loanword マテリアリティ is very common, especially for 'material issues' = マテリアリティ（重要課題）. 'Double materiality' = ダブルマテリアリティ. Choose 重要性 for accounting, マテリアリティ for ESG strategy. Do not translate as 物質性.
- **避ける訳**: 物質性, 実質性
- **用例**:
  - EN: The company identified climate change as a material issue.
    - JA（運用会社）: 同社は気候変動をマテリアリティ（重要課題）として特定した。 〔事業会社 統合報告書〕
    - JA（報道）: 当社は気候変動を重要課題と位置づけた。 〔日本経済新聞〕
  - EN: Materiality assessment guides our ESG integration.
    - JA（運用会社）: マテリアリティ評価が当社のESGインテグレーションの指針となる。 〔運用会社 スチュワードシップ報告〕
    - JA（当局）: 重要性の評価に基づきESGを投資判断に統合している。 〔金融庁 サステナビリティ開示〕

### Net zero — ネットゼロ
*別訳: 実質ゼロ, 温室効果ガス排出実質ゼロ ｜ レジスター: formal*

- **定義**: 温室効果ガスの排出量と除去量が均衡し、大気への正味の排出がゼロとなる状態。
- **翻訳メモ**: The loanword ネットゼロ is standard in finance/investment contexts (e.g. ネットゼロ目標). Government/policy and news often use 実質ゼロ or カーボンニュートラル for the broader concept. Note ネットゼロ (net zero) vs カーボンニュートラル (carbon neutral) are related but not identical; keep the loanword for investor commitments.
- **避ける訳**: 純ゼロ, 正味零
- **用例**:
  - EN: The asset manager committed to achieving net zero emissions across its portfolio by 2050.
    - JA（運用会社）: 当社は2050年までにポートフォリオ全体でネットゼロを達成することにコミットした。 〔運用会社 スチュワードシップ報告〕
    - JA（報道）: 同運用会社は2050年までに運用資産の温室効果ガス排出量を実質ゼロにする目標を掲げた。 〔日本経済新聞〕
  - EN: Net zero targets are increasingly common among institutional investors.
    - JA（GPIF）: ネットゼロ目標を掲げる機関投資家が増えている。 〔GPIF ESG活動報告〕

### Task Force on Climate-related Financial Disclosures (TCFD) — 気候関連財務情報開示タスクフォース
*略: TCFD ｜ 別訳: TCFD ｜ レジスター: formal*

- **定義**: ガバナンス・戦略・リスク管理・指標の各分野で気候関連の財務リスクと機会の開示を求める国際的な枠組み。
- **翻訳メモ**: The full form is 気候関連財務情報開示タスクフォース, but the abbreviation TCFD is overwhelmingly used in running text after first mention. Often written as TCFD（気候関連財務情報開示タスクフォース） on first use. 'TCFD recommendations' = TCFD提言.
- **避ける訳**: 気候タスクフォース, TCFD委員会
- **用例**:
  - EN: The company discloses climate risks in line with the TCFD recommendations.
    - JA（運用会社）: 同社はTCFD提言に沿って気候関連リスクを開示している。 〔事業会社 統合報告書〕
    - JA（当局）: TCFD提言に基づき気候変動リスクの開示を行う。 〔金融庁 コーポレートガバナンス・コード〕
  - EN: We support the TCFD framework as a signatory.
    - JA（GPIF）: 当法人はTCFDへの賛同機関として本枠組みを支持している。 〔GPIF ESG活動報告〕

### Transition finance — トランジション・ファイナンス
*別訳: 移行金融, 気候トランジション・ファイナンス ｜ レジスター: formal*

- **定義**: 排出量の多い企業が低炭素・脱炭素型の事業モデルへ段階的に移行するのを支援する資金供給。
- **翻訳メモ**: The loanword トランジション・ファイナンス is the established term, used by the FSA and METI in official guidance; the translated 移行金融 is rare. Keep as katakana. 'Transition bond' = トランジション・ボンド.
- **避ける訳**: 移行資金, 過渡的融資
- **用例**:
  - EN: Transition finance plays a key role in decarbonising hard-to-abate sectors.
    - JA（当局）: トランジション・ファイナンスは、脱炭素が困難なセクターの排出削減に重要な役割を果たす。 〔金融庁 トランジション・ファイナンス関連文書〕
    - JA（報道）: 移行が難しい産業の脱炭素にはトランジション・ファイナンスが鍵となる。 〔日本経済新聞〕
  - EN: The fund allocates capital to transition finance opportunities.
    - JA（運用会社）: 当ファンドはトランジション・ファイナンスの投資機会に資金を配分している。 〔運用会社 統合報告書〕

## Stewardship & engagement

### Engagement — エンゲージメント
*別訳: 建設的な対話, 目的を持った対話, 対話 ｜ レジスター: formal*

- **定義**: 機関投資家が投資先企業の企業価値向上と持続的成長を目的として行う目的を持った対話。
- **翻訳メモ**: Key style split: asset managers use the loanword エンゲージメント; the FSA/regulators and the Stewardship Code prefer 建設的な対話 or 目的を持った対話（エンゲージメント）. Often both are shown together on first use. Choose per source institution.
- **避ける訳**: 婚約, 関与
- **用例**:
  - EN: Through engagement, we encourage investee companies to improve their climate disclosure.
    - JA（運用会社）: エンゲージメントを通じて、投資先企業に気候関連開示の充実を促している。 〔運用会社 スチュワードシップ報告〕
    - JA（当局）: 建設的な対話（エンゲージメント）を通じ、投資先企業に気候関連情報の開示改善を働きかけている。 〔金融庁 スチュワードシップ・コード〕
    - JA（GPIF）: 投資先企業との対話を通じて、気候変動に関する情報開示の向上を促す。 〔GPIF スチュワードシップ活動報告〕
  - EN: The number of engagement meetings increased year on year.
    - JA（運用会社）: エンゲージメント面談の実施件数は前年比で増加した。 〔運用会社 統合報告書〕
    - JA（報道）: 投資先企業との対話の実施回数は前年から増加した。 〔日本経済新聞〕

### Proxy voting — 議決権行使
*別訳: 議決権の行使, 議決権行使（プロキシー・ボーティング） ｜ レジスター: formal*

- **定義**: 機関投資家が顧客のために保有する株式に付随する議決権を投資先企業の株主総会において行使すること。
- **翻訳メモ**: 議決権行使 is the firmly established translation across all institutions; the loanword プロキシー・ボーティング is rarely used and only as a gloss. Translate, do not transliterate. 'Proxy voting guidelines' = 議決権行使基準／議決権行使ガイドライン.
- **避ける訳**: 代理投票, 委任投票
- **用例**:
  - EN: We exercise proxy voting rights in accordance with our voting guidelines.
    - JA（運用会社）: 当社は議決権行使基準に従って議決権を行使している。 〔運用会社 スチュワードシップ報告〕
    - JA（GPIF）: 議決権行使ガイドラインに基づき議決権を行使する。 〔GPIF スチュワードシップ活動報告〕
  - EN: The fund voted against the re-election of several directors.
    - JA（報道）: 同ファンドは複数の取締役の再任に反対の議決権を行使した。 〔日本経済新聞〕
    - JA（運用会社）: 当ファンドは一部取締役の再任議案に反対した。 〔運用会社 議決権行使結果〕

### Stewardship — スチュワードシップ
*別訳: 受託者責任に基づく責任ある機関投資家の役割 ｜ レジスター: formal*

- **定義**: 機関投資家が顧客・受益者の中長期的な投資リターン拡大のために責任を持って資産を管理・運用する活動。
- **翻訳メモ**: The katakana loanword スチュワードシップ is the established convention, standardised by the Japanese Stewardship Code; do not translate literally. A translated gloss such as 責任ある機関投資家の諸原則 appears only as an explanatory description, not as the term itself.
- **避ける訳**: 執事の職務, 管理責任
- **用例**:
  - EN: Stewardship activities aim to promote the sustainable growth of investee companies.
    - JA（GPIF）: スチュワードシップ活動は、投資先企業の持続的成長を促すことを目的とする。 〔GPIF スチュワードシップ活動報告〕
    - JA（当局）: スチュワードシップ責任を果たすため、投資先企業との建設的な対話を行う。 〔金融庁 スチュワードシップ・コード〕
  - EN: We disclose our stewardship policy on our website.
    - JA（運用会社）: 当社はスチュワードシップに関する方針をウェブサイトで開示している。 〔運用会社 スチュワードシップ報告〕

### Universal owner — ユニバーサル・オーナー
*別訳: ユニバーサルオーナー ｜ レジスター: formal*

- **定義**: 広範に分散したポートフォリオを通じて経済全体を保有するに等しい大規模・長期の機関投資家であり、市場全体の持続可能性に利害を持つ投資家。
- **翻訳メモ**: The loanword ユニバーサル・オーナー is the established convention, strongly associated with GPIF's investment philosophy; do not translate literally. GPIF frequently uses it alongside its explanation. The related concept 'universal ownership' = ユニバーサル・オーナーシップ.
- **避ける訳**: 普遍的所有者, 総合所有者
- **用例**:
  - EN: As a universal owner, the fund seeks to improve the sustainability of the entire market.
    - JA（GPIF）: 当法人はユニバーサル・オーナーとして、市場全体の持続可能性の向上を目指している。 〔GPIF ESG活動報告〕
    - JA（報道）: ユニバーサル・オーナーである年金基金は、経済全体の長期的な安定を重視する。 〔日本経済新聞〕
  - EN: Universal owners have an incentive to address systemic risks such as climate change.
    - JA（運用会社）: ユニバーサル・オーナーは、気候変動などのシステミックリスクに対処する誘因を持つ。 〔運用会社 スチュワードシップ報告〕

## Regulation & governance

### Client-oriented business conduct — 顧客本位の業務運営
*別訳: フィデューシャリー・デューティー, 顧客本位 ｜ レジスター: formal*

- **定義**: 金融事業者が顧客の最善の利益を第一に業務を行うことを求める金融庁の原則。
- **翻訳メモ**: 顧客本位の業務運営 is the official FSA term (原則 = 顧客本位の業務運営に関する原則). It reframes the earlier loanword フィデューシャリー・デューティー into Japanese; in FSA contexts use 顧客本位の業務運営. Do not translate as 顧客中心主義 (marketing tone).
- **避ける訳**: 顧客中心主義, 顧客第一主義
- **用例**:
  - EN: Financial institutions must establish a policy on client-oriented business conduct.
    - JA（当局）: 金融事業者は顧客本位の業務運営に関する方針を策定しなければならない。 〔金融庁 顧客本位の業務運営に関する原則〕
    - JA（報道）: 各金融機関は顧客本位の業務運営方針を定める必要がある。 〔日本経済新聞〕
  - EN: The firm reports annually on its client-oriented business conduct.
    - JA（運用会社）: 当社は顧客本位の業務運営に関する取組状況を毎年報告している。 〔運用会社 開示資料〕

### Corporate Governance Code — コーポレートガバナンス・コード
*略: CGC ｜ 別訳: コーポレート・ガバナンス・コード ｜ レジスター: formal*

- **定義**: 上場企業の実効的なコーポレートガバナンスを促すために東京証券取引所と金融庁が策定した原則。
- **翻訳メモ**: The official name is the loanword コーポレートガバナンス・コード. Do not translate to 企業統治規範. Applies on a 'comply or explain' (コンプライ・オア・エクスプレイン) basis. Pairs with the Stewardship Code.
- **避ける訳**: 企業統治規範, 企業統治コード
- **用例**:
  - EN: Listed companies are expected to comply with the Corporate Governance Code or explain non-compliance.
    - JA（当局）: 上場会社はコーポレートガバナンス・コードを遵守するか、遵守しない理由を説明することが求められる。 〔東京証券取引所 コーポレートガバナンス・コード〕
    - JA（報道）: 上場企業はコーポレートガバナンス・コードへの対応を求められる。 〔日本経済新聞〕
  - EN: The revised Corporate Governance Code strengthened board independence requirements.
    - JA（当局）: 改訂されたコーポレートガバナンス・コードは、取締役会の独立性に関する要請を強化した。 〔金融庁 フォローアップ会議〕

### Fiduciary duty — 受託者責任
*別訳: フィデューシャリー・デューティー, 顧客本位の業務運営 ｜ レジスター: formal*

- **定義**: 運用会社や受託者が顧客・受益者の最善の利益のために行動すべき法的・倫理的義務。
- **翻訳メモ**: 受託者責任 is the standard translation. The FSA popularised the loanword フィデューシャリー・デューティー and later reframed the concept as 顧客本位の業務運営 (client-oriented business conduct); in FSA/policy contexts フィデューシャリー・デューティー or 顧客本位 may be preferred. In legal/trust contexts use 受託者責任.
- **避ける訳**: 信認義務のみ, 善管注意義務
- **用例**:
  - EN: Asset managers owe a fiduciary duty to their clients.
    - JA（運用会社）: 運用会社は顧客に対して受託者責任を負う。 〔運用会社 統合報告書〕
    - JA（当局）: 資産運用業者は顧客に対しフィデューシャリー・デューティー（顧客本位の業務運営）を負う。 〔金融庁 資産運用モニタリング〕
  - EN: Acting in breach of fiduciary duty can expose a manager to liability.
    - JA（報道）: 受託者責任に違反した場合、運用者は責任を問われうる。 〔日本経済新聞〕

### Stewardship Code — スチュワードシップ・コード
*別訳: 日本版スチュワードシップ・コード, 「責任ある機関投資家」の諸原則 ｜ レジスター: formal*

- **定義**: 機関投資家が投資先企業や受益者に対するスチュワードシップ責任を果たすために金融庁が策定した原則。
- **翻訳メモ**: Official Japanese title is スチュワードシップ・コード, formally 「責任ある機関投資家」の諸原則《日本版スチュワードシップ・コード》. Use the loanword; the parenthetical Japanese subtitle appears in formal/legal citation. Do not translate as 管理責任規範.
- **避ける訳**: 受託管理規範, スチュワードシップ規則
- **用例**:
  - EN: The institutional investor is a signatory to the Stewardship Code.
    - JA（運用会社）: 当該機関投資家はスチュワードシップ・コードの受入れを表明している。 〔運用会社 スチュワードシップ報告〕
    - JA（GPIF）: 当法人はスチュワードシップ・コードの受入れ機関である。 〔GPIF スチュワードシップ活動報告〕
  - EN: The Stewardship Code encourages constructive dialogue with investee companies.
    - JA（当局）: スチュワードシップ・コードは、投資先企業との建設的な対話を促している。 〔金融庁 スチュワードシップ・コード〕

## Alternative investments

### Hedge fund — ヘッジファンド
*レジスター: formal*

- **定義**: レバレッジやデリバティブを含む多様な手法を用い、規制上の制約が少ない中で絶対収益を追求する私募の運用ファンド。
- **翻訳メモ**: Always katakana 'ヘッジファンド'; there is no natural translated form. Do not attempt a literal calque of 'hedge'.
- **避ける訳**: 垣根基金, 回避基金
- **用例**:
  - EN: Macro hedge funds profited from the sharp repricing of interest rate expectations.
    - JA（運用会社）: マクロ系ヘッジファンドは、金利見通しの急激な織り込み直しから収益を上げた。 〔運用会社 マーケットコメント〕
    - JA（報道）: 金利観測の急変を受け、マクロ型ヘッジファンドが利益を得た。 〔日本経済新聞 記事〕
  - EN: Some hedge funds built large leveraged positions in the basis trade.
    - JA（中央銀行）: 一部のヘッジファンドは、ベーシス取引で大きなレバレッジ・ポジションを構築していた。 〔日本銀行 金融市場レポート〕

### Infrastructure investment — インフラ投資
*別訳: インフラストラクチャー投資 ｜ レジスター: formal*

- **定義**: 交通・エネルギー・公益事業など、生活に不可欠なサービスを担い、安定的で長期のキャッシュフローを生む実物資産への投資。
- **翻訳メモ**: The clipped katakana 'インフラ投資' is by far the most common; full 'インフラストラクチャー投資' is formal but rare. 'Infrastructure' as a standalone is 'インフラ'.
- **避ける訳**: 下部構造投資, 基盤設備投資
- **用例**:
  - EN: The fund allocated capital to infrastructure investment to hedge against inflation.
    - JA（運用会社）: 同ファンドは、インフレ耐性を高める狙いでインフラ投資に資金を配分した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 物価上昇への備えとして、ファンドはインフラ投資に資金を振り向けた。 〔日本経済新聞 記事〕
  - EN: Infrastructure investment offers stable, inflation-linked cash flows over long horizons.
    - JA（GPIF）: インフラ投資は、長期にわたり物価連動的で安定したキャッシュフローをもたらす。 〔GPIF 業務概況書〕

### Private credit — プライベートクレジット
*別訳: プライベートデット, 私募融資 ｜ レジスター: formal*

- **定義**: 公開市場で取引されない相対の融資を通じて企業に対し行われる、ノンバンクによる貸付。
- **翻訳メモ**: Katakana 'プライベートクレジット' is now standard in institutional commentary; 'プライベートデット' is a close synonym emphasising the debt aspect. Translated 私募融資 appears in some regulatory or explanatory texts but reads as a gloss, not the term of art.
- **避ける訳**: 個人信用, 私的信用
- **用例**:
  - EN: Investors turned to private credit for higher yields amid tighter bank lending.
    - JA（運用会社）: 銀行融資の厳格化が進むなか、投資家はより高い利回りを求めてプライベートクレジットに向かった。 〔運用会社 マーケットコメント〕
    - JA（報道）: 銀行の貸し出しが慎重になるなか、高い利回りを狙う投資家が私募の融資（プライベートクレジット）に資金を移した。 〔日本経済新聞 記事〕
    - JA（中央銀行）: プライベートクレジット市場の拡大が金融システムに及ぼす影響を注視している。 〔日本銀行 金融システムレポート〕

### Private equity — プライベートエクイティ
*略: PE ｜ 別訳: 未公開株投資, 非上場株式投資 ｜ レジスター: formal*

- **定義**: 非上場企業の株式に対し、バイアウトやグロース等の戦略でクローズドエンド型ファンドを通じて行う投資。
- **翻訳メモ**: Katakana 'プライベートエクイティ' is the conventional term in institutional and news contexts; the abbreviation 'PE' is widely used. Translated forms like 未公開株 appear mainly when explaining the concept to general readers, not as a heading term.
- **避ける訳**: 私的株式, 個人株式
- **用例**:
  - EN: The pension fund increased its allocation to private equity to enhance long-term returns.
    - JA（運用会社）: 同年金基金は、長期的なリターン向上を狙いプライベートエクイティへの配分を引き上げた。 〔運用会社 マーケットコメント〕
    - JA（報道）: 年金は長期のリターンを高めるため、未公開株（プライベートエクイティ）への投資を増やした。 〔日本経済新聞 記事〕
    - JA（GPIF）: オルタナティブ資産のうちプライベートエクイティへの投資額は前年度から増加した。 〔GPIF 業務概況書〕

### Real assets — 実物資産
*別訳: リアルアセット ｜ レジスター: formal*

- **定義**: 不動産・インフラ・コモディティ・天然資源など、それ自体に価値を持つ有形資産で、インフレ対策として保有されることが多いもの。
- **翻訳メモ**: Translated form '実物資産' is standard and preferred in institutional and GPIF contexts; katakana 'リアルアセット' also appears in asset-manager marketing. Distinguish from 'real estate' (不動産), which is narrower.
- **避ける訳**: 本物の資産, 現実資産
- **用例**:
  - EN: Allocations to real assets rose as investors sought inflation protection.
    - JA（GPIF）: インフレへの備えを求める投資家が増え、実物資産への配分が拡大した。 〔GPIF 業務概況書〕
    - JA（報道）: 物価上昇に備える動きから、実物資産（リアルアセット）への投資が増えた。 〔日本経済新聞 記事〕
    - JA（運用会社）: 当社は実物資産の組み入れを通じてポートフォリオの分散を図っている。 〔運用会社 マーケットコメント〕

## Derivatives

### Credit default swap — クレジット・デフォルト・スワップ
*略: CDS ｜ 別訳: 信用デフォルトスワップ ｜ レジスター: formal*

- **定義**: 買い手が定期的にプレミアムを支払い、参照企業がデフォルト等の信用事由を起こした場合に補償を受けるデリバティブ。
- **翻訳メモ**: Katakana 'クレジット・デフォルト・スワップ' with the abbreviation CDS is standard; CDS alone is very common in professional and news text. The translated '信用デフォルトスワップ' exists but is less idiomatic. Keep 'CDS' untranslated.
- **避ける訳**: 信用不履行交換, 貸し倒れ保険
- **用例**:
  - EN: Sovereign CDS spreads widened as fiscal concerns mounted.
    - JA（運用会社）: 財政懸念の高まりを受けて、ソブリンCDSのスプレッドが拡大した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 財政への不安が強まり、国のクレジット・デフォルト・スワップ（CDS）の上乗せ幅が広がった。 〔日本経済新聞 記事〕
  - EN: Investors bought credit default swaps to hedge default risk on the bonds.
    - JA（中央銀行）: 投資家は、当該債券のデフォルトリスクをヘッジするためCDSを購入した。 〔日本銀行 金融市場レポート〕

### Derivatives overlay — デリバティブ・オーバーレイ
*別訳: オーバーレイ戦略, オーバーレイ運用 ｜ レジスター: formal*

- **定義**: 既存のポートフォリオに上乗せする形でデリバティブを用い、原資産を変えずに為替やデュレーション、株式エクスポージャー等のリスクを調整する運用手法。
- **翻訳メモ**: Katakana 'オーバーレイ' is conventional; the full 'デリバティブ・オーバーレイ' or just 'オーバーレイ運用／戦略' are used. Common specific forms: 通貨オーバーレイ (currency overlay). Do not translate 'overlay' as 重ね合わせ in this context.
- **避ける訳**: 重ね合わせ, 被覆取引
- **用例**:
  - EN: The plan implemented a currency overlay to hedge foreign asset exposure.
    - JA（運用会社）: 同基金は、外貨建て資産のエクスポージャーをヘッジするため通貨オーバーレイを導入した。 〔運用会社 マーケットコメント〕
    - JA（GPIF）: 外貨建て資産の為替リスクを抑えるため、通貨オーバーレイ運用を採り入れた。 〔GPIF 業務概況書〕
  - EN: A derivatives overlay allowed the fund to adjust duration efficiently.
    - JA（運用会社）: デリバティブ・オーバーレイにより、ファンドは効率的にデュレーションを調整できた。 〔運用会社 マーケットコメント〕

### Futures — 先物
*別訳: 先物取引, フューチャーズ ｜ レジスター: formal*

- **定義**: あらかじめ定めた価格で将来の期日に資産を売買することを約する、取引所上場の標準化された契約。
- **翻訳メモ**: Translated '先物' (or 先物取引) is standard and strongly preferred; katakana フューチャーズ is rare and mostly product branding. Combine with the underlying, e.g. 'stock index futures' = 株価指数先物, 'bond futures' = 債券先物.
- **避ける訳**: 未来物, 将来契約
- **用例**:
  - EN: Investors hedged equity exposure by selling index futures.
    - JA（運用会社）: 投資家は、株価指数先物を売ることで株式のエクスポージャーをヘッジした。 〔運用会社 マーケットコメント〕
    - JA（報道）: 投資家は指数先物を売って株式の値下がりに備えた。 〔日本経済新聞 記事〕
  - EN: Trading volume in JGB futures spiked around the auction.
    - JA（中央銀行）: 入札前後で長期国債先物の売買高が急増した。 〔日本銀行 金融市場レポート〕

### Interest rate swap — 金利スワップ
*略: IRS ｜ レジスター: formal*

- **定義**: 想定元本に基づき、通常は固定金利と変動金利の利払いを二者間で交換するデリバティブ契約。
- **翻訳メモ**: Standard translated term is '金利スワップ' (not katakana for the whole phrase); 'swap' itself is rendered as スワップ. The abbreviation IRS is used in professional texts but note it collides with the US tax agency in general contexts.
- **避ける訳**: 利率交換, 金利交換取引
- **用例**:
  - EN: The company entered an interest rate swap to convert floating-rate debt to fixed.
    - JA（運用会社）: 同社は、変動金利の負債を固定金利に転換するため金利スワップを締結した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 会社は変動金利の借入を固定に変えるため、金利スワップを結んだ。 〔日本経済新聞 記事〕
  - EN: Turnover in yen interest rate swaps increased following the policy shift.
    - JA（中央銀行）: 政策変更を受けて、円の金利スワップの取引高が増加した。 〔日本銀行 金融市場レポート〕

### Notional amount — 想定元本
*別訳: 名目元本, 想定元本額 ｜ レジスター: formal*

- **定義**: デリバティブ契約において支払額を算出する基準となる名目上の金額で、通常はその元本自体は授受されないもの。
- **翻訳メモ**: Standard term is '想定元本'; '名目元本' also appears, especially in statistics contexts. Do not render as 想定金額 alone. 'Notional' as an adjective is 想定.
- **避ける訳**: 架空元本, 想定金額
- **用例**:
  - EN: The interest rate swap had a notional amount of 10 billion yen.
    - JA（運用会社）: その金利スワップの想定元本は100億円であった。 〔運用会社 マーケットコメント〕
    - JA（報道）: この金利スワップの想定元本は100億円だった。 〔日本経済新聞 記事〕
  - EN: The gross notional amount of outstanding derivatives continued to grow.
    - JA（中央銀行）: デリバティブ残高の想定元本総額は増加を続けた。 〔日本銀行 金融市場レポート〕
    - JA（当局）: 統計上、店頭デリバティブの名目元本は前年から拡大した。 〔金融庁 統計資料〕

### Options — オプション
*別訳: オプション取引 ｜ レジスター: formal*

- **定義**: 原資産を定められた価格・期日で買う（コール）または売る（プット）権利を、義務ではなく付与するデリバティブ契約。
- **翻訳メモ**: Katakana 'オプション' is the fixed term; do not translate as 選択権 in a financial context. 'Call/put' are コール／プット. The right-not-obligation nuance is carried by 権利, useful when explaining.
- **避ける訳**: 選択権, 選択肢
- **用例**:
  - EN: The manager used options to protect the portfolio against a market decline.
    - JA（運用会社）: 運用担当者は、相場下落に備えてポートフォリオを守るためオプションを活用した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 下げ相場に備え、運用者はオプションを使って資産を守った。 〔日本経済新聞 記事〕
  - EN: Implied volatility priced into equity options rose ahead of the announcement.
    - JA（中央銀行）: 発表を前に、株式オプションに織り込まれたインプライド・ボラティリティが上昇した。 〔日本銀行 金融市場レポート〕

## Market structure & trading

### Leverage — レバレッジ
*別訳: 借入比率 ｜ レジスター: formal*

- **定義**: 借入金やデリバティブを用いて、自己資本に対する投資ポジションの規模を拡大すること。
- **翻訳メモ**: Katakana 'レバレッジ' is standard as both noun and modifier (レバレッジをかける = to apply leverage). The literal 'てこ' only appears in the explanatory phrase 'てこの原理'. For the ratio sense, レバレッジ比率. 'Leveraged' = レバレッジをかけた／レバレッジ型.
- **避ける訳**: 槓杆, てこ入れ
- **用例**:
  - EN: The fund used leverage to amplify returns on its bond positions.
    - JA（運用会社）: 同ファンドは、債券ポジションのリターンを増幅させるためレバレッジをかけた。 〔運用会社 マーケットコメント〕
    - JA（報道）: ファンドは借り入れを使ってレバレッジをかけ、債券投資の収益を膨らませた。 〔日本経済新聞 記事〕
  - EN: High leverage in the non-bank sector poses risks to financial stability.
    - JA（中央銀行）: ノンバンク部門の高いレバレッジは、金融システムの安定にリスクをもたらす。 〔日本銀行 金融システムレポート〕

### Liquidity — 流動性
*レジスター: formal*

- **定義**: 資産を価格に大きな影響を与えずに売買できる度合い、または市場が取引を吸収できる度合い。
- **翻訳メモ**: Always '流動性'; do not use katakana. Note two senses: market liquidity (市場流動性) and funding liquidity (資金流動性); disambiguate when the English is ambiguous. 'Liquid/illiquid' = 流動性の高い／低い.
- **避ける訳**: 液体性, 換金
- **用例**:
  - EN: Market liquidity deteriorated sharply during the sell-off.
    - JA（運用会社）: 売りが膨らむ局面で、市場流動性は急速に低下した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 急落の局面で市場の流動性が大きく細った。 〔日本経済新聞 記事〕
  - EN: The central bank supplied liquidity to stabilise short-term funding markets.
    - JA（中央銀行）: 中央銀行は、短期の資金市場を安定させるため流動性を供給した。 〔日本銀行 金融市場レポート〕

### Repurchase agreement — 現先取引
*略: repo ｜ 別訳: レポ取引, 買戻条件付売却, リパーチェス・アグリーメント ｜ レジスター: formal*

- **定義**: 証券を売却し、後日より高い価格で買い戻すことを約する、短期の有担保資金調達取引。
- **翻訳メモ**: Two conventions coexist: '現先取引' (gensaki, the traditional Japanese repo) and katakana 'レポ取引'. In BOJ/market-plumbing contexts 'レポ' (repo) is ubiquitous; distinguish 現金担保付債券貸借 from 買現先/売現先. Use レポ for the generic English 'repo'.
- **避ける訳**: 買い戻し合意, 再購入契約
- **用例**:
  - EN: The dealer funded its inventory through overnight repurchase agreements.
    - JA（運用会社）: ディーラーは、翌日物のレポ取引を通じて在庫の資金を調達した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 証券会社は翌日物の現先取引で保有証券の資金を賄った。 〔日本経済新聞 記事〕
  - EN: Rates in the repo market rose amid a shortage of collateral.
    - JA（中央銀行）: 担保不足を背景に、レポ市場のレートが上昇した。 〔日本銀行 金融市場レポート〕

### Securities lending — 証券貸借
*別訳: 証券貸出, 貸株, 証券貸付 ｜ レジスター: formal*

- **定義**: 貸し手から借り手へ証券を一時的に移転する取引で、通常は担保と手数料を伴い、空売りや決済の円滑化に用いられる。
- **翻訳メモ**: '証券貸借' is the standard institutional term; '貸株' specifically refers to stock lending and is common in retail/broker contexts. GPIF uses '証券貸付' for its lending programme. Choose based on the underlying asset and writer.
- **避ける訳**: 証券融資, 有価証券融資
- **用例**:
  - EN: The fund earned incremental income from securities lending.
    - JA（運用会社）: 同ファンドは証券貸借から上乗せの収益を得た。 〔運用会社 マーケットコメント〕
    - JA（報道）: ファンドは貸株による手数料収入を積み増した。 〔日本経済新聞 記事〕
  - EN: GPIF resumed securities lending of foreign equities under revised guidelines.
    - JA（GPIF）: GPIFは、見直したガイドラインの下で外国株式の証券貸付を再開した。 〔GPIF 業務概況書〕

### Volatility — ボラティリティ
*略: vol ｜ 別訳: 変動性, 価格変動率 ｜ レジスター: formal*

- **定義**: 資産価格が時間とともに変動する度合いを示す指標で、通常はリターンの年率換算した標準偏差で表される。
- **翻訳メモ**: Katakana 'ボラティリティ' dominates in market commentary; the translated '変動性／価格変動率' appears in explanatory or academic text. 'Implied volatility' = インプライド・ボラティリティ (often IV); 'realised' = 実現ボラティリティ. The clip 'vol' maps to ボラ colloquially.
- **避ける訳**: 揮発性, 不安定性
- **用例**:
  - EN: Equity market volatility spiked as investors reassessed the policy outlook.
    - JA（運用会社）: 政策見通しの見直しを受けて、株式市場のボラティリティが急上昇した。 〔運用会社 マーケットコメント〕
    - JA（報道）: 政策の先行きを読み直す動きから、株式相場の値動き（ボラティリティ）が急激に高まった。 〔日本経済新聞 記事〕
  - EN: Elevated volatility raised the cost of hedging via options.
    - JA（中央銀行）: ボラティリティの上昇は、オプションによるヘッジのコストを押し上げた。 〔日本銀行 金融市場レポート〕

## Foreign exchange

### Carry trade — キャリートレード
*別訳: 円キャリー取引, キャリー取引 ｜ レジスター: formal*

- **定義**: 低金利通貨で資金を調達し高金利通貨で運用する取引戦略。
- **翻訳メモ**: カタカナ「キャリートレード」が定着。円を調達通貨とする場合は「円キャリートレード」「円キャリー取引」。無理に「金利差取引」と訳すと通じにくいので避ける。
- **避ける訳**: 運搬取引, 持ち越し取引
- **用例**:
  - EN: The unwinding of yen carry trades triggered sharp volatility in global markets.
    - JA（中央銀行）: 円キャリートレードの巻き戻しが世界市場に急激な変動をもたらした。 〔日本銀行 金融システムレポート〕
    - JA（運用会社）: 円キャリー取引の解消が世界の市場に大きな乱高下を引き起こした。 〔三菱UFJアセットマネジメント 運用レポート〕

### Currency hedging — 為替ヘッジ
*略: FX hedging ｜ 別訳: 為替リスクヘッジ, 通貨ヘッジ ｜ レジスター: formal*

- **定義**: 為替相場の不利な変動リスクを金融商品を用いて低減すること。
- **翻訳メモ**: 「為替ヘッジ」が定訳。カタカナ「ヘッジ」は完全に定着しており「回避」等に置き換えない。運用商品名では「為替ヘッジあり／なし」の形が頻出。
- **避ける訳**: 為替生垣, 為替回避
- **用例**:
  - EN: The fund employs currency hedging to limit exposure to yen fluctuations.
    - JA（運用会社）: 当ファンドは円変動のエクスポージャーを抑えるため為替ヘッジを行う。 〔野村アセットマネジメント 目論見書〕
    - JA（報道）: 同ファンドは円相場の変動リスクを抑えるために為替ヘッジを活用している。 〔日本経済新聞 投信記事〕

### Currency intervention — 為替介入
*略: FX intervention ｜ 別訳: 外国為替市場介入, 市場介入, 外国為替平衡操作 ｜ レジスター: formal*

- **定義**: 為替レートに影響を与えるために通貨当局が通貨を売買すること。
- **翻訳メモ**: 公式には「外国為替平衡操作」とも呼ばれ財務省が主体。報道・実務では「為替介入」が標準。円買い介入／円売り介入と方向を明示するのが通例。
- **避ける訳**: 通貨干渉, 為替干渉
- **用例**:
  - EN: Authorities conducted yen-buying intervention to stem the currency's slide.
    - JA（当局）: 通貨当局は円の下落を食い止めるため円買いの為替介入を実施した。 〔財務省 国際局 報道発表〕
    - JA（報道）: 政府・日銀は円安に歯止めをかけるため円買い介入に踏み切った。 〔日本経済新聞 速報記事〕

### Currency pair — 通貨ペア
*別訳: 通貨の組み合わせ ｜ レジスター: formal*

- **定義**: 2つの通貨の組み合わせで、一方の価値を他方で表した建値。
- **翻訳メモ**: 「通貨ペア」が定訳でFX取引実務・報道とも共通。ドル円は「米ドル／円」または「ドル円」。スラッシュ表記の順序（基軸通貨／決済通貨）を保つ。
- **避ける訳**: 通貨対, 通貨組
- **用例**:
  - EN: The dollar-yen currency pair is one of the most heavily traded in the world.
    - JA（運用会社）: ドル円という通貨ペアは世界で最も取引量の多い組み合わせの一つだ。 〔三井住友銀行 為替マーケットレポート〕
    - JA（報道）: 米ドル／円の通貨ペアは世界で最も活発に取引される通貨ペアの一つである。 〔日本経済新聞 為替解説記事〕

### Exchange rate — 為替レート
*略: FX rate ｜ 別訳: 為替相場, 外国為替相場 ｜ レジスター: formal*

- **定義**: ある通貨を他の通貨と交換する際の価格。
- **翻訳メモ**: 「為替レート」が最も一般的。日本銀行や財務省の公式文書では「為替相場」を好む傾向がある。カタカナの「レート」は口語・報道寄り。
- **避ける訳**: 交換率, 為替率
- **用例**:
  - EN: The dollar-yen exchange rate weakened past 155 in Tokyo trading.
    - JA（中央銀行）: ドル円の為替相場は東京市場で155円を超えて円安が進んだ。 〔日本銀行 金融市場局レポート〕
    - JA（報道）: ドル円の為替レートは東京市場で1ドル=155円台まで下落した。 〔日本経済新聞 マーケット記事〕

### Forward rate — 先物為替レート
*別訳: フォワードレート, 先渡為替相場, 先物相場 ｜ レジスター: formal*

- **定義**: 将来の指定日に決済する通貨取引についてあらかじめ合意した為替レート。
- **翻訳メモ**: 為替の文脈では「先物為替レート」「先物相場」。厳密には店頭取引の先渡は「先渡（フォワード）」だが、実務では「先物」と併用されることが多い。
- **避ける訳**: 前方レート, 将来率
- **用例**:
  - EN: The three-month forward rate reflected the interest rate differential between the two currencies.
    - JA（運用会社）: 3か月物の先物為替レートは両通貨の金利差を反映していた。 〔みずほ証券 為替調査レポート〕
    - JA（報道）: 3カ月物のフォワードレートには2通貨間の金利差が織り込まれていた。 〔日本経済新聞 金融記事〕

### FX reserves — 外貨準備
*略: forex reserves ｜ 別訳: 外貨準備高, 外貨準備資産 ｜ レジスター: formal*

- **定義**: 中央銀行や通貨当局が債務の裏付けや為替相場の管理のために保有する外貨建て資産。
- **翻訳メモ**: 「外貨準備」が定訳。残高を指す場合は「外貨準備高」。財務省が毎月公表する統計名でもある。full formはforeign exchange reserves／foreign reserves。
- **避ける訳**: 外貨蓄え, 外国為替予備金
- **用例**:
  - EN: Japan's FX reserves declined after the authorities intervened to support the yen.
    - JA（当局）: 円買い介入を受けて、日本の外貨準備高は減少した。 〔財務省 外貨準備等の状況 公表資料〕
    - JA（報道）: 円を支えるための介入を実施した後、日本の外貨準備は減少した。 〔日本経済新聞 経済統計記事〕

### Hedged / unhedged — 為替ヘッジあり／なし
*別訳: ヘッジあり／ヘッジなし, 為替ヘッジ型／為替ヘッジなし型 ｜ レジスター: formal*

- **定義**: 外貨建て投資が為替リスクに対する保護を持つ（ヘッジあり）か持たない（ヘッジなし）かを示す語。
- **翻訳メモ**: 投信のクラス名では「為替ヘッジあり」「為替ヘッジなし」が定型。unhedgedを「無防備」等と訳さない。GPIFや運用会社の資料では「ヘッジ付き／ヘッジなし」の表現も使われる。
- **避ける訳**: 無防備
- **用例**:
  - EN: Investors can choose between hedged and unhedged share classes.
    - JA（運用会社）: 投資家は為替ヘッジありと為替ヘッジなしのコースから選択できる。 〔三井住友DSアセットマネジメント 商品説明資料〕
    - JA（報道）: ヘッジ付きとヘッジなしのクラスから選ぶことができる。 〔日本経済新聞 マネー記事〕

### Purchasing power parity — 購買力平価
*略: PPP ｜ 別訳: 購買力平価説 ｜ レジスター: formal*

- **定義**: 同一の財が各国で同じ価格になるよう為替レートが調整されるとする理論。
- **翻訳メモ**: 「購買力平価」が定訳、略語PPPも併記されることが多い。理論として述べる場合は「購買力平価説」。カタカナ化はしない。
- **避ける訳**: 購買力同等, 購買平価
- **用例**:
  - EN: On a purchasing power parity basis, the yen appears significantly undervalued.
    - JA（中央銀行）: 購買力平価（PPP）ベースでみると、円は大幅に割安とみられる。 〔日本銀行 ワーキングペーパー〕
    - JA（運用会社）: 購買力平価で測ると、円はかなり過小評価されているようだ。 〔アセットマネジメントOne 市場分析レポート〕

### Real effective exchange rate — 実質実効為替レート
*略: REER ｜ 別訳: 実質実効為替相場 ｜ レジスター: formal*

- **定義**: 物価差を調整した上で、通貨バスケットに対する通貨価値を貿易加重平均した指標。
- **翻訳メモ**: 「実質実効為替レート」が定訳、略語REER併記。名目版は「名目実効為替レート（NEER）」。日本銀行の統計名でもあり、順序（実質・実効）を崩さない。
- **避ける訳**: 実効実質為替レート, 本当の実効レート
- **用例**:
  - EN: The yen's real effective exchange rate has fallen to its lowest level in decades.
    - JA（中央銀行）: 円の実質実効為替レートは数十年ぶりの低水準まで低下している。 〔日本銀行 時系列統計データ解説〕
    - JA（報道）: 円の実質実効為替レート（REER）は数十年ぶりの安値に沈んでいる。 〔日本経済新聞 経済分析記事〕

### Repatriation — 本国送金
*別訳: 資金の本国還流, レパトリ, レパトリエーション ｜ レジスター: formal*

- **定義**: 海外の資本・利益・投資収益を投資家の本国に還流させること。
- **翻訳メモ**: 「本国送金」「本国還流」が意味的に明確。ディーラーや報道の口語では「レパトリ」が頻用される。決算期末の円買い需要を指す「レパトリエーション需要」＝「レパトリ需要」の形が典型。
- **避ける訳**: 帰国, 送還
- **用例**:
  - EN: Repatriation of overseas earnings by Japanese firms often supports the yen at fiscal year-end.
    - JA（運用会社）: 日本企業による海外収益の本国還流は、年度末に円を下支えすることが多い。 〔みずほリサーチ&テクノロジーズ 為替見通し〕
    - JA（報道）: 国内企業の海外利益のレパトリ（本国送金）が期末の円買い要因になりやすい。 〔日本経済新聞 為替市場記事〕

### Reserve currency — 基軸通貨
*別訳: 準備通貨, 外貨準備通貨 ｜ レジスター: formal*

- **定義**: 各国政府や機関が外貨準備の一部として大量に保有する通貨。
- **翻訳メモ**: 国際決済・基準としての中心通貨は「基軸通貨」。外貨準備の構成通貨という意味を強調する場合は「準備通貨」がより正確。文脈で使い分ける。
- **避ける訳**: 予備通貨, 貯蔵通貨
- **用例**:
  - EN: The US dollar remains the world's dominant reserve currency.
    - JA（当局）: 米ドルは依然として世界の中心的な基軸通貨であり続けている。 〔財務省 国際局 資料〕
    - JA（報道）: 米ドルは世界の準備通貨として支配的な地位を保っている。 〔日本経済新聞 国際金融記事〕

### Safe-haven currency — 安全通貨
*別訳: 逃避通貨, 避難通貨, セーフヘイブン通貨 ｜ レジスター: formal*

- **定義**: 市場が動揺した際に安定性を期待して買われる通貨。
- **翻訳メモ**: 「安全通貨」が最も一般的。「逃避通貨」も報道で使われる。リスク回避局面で円やスイスフランが買われる文脈が典型。
- **避ける訳**: 安全港通貨, 安全な港
- **用例**:
  - EN: The yen strengthened as investors sought safe-haven currencies amid the crisis.
    - JA（運用会社）: 危機の中で投資家が安全通貨を求め、円が上昇した。 〔大和アセットマネジメント マーケットコメント〕
    - JA（報道）: リスク回避の動きから逃避通貨とされる円が買われ、円高が進んだ。 〔日本経済新聞 為替記事〕

### Spot rate — 直物為替レート
*別訳: 直物相場, スポットレート, 直物 ｜ レジスター: formal*

- **定義**: 即時受け渡し（通常2営業日以内決済）の現在の為替レート。
- **翻訳メモ**: 「直物（じきもの）」が実務の標準語で「直物相場」「直物為替レート」。カタカナ「スポットレート」も通用。先物（フォワード）との対比で用いられる。
- **避ける訳**: 現場レート, 点レート
- **用例**:
  - EN: The transaction was executed at the prevailing spot rate.
    - JA（運用会社）: その取引は当時の直物為替レートで執行された。 〔三菱UFJ銀行 市場レポート〕
    - JA（報道）: 取引はその時点のスポットレート（直物相場）で行われた。 〔日本経済新聞 マーケット記事〕

### Yen depreciation / appreciation — 円安・円高
*別訳: 円の減価・増価, 円相場の下落・上昇 ｜ レジスター: formal*

- **定義**: 他通貨に対する円の価値の下落（円安）または上昇（円高）。
- **翻訳メモ**: 英語のdepreciation/appreciationは「円安/円高」と訳すのが自然で、直訳の「減価/増価」は学術・IMF系文書以外では避ける。「円が下落」＝円安、「円が上昇」＝円高。方向を取り違えやすいので注意。
- **避ける訳**: 円の評価損
- **用例**:
  - EN: Rapid yen depreciation has pushed up import costs for energy and food.
    - JA（当局）: 急速な円安の進行により、エネルギーや食料の輸入コストが押し上げられている。 〔財務省 国際局 為替政策説明資料〕
    - JA（報道）: 急激な円安が進み、エネルギーや食品の輸入コストが上昇している。 〔日本経済新聞 経済記事〕
  - EN: The yen's appreciation weighed on exporters' earnings.
    - JA（運用会社）: 円高の進行が輸出企業の収益を圧迫した。 〔野村アセットマネジメント 市場見通しレポート〕

## Asset allocation & portfolio construction

### Asset class — 資産クラス
*別訳: 資産カテゴリー, アセットクラス ｜ レジスター: formal*

- **定義**: 株式や債券、不動産など、性質や値動きが類似する投資対象の分類のこと。
- **翻訳メモ**: 資産クラス is the dominant rendering; アセットクラス (katakana) also appears in fund documents. GPIF distinguishes 国内株式/外国株式/国内債券/外国債券 as its four core 資産クラス.
- **避ける訳**: 資産階級, 財産クラス
- **用例**:
  - EN: GPIF allocates its portfolio across four core asset classes.
    - JA（GPIF）: GPIFはポートフォリオを4つの基本的な資産クラスに配分しています。 〔GPIF 業務概況書〕
    - JA（運用会社）: 各資産クラスの期待リターンとリスクを前提に、最適な配分を算出します。 〔運用会社 運用レポート〕

### Correlation — 相関
*別訳: 相関関係, 相関係数 ｜ レジスター: formal*

- **定義**: 2つの資産の値動きがどの程度連動しているかを示す統計的な尺度のこと。
- **翻訳メモ**: 相関 for the concept; when the numeric coefficient is meant, use 相関係数. 低相関 (low correlation) is common in diversification discussions.
- **避ける訳**: 相互関係, コリレーション
- **用例**:
  - EN: Assets with low correlation to equities can improve the portfolio's risk-adjusted return.
    - JA（運用会社）: 株式との相関が低い資産を組み入れることで、ポートフォリオのリスク調整後リターンを改善できます。 〔運用会社 運用レポート〕
    - JA（GPIF）: 各資産の相関係数を踏まえて、分散効果が働く構成を検討します。 〔GPIF 運用の考え方〕

### Currency exposure — 為替エクスポージャー
*別訳: 為替リスク, 通貨エクスポージャー ｜ レジスター: formal*

- **定義**: ポートフォリオのうち為替レートの変動によって価値が影響を受ける部分のこと。
- **翻訳メモ**: 為替エクスポージャー is the technical term; 為替リスク is acceptable when emphasising the risk aspect. Distinguish hedged (為替ヘッジあり) vs unhedged exposure.
- **避ける訳**: 通貨露出, 為替暴露
- **用例**:
  - EN: The fund partially hedges its currency exposure to reduce foreign exchange volatility.
    - JA（運用会社）: 当ファンドは為替変動の影響を抑えるため、為替エクスポージャーの一部をヘッジします。 〔運用会社 交付目論見書〕
    - JA（GPIF）: 外貨建て資産の増加に伴い、為替エクスポージャーの管理が重要となっています。 〔GPIF 業務概況書〕

### Diversification — 分散投資
*別訳: 分散, リスク分散 ｜ レジスター: formal*

- **定義**: 値動きの異なる複数の資産に投資を分けることで、ポートフォリオ全体のリスクを低減する手法のこと。
- **翻訳メモ**: Default to 分散投資 for the investing action; use 分散 alone only when the noun is unambiguous in context. 国際分散 for cross-border diversification.
- **避ける訳**: 多様化, 分散化投資
- **用例**:
  - EN: Diversification across multiple asset classes and regions helps stabilise long-term returns.
    - JA（GPIF）: 複数の資産クラスや地域への分散投資は、長期的な収益の安定化に寄与します。 〔GPIF 分散投資の意義〕
    - JA（運用会社）: 国際分散投資によって、特定の市場に依存しないリスク管理を目指します。 〔運用会社 投資教育コンテンツ〕

### Downside risk — 下方リスク
*別訳: 下振れリスク, 下落リスク ｜ レジスター: formal*

- **定義**: 目標を下回る損失や収益の低下に着目したリスクで、下振れ方向の変動のみを対象とするもの。
- **翻訳メモ**: 下方リスク is the technical term (paired with 下方偏差 downside deviation); 下振れリスク is more common in news and commentary. Contrast with total 変動リスク (volatility).
- **避ける訳**: 下方危険, マイナスリスク
- **用例**:
  - EN: The strategy aims to limit downside risk while participating in market upside.
    - JA（運用会社）: 本戦略は、市場の上昇局面に参加しつつ下方リスクを抑制することを目指します。 〔運用会社 戦略説明資料〕
    - JA（報道）: 急落局面では下振れリスクへの備えが一段と重要になります。 〔日本経済新聞〕

### Efficient frontier — 効率的フロンティア
*別訳: 有効フロンティア ｜ レジスター: formal*

- **定義**: 一定のリスク水準ごとに期待リターンが最大となるポートフォリオの集合のこと。
- **翻訳メモ**: 効率的フロンティア is standard in finance texts; 有効フロンティア appears in older academic sources. Keep as a set term, do not paraphrase.
- **避ける訳**: 効率的国境, 効率的境界線
- **用例**:
  - EN: The optimal portfolio lies on the efficient frontier where risk is minimised for the target return.
    - JA（運用会社）: 最適なポートフォリオは、目標リターンに対しリスクが最小となる効率的フロンティア上に位置します。 〔運用会社 投資理論解説〕

### Factor investing — ファクター投資
*別訳: ファクター投資戦略 ｜ レジスター: formal*

- **定義**: バリューやモメンタムなど、リターンの源泉となる特性(ファクター)に着目して投資する手法のこと。
- **翻訳メモ**: ファクター投資 is established; the drivers themselves are usually kept in katakana (バリュー, モメンタム, クオリティ). Do not translate 'factor' as 要因 here.
- **避ける訳**: 要因投資, 因子投資
- **用例**:
  - EN: Factor investing seeks to capture premia associated with value and momentum factors.
    - JA（運用会社）: ファクター投資は、バリューやモメンタムといったファクターに関連するプレミアムの獲得を目指します。 〔運用会社 戦略レポート〕
    - JA（GPIF）: GPIFはスマートベータを含むファクター投資の活用について検討を進めてきました。 〔GPIF 業務概況書〕

### Home bias — ホームバイアス
*別訳: 自国バイアス, 自国資産への偏り ｜ レジスター: formal*

- **定義**: 投資家が国際分散の観点から見て自国資産を過度に多く保有する傾向のこと。
- **翻訳メモ**: ホームバイアス (katakana) is common in professional text; 自国バイアス is a more explanatory rendering suited to educational or news contexts.
- **避ける訳**: 家庭バイアス, 母国偏見
- **用例**:
  - EN: Japanese investors have historically shown a strong home bias toward domestic bonds.
    - JA（運用会社）: 日本の投資家は歴史的に、国内債券に対する強いホームバイアスを示してきました。 〔運用会社 市場分析レポート〕
    - JA（報道）: 自国バイアスを見直し、海外資産への分散を進める動きが広がっています。 〔日本経済新聞〕

### Long-term investment — 長期投資
*別訳: 長期運用, 長期的な投資 ｜ レジスター: formal*

- **定義**: 短期的な変動に左右されず、長い時間軸で資産を保有し複利効果を活かす投資の考え方のこと。
- **翻訳メモ**: 長期投資 is standard; GPIF frequently pairs it with 分散投資 as 長期分散投資. Use 長期運用 when the subject is the managing of funds rather than the act of investing.
- **避ける訳**: ロングターム投資, 長い投資
- **用例**:
  - EN: As a long-term investor, GPIF is not swayed by short-term market fluctuations.
    - JA（GPIF）: GPIFは長期投資家として、短期的な市場変動に一喜一憂しません。 〔GPIF 業務概況書〕
    - JA（運用会社）: 長期投資と分散投資を組み合わせることで、安定的なリターンを目指します。 〔運用会社 投資教育コンテンツ〕

### Policy benchmark — 政策ベンチマーク
*別訳: 複合ベンチマーク, 政策資産構成に基づくベンチマーク ｜ レジスター: formal*

- **定義**: 基本ポートフォリオの資産構成に対応した複合的な指標で、運用全体の評価に用いるもの。
- **翻訳メモ**: For blended multi-asset benchmarks use 複合ベンチマーク; 政策ベンチマーク emphasises alignment with the policy allocation. GPIF reports performance against its 複合ベンチマーク.
- **避ける訳**: 方針基準, 政策指標
- **用例**:
  - EN: The portfolio outperformed its policy benchmark over the fiscal year.
    - JA（GPIF）: 当該年度において、ポートフォリオは複合ベンチマークを上回る収益率となりました。 〔GPIF 業務概況書〕
    - JA（運用会社）: 運用成果は政策ベンチマークとの対比で評価されます。 〔運用会社 運用報告書〕

### Risk parity — リスクパリティ
*別訳: リスク均等配分 ｜ レジスター: formal*

- **定義**: 各資産のリスク寄与度が均等になるように配分するポートフォリオ構築手法のこと。
- **翻訳メモ**: Katakana リスクパリティ is dominant; 各資産のリスク寄与度 (risk contribution) often accompanies the explanation. Avoid translating as equal weighting of capital.
- **避ける訳**: リスク等分, 均等リスク
- **用例**:
  - EN: Under a risk parity strategy, low-volatility bonds receive a larger capital allocation than equities.
    - JA（運用会社）: リスクパリティ戦略では、低ボラティリティの債券に株式よりも大きな資金配分がなされます。 〔運用会社 戦略説明資料〕
    - JA（運用会社）: リスクパリティは各資産のリスク寄与度を均等化する考え方に基づきます。 〔証券系シンクタンク レポート〕

### Risk tolerance — リスク許容度
*別訳: リスク耐性 ｜ レジスター: formal*

- **定義**: 投資家が収益を追求するうえで受け入れることのできる損失の度合いのこと。
- **翻訳メモ**: リスク許容度 is the standard term in suitability and asset-allocation contexts. Distinguish from リスク選好 (risk appetite/preference).
- **避ける訳**: リスク寛容度, 危険許容度
- **用例**:
  - EN: The appropriate asset allocation depends on each investor's risk tolerance and time horizon.
    - JA（運用会社）: 適切な資産配分は、投資家一人ひとりのリスク許容度と投資期間によって異なります。 〔運用会社 投資アドバイス〕
    - JA（運用会社）: お客さまのリスク許容度を確認したうえで、最適なポートフォリオをご提案します。 〔証券会社 商品説明資料〕

### Smart beta — スマートベータ
*別訳: スマートベータ戦略 ｜ レジスター: formal*

- **定義**: 時価総額以外の基準で銘柄を組み入れ、ファクターのリターンを狙うルールに基づく指数運用のこと。
- **翻訳メモ**: Katakana スマートベータ only; do not translate literally. GPIF uses this term in its indexing discussions. Often paired with ファクター投資.
- **避ける訳**: 賢いベータ, スマートβ
- **用例**:
  - EN: GPIF has adopted several smart beta indices as part of its passive equity investments.
    - JA（GPIF）: GPIFはパッシブ株式運用の一環として、複数のスマートベータ指数を採用しています。 〔GPIF 業務概況書〕
    - JA（運用会社）: スマートベータは、市場平均を上回る収益の獲得を目指すルールベースの運用手法です。 〔運用会社 商品ガイド〕

### Strategic asset allocation — 基本ポートフォリオ
*略: SAA ｜ 別訳: 政策アセットミックス, 長期資産配分 ｜ レジスター: formal*

- **定義**: 長期的な運用目標を達成するために定める資産クラスの基本的な構成比率のこと。
- **翻訳メモ**: For public pensions like GPIF, render as 基本ポートフォリオ; in asset-manager and consulting contexts 政策アセットミックス is standard. Distinguish clearly from 戦術的資産配分 (TAA).
- **避ける訳**: 戦略的資産割当, 戦略アセット配分
- **用例**:
  - EN: GPIF reviews its strategic asset allocation once every five years in principle.
    - JA（GPIF）: GPIFは基本ポートフォリオを原則として5年ごとに見直しています。 〔GPIF 業務概況書〕
    - JA（運用会社）: 当ファンドは政策アセットミックスを原則5年ごとに検証・見直しています。 〔運用会社 運用レポート〕

### Tactical asset allocation — 戦術的資産配分
*略: TAA ｜ 別訳: 機動的資産配分, 戦術的アセットアロケーション ｜ レジスター: formal*

- **定義**: 市場環境に応じて基本ポートフォリオから短中期的に配分を変更し、超過収益を狙う手法のこと。
- **翻訳メモ**: 戦術的資産配分 is the established term; contrast with 基本ポートフォリオ/政策アセットミックス. Avoid over-literal 戦略的 which collides with SAA.
- **避ける訳**: 戦略的資産配分, 戦術資産割当
- **用例**:
  - EN: The manager uses tactical asset allocation to over- or underweight equities relative to the benchmark.
    - JA（運用会社）: 運用担当者は戦術的資産配分により、ベンチマーク対比で株式をオーバーウェイトまたはアンダーウェイトします。 〔運用会社 月次運用レポート〕
    - JA（運用会社）: 機動的な資産配分を通じて、市場局面に応じた資産構成の調整を行います。 〔信託銀行 運用ガイド〕

## Corporate finance & valuation

### Capital efficiency — 資本効率
*別訳: 資本の効率性 ｜ レジスター: formal*

- **定義**: 投じた資本をどれだけ効率的に利益へ結び付けているかを示す度合い。ROEやROICで測る。
- **翻訳メモ**: 資本効率 is standard; frequently paired with 改善/向上 (improvement). 東証の「資本効率の向上」要請の文脈で頻出。ROE/ROICと結び付く。
- **避ける訳**: 資本能率, 資金効率
- **用例**:
  - EN: The Tokyo Stock Exchange is pressing listed firms to improve capital efficiency.
    - JA（運用会社）: 東京証券取引所は上場企業に対し資本効率の改善を求めている。 〔運用会社 マーケットレポート〕
    - JA（報道）: 東証は上場企業に資本効率の向上を促している。 〔日本経済新聞 記事〕

### Cost of equity — 株主資本コスト
*略: CoE ｜ 別訳: 自己資本コスト ｜ レジスター: formal*

- **定義**: 株式投資家がリスクに見合って要求する、株主資本に対する期待収益率。
- **翻訳メモ**: 株主資本コスト or 自己資本コスト; both current. CAPMで推計。単独の「資本コスト」はWACCを指すこともあるため、equity限定なら 株主資本コスト と明示する。
- **避ける訳**: 株式費用, エクイティコスト
- **用例**:
  - EN: The stock's return on equity now exceeds its cost of equity.
    - JA（運用会社）: 同社のROEは株主資本コストを上回るようになった。 〔外資系証券 アナリストレポート〕
    - JA（報道）: 自己資本利益率（ROE）が株主資本コストを上回った。 〔日本経済新聞 記事〕

### Dividend payout ratio — 配当性向
*略: DPR ｜ 別訳: 配当性向比率 ｜ レジスター: formal*

- **定義**: 当期純利益に対して配当として株主に支払う金額の割合。
- **翻訳メモ**: 配当性向 is the fixed term; do not use 支払率. Distinguish from 総還元性向 (total payout ratio, which includes buybacks).
- **避ける訳**: 配当支払率, 配当率
- **用例**:
  - EN: Management targets a dividend payout ratio of 40% under the new policy.
    - JA（運用会社）: 経営陣は新方針のもとで配当性向40%を目標に掲げる。 〔国内証券 個別銘柄レポート〕
    - JA（報道）: 新たな方針で配当性向を40%とする目標を示した。 〔日本経済新聞 記事〕

### Earnings guidance — 業績予想
*別訳: 業績見通し, 会社予想, ガイダンス ｜ レジスター: formal*

- **定義**: 企業が自ら公表する売上高や利益など将来の業績見通し。
- **翻訳メモ**: 会社が示す予想は 業績予想（会社予想）。raise/cut guidance は 業績予想の上方修正/下方修正。アナリスト予想（市場予想）とは区別する。
- **避ける訳**: ガイダンス案内, 指針
- **用例**:
  - EN: The company lifted its full-year earnings guidance after a strong first half.
    - JA（運用会社）: 同社は上期の好調を受け、通期の業績予想を上方修正した。 〔国内証券 個別銘柄レポート〕
    - JA（報道）: 上半期が好調だったため、通期の業績見通しを引き上げた。 〔日本経済新聞 記事〕

### Earnings per share — 1株当たり利益
*略: EPS ｜ 別訳: EPS, 1株当たり当期純利益, 一株当たり利益 ｜ レジスター: formal*

- **定義**: 当期純利益を発行済み株式数で割った、1株当たりの利益。
- **翻訳メモ**: Full form is 1株当たり利益 (or 1株当たり当期純利益); EPS is widely used alongside. 希薄化後は希薄化後EPS/潜在株式調整後1株当たり利益。
- **避ける訳**: 株式当たり収益, 1株利益率
- **用例**:
  - EN: The company raised its full-year EPS guidance to 210 yen.
    - JA（運用会社）: 会社は通期の1株当たり利益（EPS）予想を210円に引き上げた。 〔国内証券 個別銘柄レポート〕
    - JA（報道）: 通期の1株利益の見通しを210円に上方修正した。 〔日本経済新聞 記事〕

### EBITDA — EBITDA
*別訳: 利払い・税引き・償却前利益, 金利・税・償却前利益 ｜ レジスター: formal*

- **定義**: 利払い・税金・減価償却費を控除する前の利益で、本業の稼ぐ力を示す指標。
- **翻訳メモ**: In Japanese finance EBITDA is almost always left as the roman acronym; do not spell it out unless the source explicitly defines it. 初出で説明する場合のみ利払い・税引き・償却前利益を併記する。
- **避ける訳**: エビットダ, 税引前利益
- **用例**:
  - EN: Net debt to EBITDA fell to 2.1 times at the end of the fiscal year.
    - JA（運用会社）: 純有利子負債のEBITDA倍率は期末に2.1倍まで低下した。 〔外資系証券 アナリストレポート〕
    - JA（報道）: 純有利子負債はEBITDAの2.1倍に低下した。 〔日本経済新聞 記事〕

### Enterprise value — 企業価値
*略: EV ｜ 別訳: 事業価値 ｜ レジスター: formal*

- **定義**: 株式時価総額に純有利子負債を加えた、企業全体の価値を示す指標。
- **翻訳メモ**: 企業価値 is standard; the acronym EV is retained especially in EV/EBITDA. 一般には 企業価値。EV/EBITDA倍率のEVはローマ字。電気自動車(EV)と混同しないこと。
- **避ける訳**: エンタープライズバリュー, 電気自動車
- **用例**:
  - EN: On an EV/EBITDA basis the shares look cheap versus global peers.
    - JA（運用会社）: EV/EBITDA倍率でみると、同社株は世界の同業他社に比べ割安だ。 〔外資系証券 アナリストレポート〕
    - JA（報道）: 企業価値をEBITDAで割った倍率では、海外同業より割安な水準にある。 〔日本経済新聞 記事〕

### Free cash flow — フリーキャッシュフロー
*略: FCF ｜ 別訳: 純現金収支 ｜ レジスター: formal*

- **定義**: 営業活動で生み出したキャッシュから設備投資を差し引いた、投資家や債権者に配分可能な資金。
- **翻訳メモ**: Standard rendering is the katakana loanword フリーキャッシュフロー; the abbreviation FCF is retained in roman letters. 報道・IR資料ではカタカナが主流。
- **避ける訳**: 自由な現金の流れ, 無料キャッシュフロー
- **用例**:
  - EN: The company aims to generate over 500 billion yen in free cash flow over the medium-term plan.
    - JA（運用会社）: 同社は中期計画期間で5,000億円超のフリーキャッシュフロー（FCF）創出を目指す。 〔国内証券 個別銘柄レポート〕
    - JA（報道）: 会社は中期経営計画で5000億円を上回るフリーキャッシュフローの創出を掲げる。 〔日本経済新聞 記事〕

### Goodwill — のれん
*別訳: 営業権 ｜ レジスター: formal*

- **定義**: 企業買収で、取得した純資産の公正価値を上回って支払った超過額。
- **翻訳メモ**: 会計上は のれん が正式（旧称・法務では 営業権）。goodwill impairment は のれんの減損（損失）。人の善意 の意味と取り違えないこと。
- **避ける訳**: 善意, 暖簾代
- **用例**:
  - EN: The company booked a large goodwill impairment on the overseas acquisition.
    - JA（運用会社）: 同社は海外買収に絡み多額ののれん減損を計上した。 〔証券会社 個別銘柄レポート〕
    - JA（報道）: 海外企業の買収で生じたのれんについて、大規模な減損損失を計上した。 〔日本経済新聞 記事〕

### Operating margin — 営業利益率
*略: OPM ｜ 別訳: 売上高営業利益率 ｜ レジスター: formal*

- **定義**: 営業利益を売上高で割った比率で、本業の収益性を測る指標。
- **翻訳メモ**: 営業利益率 is the standard term; the fuller 売上高営業利益率 appears in財務資料. Distinguish from 純利益率 (net margin) and 粗利益率 (gross margin).
- **避ける訳**: 営業マージン, 経常利益率
- **用例**:
  - EN: Operating margin expanded 1.5 percentage points to 12% on cost discipline.
    - JA（運用会社）: コスト抑制により営業利益率は1.5ポイント改善し12%となった。 〔国内運用会社 運用レポート〕
    - JA（報道）: 経費削減が寄与し、営業利益率は1.5ポイント上昇の12%となった。 〔日本経済新聞 記事〕

### Price-earnings ratio — 株価収益率
*略: PER, P/E ｜ 別訳: PER, 株価収益倍率 ｜ レジスター: formal*

- **定義**: 株価を1株当たり利益で割った指標で、利益に対して株価が何倍まで買われているかを示す。
- **翻訳メモ**: Japanese uses PER (和製略語) rather than the English P/E; 株価収益率 is the full term. 米国では P/E が一般的だが、日本語訳では PER と表記するのが自然。
- **避ける訳**: P/Eレシオ, 価格利益率
- **用例**:
  - EN: The stock trades at a price-earnings ratio of 15 times, below the sector average.
    - JA（運用会社）: 同社株のPER（株価収益率）は15倍で、業種平均を下回る。 〔国内証券 個別銘柄レポート〕
    - JA（報道）: 株価収益率（PER）は15倍と、業種平均より低い水準にある。 〔日本経済新聞 記事〕

### Retained earnings — 内部留保
*別訳: 利益剰余金, 社内留保 ｜ レジスター: formal*

- **定義**: 企業が配当に回さず社内に蓄積してきた利益の累計。
- **翻訳メモ**: 報道・政策議論では 内部留保 が定着した表現。会計上の貸借対照表科目としては 利益剰余金 が正確。両者は厳密には範囲が異なるため、財務諸表の翻訳では 利益剰余金 を優先。
- **避ける訳**: 残余利益, 留保金
- **用例**:
  - EN: Japanese companies have piled up record retained earnings.
    - JA（報道）: 日本企業の内部留保は過去最高の水準に積み上がっている。 〔日本経済新聞 記事〕
    - JA（運用会社）: 貸借対照表上の利益剰余金は過去最高を更新した。 〔証券会社 財務分析レポート〕

### Share buyback — 自社株買い
*別訳: 自己株式取得, 自社株取得 ｜ レジスター: formal*

- **定義**: 企業が市場などから自社の発行済み株式を買い戻すこと。
- **翻訳メモ**: 報道では 自社株買い が定着。開示・法務文脈では 自己株式の取得 が正式表現。buyback program は 自社株買いの枠・取得枠。
- **避ける訳**: 株式買い戻し料, バイバック
- **用例**:
  - EN: The board approved a share buyback of up to 100 billion yen.
    - JA（運用会社）: 取締役会は上限1,000億円の自己株式取得を決議した。 〔証券会社 個別銘柄レポート〕
    - JA（報道）: 取締役会は最大1000億円の自社株買いを決めた。 〔日本経済新聞 記事〕

### Shareholder return — 株主還元
*別訳: 株主への還元, 株主リターン ｜ レジスター: formal*

- **定義**: 配当や自社株買いを通じて株主に資本を還元すること。
- **翻訳メモ**: 株主還元 is standard for the payout concept (dividends + buybacks). Beware: 株主リターン can mean total shareholder return (TSR, 投資収益率) — context decides. 「株主還元の強化」= enhanced shareholder returns.
- **避ける訳**: 株主返し, 株主配当
- **用例**:
  - EN: The firm plans to boost shareholder returns through a mix of dividends and buybacks.
    - JA（運用会社）: 同社は増配と自社株買いを組み合わせ、株主還元を強化する方針だ。 〔国内運用会社 運用レポート〕
    - JA（報道）: 配当と自社株買いを通じて株主還元を拡充する計画を示した。 〔日本経済新聞 記事〕

### Weighted average cost of capital — 加重平均資本コスト
*略: WACC ｜ 別訳: WACC, 加重平均調達コスト ｜ レジスター: formal*

- **定義**: 負債と株主資本の調達コストを資本構成の比率で加重平均した、企業全体の資本コスト。
- **翻訳メモ**: 加重平均資本コスト is the standard term; WACC is commonly kept in roman letters. ROIC対比の文脈で頻出。「資本コストを上回る」等の言い回しに注意。
- **避ける訳**: 加重平均資本費用, 総資本利回り
- **用例**:
  - EN: Return on invested capital comfortably exceeds the group's WACC of around 6%.
    - JA（運用会社）: 投下資本利益率（ROIC）は、グループの加重平均資本コスト（WACC）である6%程度を大きく上回る。 〔国内運用会社 運用レポート〕
    - JA（報道）: ROICは資本コスト（WACC、約6%）を十分に上回っている。 〔日本経済新聞 記事〕

## Banking, credit & ratings

### Capital adequacy ratio — 自己資本比率
*略: CAR, BIS ｜ 別訳: BIS規制比率, 自己資本比率規制 ｜ レジスター: formal*

- **定義**: 銀行の規制上の自己資本をリスクアセットで除した比率で、損失吸収力を測る指標。
- **翻訳メモ**: 「自己資本比率」が定訳。バーゼル規制の文脈では「BIS規制」「BIS比率」とも。risk-weighted assets は「リスクアセット」。
- **避ける訳**: 資本妥当性比率, 資本充足率
- **用例**:
  - EN: The bank's capital adequacy ratio comfortably exceeded the regulatory minimum.
    - JA（中央銀行）: 同行の自己資本比率は、規制上の最低水準を余裕をもって上回った。 〔日本銀行 金融システムレポート〕
    - JA（報道）: 同行の自己資本比率は規制の下限を大きく超えた。 〔日本経済新聞 記事〕

### Collateral — 担保
*別訳: 担保物 ｜ レジスター: formal*

- **定義**: 借り手が融資の保全のために差し入れる資産で、債務不履行時に貸し手が処分できるもの。
- **翻訳メモ**: 「担保」が定訳。collateralized は「担保付き」、post collateral は「担保を差し入れる」。「コラテラル」はデリバティブ実務の一部のみ。
- **避ける訳**: コラテラル, 抵当
- **用例**:
  - EN: The central bank accepts a wide range of assets as collateral for its lending operations.
    - JA（中央銀行）: 中央銀行は貸出オペレーションにおいて、幅広い資産を担保として受け入れる。 〔日本銀行 金融市場調節に関する説明〕
    - JA（報道）: 日銀は資金供給の担保として、幅広い資産を受け入れている。 〔日本経済新聞 記事〕

### Credit rating — 信用格付
*別訳: 格付, 信用格付け ｜ レジスター: formal*

- **定義**: 格付会社が発行体や債券の信用力を標準化された記号で評価したもの。
- **翻訳メモ**: 「信用格付」または単に「格付」。格付会社の文脈では「格付」が一般的。動詞の rate は「格付けする」。
- **避ける訳**: クレジット評価, 信用点数
- **用例**:
  - EN: The agency assigned the company its highest credit rating, citing a strong balance sheet.
    - JA（運用会社）: 同社の信用格付は、強固な財務基盤を理由に最上位に設定された。 〔格付投資情報センター（R&I）格付付与時の説明〕
    - JA（報道）: 格付会社は堅調なバランスシートを理由に同社を最上位級に格付けした。 〔日本経済新聞 記事〕

### Creditworthiness — 信用力
*別訳: 信用度, 支払能力 ｜ レジスター: formal*

- **定義**: 借り手が債務を返済できる能力と可能性の程度。
- **翻訳メモ**: 「信用力」が最も自然。文脈により「信用度」。creditworthy は「信用力のある」。
- **避ける訳**: クレジットワージネス, 信用価値
- **用例**:
  - EN: The lender reassessed the borrower's creditworthiness before extending new financing.
    - JA（運用会社）: 貸し手は新規融資に先立ち、借り手の信用力を再評価した。 〔格付投資情報センター（R&I）分析資料〕
    - JA（報道）: 銀行は追加融資の前に、借り手の信用力を見直した。 〔日本経済新聞 記事〕

### Default — デフォルト
*別訳: 債務不履行, 支払不能 ｜ レジスター: formal*

- **定義**: 利払いや元本返済など債務の法的義務を履行できない状態。
- **翻訳メモ**: 金融実務では「デフォルト」、正式・法的文脈では「債務不履行」。動詞 default on は「〜の返済が滞る」。IT用語の『初期設定』の意味と混同しないこと。
- **避ける訳**: 初期設定, デフォルト設定, 既定値
- **用例**:
  - EN: The country narrowly avoided a sovereign default after securing emergency financing.
    - JA（中央銀行）: 同国は緊急融資の確保により、ソブリンのデフォルトを辛うじて回避した。 〔日本銀行 金融システムレポート〕
    - JA（報道）: 緊急支援を取り付け、同国は国家の債務不履行を間一髪で免れた。 〔日本経済新聞 記事〕

### Deposit — 預金
*別訳: 預け金, 預貯金 ｜ レジスター: formal*

- **定義**: 銀行に預け入れられ預金者が引き出せる資金で、銀行の中核的な資金調達源。
- **翻訳メモ**: 銀行は「預金」、ゆうちょ・郵便貯金は「貯金」、両者を含めると「預貯金」。「デポジット」は不動産等の保証金の文脈のみ。
- **避ける訳**: デポジット, 頭金
- **用例**:
  - EN: Household deposits at banks rose as consumers grew more cautious about spending.
    - JA（中央銀行）: 消費者の支出姿勢が慎重になり、銀行の家計預金は増加した。 〔日本銀行 資金循環統計〕
    - JA（報道）: 個人の節約志向が強まり、銀行預金は積み上がった。 〔日本経済新聞 記事〕

### Downgrade / upgrade — 格下げ／格上げ
*別訳: 格付引き下げ, 格付引き上げ ｜ レジスター: formal*

- **定義**: 格付会社による発行体または債券の信用格付の引き下げまたは引き上げ。
- **翻訳メモ**: 動詞・名詞とも「格下げ」「格上げ」。硬い文書では「格付の引き下げ／引き上げ」。downgrade を「降格」と訳さない。
- **避ける訳**: 降格, 昇格, ダウングレード
- **用例**:
  - EN: The rating agency downgraded the bank two notches on deteriorating asset quality.
    - JA（運用会社）: 格付会社は資産の質の悪化を理由に同行を2ノッチ格下げした。 〔格付会社 格付アクション〕
    - JA（報道）: 資産内容の悪化を受け、格付会社は同行の格付を2段階引き下げた。 〔時事通信 記事〕

### Investment grade — 投資適格
*略: IG ｜ 別訳: 投資適格級, 投資適格格付 ｜ レジスター: formal*

- **定義**: BBB-（Baa3）以上の格付を指し、デフォルト確率が相対的に低く保守的な投資に適する水準。
- **翻訳メモ**: 「投資適格」で定訳。反対語は「投機的格付」。BBB以上という水準を明示する場合は「投資適格級」。
- **避ける訳**: 投資グレード, 投資等級
- **用例**:
  - EN: The bond retained its investment-grade status despite the earnings miss.
    - JA（運用会社）: 同債券は減益にもかかわらず投資適格を維持した。 〔日本格付研究所（JCR）レポート〕
    - JA（報道）: 業績の下振れにもかかわらず、この債券は投資適格級を保った。 〔ロイター 日本語版 記事〕

### Lending — 貸出
*別訳: 融資, 貸付 ｜ レジスター: formal*

- **定義**: 銀行が返済義務を伴い借り手に資金を供与すること。通常は利息を伴う。
- **翻訳メモ**: 統計・マクロ文脈は「貸出」、個別取引・企業向けは「融資」。bank lending は「銀行貸出」。lending rate は「貸出金利」。
- **避ける訳**: レンディング, 賃貸
- **用例**:
  - EN: Bank lending to small businesses expanded for the third consecutive quarter.
    - JA（中央銀行）: 中小企業向けの銀行貸出は3四半期連続で増加した。 〔日本銀行 貸出・預金動向〕
    - JA（報道）: 中小企業への融資は3四半期続けて伸びた。 〔日本経済新聞 記事〕

### Liquidity coverage ratio — 流動性カバレッジ比率
*略: LCR ｜ 別訳: 流動性規制, 流動性カバレッジ比率規制 ｜ レジスター: formal*

- **定義**: 30日間のストレス下の純資金流出を賄うだけの高品質流動資産の保有を銀行に求めるバーゼルIIIの規制。
- **翻訳メモ**: 「流動性カバレッジ比率（LCR）」が正式訳。制度全般を指す場合は「流動性規制」。high-quality liquid assets は「適格流動資産」。
- **避ける訳**: 流動性補償比率, リクイディティカバレッジ
- **用例**:
  - EN: All major banks reported liquidity coverage ratios well above the 100% minimum.
    - JA（当局）: 主要行はいずれも、流動性カバレッジ比率が最低基準の100%を大きく上回ると報告した。 〔金融庁 バーゼル規制に関する開示〕
    - JA（報道）: 大手行の流動性カバレッジ比率は、いずれも規制下限の100%を大きく超えた。 〔日本経済新聞 記事〕

### Net interest margin — 利ざや
*略: NIM ｜ 別訳: 純金利マージン, 資金利ざや ｜ レジスター: formal*

- **定義**: 銀行が貸出で得る金利収入と預金に支払う金利との差を、利息稼得資産に対する比率で示したもの。
- **翻訳メモ**: 「利ざや」が最も一般的。分析資料では「純金利マージン」も。「預貸金利ざや」など具体語にも留意。
- **避ける訳**: 純利子率, 金利差益
- **用例**:
  - EN: Rising policy rates widened the bank's net interest margin.
    - JA（中央銀行）: 政策金利の上昇により、同行の利ざやは拡大した。 〔日本銀行 金融システムレポート〕
    - JA（報道）: 利上げを追い風に、銀行の資金利ざやは改善した。 〔日本経済新聞 記事〕

### Non-performing loan — 不良債権
*略: NPL ｜ 別訳: 不良貸出, 延滞債権 ｜ レジスター: formal*

- **定義**: 借り手が債務不履行に陥るか、通常90日以上支払いが滞っている貸出。
- **翻訳メモ**: 銀行監督の文脈では「不良債権」。金融庁の開示区分では「リスク管理債権」等の関連語に注意。NPL ratio は「不良債権比率」。
- **避ける訳**: 非稼働ローン, 不履行ローン
- **用例**:
  - EN: Banks stepped up disposal of non-performing loans to clean up their balance sheets.
    - JA（当局）: 銀行は財務内容の健全化に向け、不良債権の処理を加速させた。 〔金融庁 金融レポート〕
    - JA（報道）: 各行はバランスシート改善のため、不良債権の処理を進めた。 〔日本経済新聞 記事〕

### Sovereign rating — ソブリン格付
*別訳: 国債格付, 国家信用格付 ｜ レジスター: formal*

- **定義**: 国家政府に付与される信用格付で、ソブリン債の返済能力と意思を反映する。
- **翻訳メモ**: 「ソブリン格付」がカタカナ定訳。国債そのものの格付を指す場合は「国債格付」。sovereign は「国家の／ソブリン」。
- **避ける訳**: 主権格付, 君主格付
- **用例**:
  - EN: The agency affirmed the country's sovereign rating with a stable outlook.
    - JA（運用会社）: 格付会社は同国のソブリン格付を、見通し「安定的」として据え置いた。 〔格付会社 格付アクション〕
    - JA（報道）: 格付会社は同国の国債格付を、見通しを「安定的」として維持した。 〔日本経済新聞 記事〕

### Speculative grade / high yield — 投機的格付／ハイイールド
*略: HY ｜ 別訳: 投機的等級, 高利回り債, ジャンク債 ｜ レジスター: formal*

- **定義**: BBB-（Baa3）未満の格付で、デフォルトリスクが高く利回りも相対的に高い水準。
- **翻訳メモ**: 格付の文脈では「投機的格付」、債券・投資の文脈では「ハイイールド債」。「ジャンク債」は口語的・報道的。
- **避ける訳**: スペキュラティブグレード, 投機グレード
- **用例**:
  - EN: Investors piled into speculative-grade bonds as spreads tightened.
    - JA（運用会社）: スプレッドの縮小を受け、投資家は投機的格付債への投資を積み増した。 〔格付会社 クレジットコメント〕
    - JA（報道）: 利回り差の縮小で、投資家はハイイールド債に資金を振り向けた。 〔日本経済新聞 記事〕

### Systemic risk — システミックリスク
*別訳: システム全体のリスク, 金融システム全体のリスク ｜ レジスター: formal*

- **定義**: 一つの金融機関や市場の破綻が金融システム全体に連鎖的な混乱を引き起こすリスク。
- **翻訳メモ**: 「システミックリスク」がカタカナ定訳。systematic risk（市場リスク）と混同しない。SIFI は「システム上重要な金融機関」。
- **避ける訳**: システマティックリスク, 体系的リスク, 系統的リスク
- **用例**:
  - EN: Regulators monitor large banks closely to contain systemic risk.
    - JA（中央銀行）: 当局はシステミックリスクを抑制するため、大手行を注視している。 〔日本銀行 金融システムレポート〕
    - JA（報道）: 金融庁はシステミックリスクの波及を防ぐため、大手銀行を監督している。 〔ロイター 日本語版 記事〕

## Retail investing & pensions

### Asset formation — 資産形成
*別訳: 資産づくり ｜ レジスター: formal*

- **定義**: 貯蓄や投資を通じて、時間をかけて着実に金融資産を積み上げていくこと。特に家計におけるものを指す。
- **翻訳メモ**: 資産形成 is the standard policy term used by the FSA in slogans like 貯蓄から投資へ. Distinguish from 資産運用 (asset management/investing existing assets) and 資産管理 (asset custody/administration).
- **避ける訳**: 資産構成, 資産運用
- **用例**:
  - EN: The government is encouraging a shift from savings to investment to support long-term household asset formation.
    - JA（当局）: 政府は、家計の長期的な資産形成を後押しするため、「貯蓄から投資へ」の流れを促しています。 〔金融庁 資産所得倍増プラン資料〕
    - JA（報道）: NISAやiDeCoを活用した若い世代の資産形成が広がっている。 〔読売新聞〕

### Defined benefit pension — 確定給付年金
*略: DB ｜ 別訳: 確定給付企業年金, DB年金 ｜ レジスター: formal*

- **定義**: 給与や勤続年数などに基づき将来の給付額があらかじめ約束され、運用リスクを事業主が負う年金制度。
- **翻訳メモ**: Render as 確定給付年金 or the formal 確定給付企業年金 (DB). The key contrast with DC is who bears investment risk: the employer/sponsor here. Abbreviation DB is common in Japanese pension documents.
- **避ける訳**: 確定拠出年金, 定義された給付金
- **用例**:
  - EN: Under a defined benefit plan, the employer guarantees the promised benefit regardless of investment results.
    - JA（当局）: 確定給付年金では、運用結果にかかわらず、あらかじめ約束された給付額を事業主が保証します。 〔厚生労働省 企業年金制度資料〕
    - JA（運用会社）: DB（確定給付企業年金）では、運用の巧拙にかかわらず、会社が約束した給付を支払います。 〔信託銀行 年金コンサルティング資料〕

### Defined contribution pension — 確定拠出年金
*略: DC ｜ 別訳: DC年金, 確定拠出型年金 ｜ レジスター: formal*

- **定義**: 拠出額があらかじめ定められ、将来の受取額が運用成果によって変動する、加入者が運用リスクを負う年金制度。
- **翻訳メモ**: Standard rendering is 確定拠出年金; the abbreviation DC is widely used in Japanese too. The workplace variant is 企業型確定拠出年金（企業型DC）. Contrast explicitly with 確定給付年金 (DB) when both appear.
- **避ける訳**: 定義された拠出年金, 確定給付年金
- **用例**:
  - EN: In a defined contribution plan, participants choose how to invest their own contributions and bear the resulting investment risk.
    - JA（当局）: 確定拠出年金では、加入者自身が掛金の運用方法を選び、その運用リスクを負います。 〔厚生労働省 確定拠出年金の概要〕
    - JA（運用会社）: 企業型DCでは、従業員が自分で運用商品を選び、成果に応じて将来の受取額が変わります。 〔運用会社 従業員向け投資教育資料〕

### Dollar-cost averaging — ドルコスト平均法
*略: DCA ｜ 別訳: 定額積立投資 ｜ レジスター: formal*

- **定義**: 一定の金額で定期的に買い付けることで購入単価を平準化し、投資タイミングの影響を抑える投資手法。
- **翻訳メモ**: Established term is ドルコスト平均法 even though no dollars are involved. In consumer-facing NISA/iDeCo material it is often paraphrased as 毎月一定額の積立 or simply 積立投資 to avoid the 'dollar' connotation.
- **避ける訳**: ドル費用平均, ドル建て平均法
- **用例**:
  - EN: By using dollar-cost averaging, you buy more units when prices are low and fewer when prices are high, smoothing your average cost over time.
    - JA（当局）: ドルコスト平均法では、価格が低いときに多く、高いときに少なく買い付けることで、平均購入単価をならすことができます。 〔金融庁 つみたて投資の解説〕
    - JA（運用会社）: 毎月一定額を積み立てるドルコスト平均法なら、高値づかみのリスクを抑えながらコツコツ投資できます。 〔運用会社 投資信託 販売用資料〕

### Financial literacy — 金融リテラシー
*別訳: 金融知識, 金融経済教育 ｜ レジスター: formal*

- **定義**: お金・貯蓄・投資に関して適切な判断を行うために必要な知識と判断力。
- **翻訳メモ**: Standard rendering is the katakana 金融リテラシー. The related education/policy activity is 金融経済教育 (financial and economic education), promoted by the new J-FLEC body; use that when the source refers to education programs rather than individual capability.
- **避ける訳**: 金融識字, 財務リテラシー
- **用例**:
  - EN: Improving financial literacy helps households avoid unsuitable products and invest with confidence over the long term.
    - JA（当局）: 金融リテラシーの向上は、家計が不適切な商品を避け、長期的に安心して投資を行う助けとなります。 〔金融庁 金融経済教育に関する資料〕
    - JA（報道）: 学校での金融教育が始まり、若い世代の金融リテラシー向上への関心が高まっている。 〔朝日新聞〕

### iDeCo (individual-type defined contribution pension) — iDeCo（個人型確定拠出年金）
*略: iDeCo ｜ 別訳: 個人型確定拠出年金, 個人型DC ｜ レジスター: formal*

- **定義**: 掛金の全額所得控除や運用益の非課税、受取時の税優遇がある、日本の任意加入・個人拠出型の確定拠出年金制度。
- **翻訳メモ**: Keep 'iDeCo' as-is in Latin script (lower-case i, capital D-C); it is a registered Japan-specific brand name and is not translated. The formal legal term is 個人型確定拠出年金. Do not confuse with the corporate-type 企業型DC.
- **避ける訳**: イデコ, 個人退職口座
- **用例**:
  - EN: Contributions to iDeCo are fully deductible from taxable income, which reduces income and residence tax during the accumulation phase.
    - JA（当局）: iDeCoの掛金は全額が所得控除の対象となり、積立期間中の所得税・住民税が軽減されます。 〔厚生労働省 iDeCo制度説明資料〕
    - JA（運用会社）: iDeCoの掛金は全額所得控除となるため、拠出している間の税負担を抑えられます。 〔運営管理機関 加入案内（銀行）〕

### Installment investing — 積立投資
*別訳: 積立, つみたて投資 ｜ レジスター: formal*

- **定義**: 一定の金額を定期的に投資し、長期にわたって少しずつ資産を積み上げていく手法。
- **翻訳メモ**: 積立投資 is the standard term; the hiragana つみたて form is used in the つみたて投資枠 of NISA and the former つみたてNISA. Prefer つみたて spelling when referencing those official program names.
- **避ける訳**: 積立貯金, 分割投資
- **用例**:
  - EN: With installment investing, you set a monthly amount and keep buying regardless of market ups and downs.
    - JA（当局）: 積立投資では、毎月の金額を決めて、相場の上げ下げにかかわらず買い続けます。 〔金融庁 つみたて投資枠の説明〕
    - JA（運用会社）: 毎月コツコツの積立投資なら、まとまった資金がなくても今日から始められます。 〔運用会社 つみたて商品案内〕

### Investment trust — 投資信託
*別訳: ファンド, 投信 ｜ レジスター: formal*

- **定義**: 多くの投資家から集めた資金を専門家がまとめて運用し、分散投資を行う金融商品。
- **翻訳メモ**: Standard rendering is 投資信託, colloquially 投信 or ファンド. In Japanese retail context this term covers both open-end mutual-fund-style products and other pooled vehicles; it is the default translation for both 'investment trust' and 'mutual fund'.
- **避ける訳**: 投資信頼, 信託投資
- **用例**:
  - EN: An investment trust lets even small investors gain diversified exposure to many stocks and bonds through a single product.
    - JA（当局）: 投資信託を利用すれば、少額からでも多くの株式や債券に分散投資することができます。 〔金融庁 投資の基礎知識〕
    - JA（運用会社）: 投信は、1本買うだけで世界中の株や債券に分散投資できる手軽な商品です。 〔証券会社 投信ラインナップ案内〕

### Long-term diversified investment — 長期・積立・分散投資
*別訳: 長期・分散投資, 長期分散投資 ｜ レジスター: formal*

- **定義**: 長い運用期間・定期的な積立・分散を組み合わせ、リスクを抑えて安定的な運用成果を目指す投資の考え方。
- **翻訳メモ**: The FSA's signature phrase is the three-part 長期・積立・分散投資 (long-term, installment, diversified). Keep the three elements with interpuncts (・). If the source omits 'installment', use 長期・分散投資.
- **避ける訳**: 長期多様投資, 長い分散投資
- **用例**:
  - EN: The FSA promotes long-term, installment, and diversified investment as the cornerstone of stable household asset formation.
    - JA（当局）: 金融庁は、安定的な資産形成の基本として「長期・積立・分散投資」を推奨しています。 〔金融庁 資産形成の基本資料〕
    - JA（運用会社）: 長期・積立・分散を心がければ、値動きに一喜一憂せず資産を育てられます。 〔運用会社 投資教育セミナー資料〕

### Mutual fund — ミューチュアルファンド
*別訳: 投資信託, オープン型投資信託 ｜ レジスター: formal*

- **定義**: 純資産価値に基づいて随時発行・解約が行われるオープン型の投資信託で、米国型の個人投資で一般的な商品。
- **翻訳メモ**: In Japanese, 'mutual fund' is almost always rendered as 投資信託, the same as 'investment trust'; the katakana ミューチュアルファンド appears only when specifically referring to US products. Prefer 投資信託 unless the source stresses the American context.
- **避ける訳**: 相互基金, 共同基金
- **用例**:
  - EN: US mutual funds are typically open-end, issuing new shares as investors buy in and redeeming them at net asset value.
    - JA（運用会社）: 米国のミューチュアルファンドは通常オープン型で、投資家の購入に応じて新たに口数を発行し、純資産価値で解約します。 〔運用会社 海外ファンド解説資料〕
    - JA（報道）: 米国の投資信託（ミューチュアルファンド）は、日々基準価額で売買される仕組みが一般的だ。 〔日経ヴェリタス〕

### NISA (Nippon Individual Savings Account) — NISA（少額投資非課税制度）
*略: NISA ｜ 別訳: 少額投資非課税制度, 新NISA ｜ レジスター: formal*

- **定義**: 個人が一定の年間・生涯上限まで株式や投資信託に投資し、値上がり益や配当が非課税となる日本の税制優遇制度。
- **翻訳メモ**: Keep 'NISA' in the Latin alphabet; it is a Japan-specific program name and is never translated or transliterated into katakana. The 2024 revamp is called 新NISA (shin-NISA). Spell out the account tiers as つみたて投資枠 (accumulation portion) and 成長投資枠 (growth portion).
- **避ける訳**: ニーサ口座, 日本個人貯蓄口座
- **用例**:
  - EN: Under the new NISA system launched in 2024, the annual investment limit was significantly expanded and the tax-exempt holding period made permanent.
    - JA（当局）: 2024年から始まった新しいNISA制度では、年間投資枠が大幅に拡充され、非課税保有期間が無期限化されました。 〔金融庁 NISA特設ウェブサイト〕
    - JA（運用会社）: 2024年スタートの新NISAでは、年間の投資枠が大きく広がり、非課税で保有できる期間が一生涯となりました。 〔証券会社 NISA商品案内〕
    - JA（報道）: 新NISAは今年1月に始まり、非課税枠の拡大で個人マネーの流入が加速している。 〔日本経済新聞〕

### Payout / distribution — 分配金
*別訳: 収益分配金, 分配 ｜ レジスター: formal*

- **定義**: 投資信託が、その収益や場合によっては元本の一部から、保有者に支払う金銭。
- **翻訳メモ**: For fund payouts use 分配金 (formally 収益分配金). Distinguish 普通分配金 (ordinary/taxable distribution from gains) and 特別分配金／元本払戻金 (return of principal). For stock dividends use 配当金, not 分配金.
- **避ける訳**: 配当金, 配分金
- **用例**:
  - EN: A high distribution does not necessarily mean strong performance, since part of it may be a return of your own principal.
    - JA（当局）: 分配金が高いことは必ずしも好成績を意味せず、その一部が元本の払戻しである場合があります。 〔金融庁 投資信託の分配金に関する注意喚起〕
    - JA（運用会社）: 毎月分配型の分配金には、運用益だけでなく元本の一部（特別分配金）が含まれることがあります。 〔運用会社 投資信託 目論見書補完資料〕

### Redemption — 解約・償還
*別訳: 解約, 償還 ｜ レジスター: formal*

- **定義**: 投資家が保有口数を換金する「解約」や、ファンドが満期を迎えて元本を払い戻す「償還」を指す。
- **翻訳メモ**: Two distinct Japanese words: 解約 is investor-initiated cash-out (selling units back), while 償還 is the fund's scheduled maturity/wind-up return of principal (繰上償還 = early redemption). Choose based on who initiates and why; do not merge them.
- **避ける訳**: 返済, 買戻し
- **用例**:
  - EN: If a fund's net assets fall too low, the manager may carry out an early redemption before the scheduled maturity.
    - JA（運用会社）: ファンドの純資産額が一定を下回ると、運用会社は当初の償還日より前に繰上償還を行う場合があります。 〔運用会社 目論見書〕
    - JA（当局）: 投資家はいつでも解約して換金できますが、信託財産留保額が差し引かれることがあります。 〔金融庁 投資信託の仕組み解説〕

### Robo-advisor — ロボアドバイザー
*別訳: ロボアド, 自動資産運用サービス ｜ レジスター: formal*

- **定義**: アルゴリズムと利用者のリスク許容度に基づき、分散投資のポートフォリオを自動で構築・運用するオンラインサービス。
- **翻訳メモ**: Standard rendering is the katakana ロボアドバイザー, commonly shortened to ロボアド. Distinguish 助言型 (advisory-only) from 一任型 (discretionary) robo-advisors when the source specifies the model.
- **避ける訳**: ロボット顧問, 自動助言者
- **用例**:
  - EN: A robo-advisor asks a few questions about your risk tolerance and then automatically allocates and rebalances your portfolio.
    - JA（運用会社）: ロボアドバイザーは、リスク許容度に関するいくつかの質問に答えるだけで、自動的に資産配分やリバランスを行います。 〔運用会社 ロボアドサービス紹介〕
    - JA（報道）: ロボアドの預かり資産が拡大し、投資初心者の受け皿となっている。 〔日本経済新聞〕

### Tax-exempt — 非課税
*別訳: 税制優遇, 非課税扱い ｜ レジスター: formal*

- **定義**: NISA口座内の運用益など、税金が課されない所得・利益・口座などを指す語。
- **翻訳メモ**: Use 非課税 for the strict 'no tax is levied' sense. When the source means broader favorable treatment (deductions, deferral), 税制優遇 (preferential tax treatment) is more accurate. Do not use 免税, which implies duty-free/consumption-tax exemption.
- **避ける訳**: 免税, 課税免除
- **用例**:
  - EN: Within the NISA account, gains and dividends are tax-exempt, unlike in a regular taxable brokerage account.
    - JA（当局）: NISA口座内では、通常の課税口座と異なり、値上がり益や配当金が非課税となります。 〔金融庁 NISAガイドブック〕
    - JA（運用会社）: 特定口座では約20％課税されますが、NISAなら利益はまるごと非課税です。 〔証券会社 口座開設案内〕

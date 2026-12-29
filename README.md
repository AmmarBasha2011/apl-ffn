Last updated: 2026-12-06

# مكتبة ffn للغة APL

مكتبة ffn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ffn`.

## التثبيت

```
عمار مكتبة تحميل ffn
```

أو من داخل مشروعك:

```apl
استورد ffn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ffn`، فلازم تكون متسطبة:

```
pip install ffn
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 86، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فن_بيانات_بيانات_بروفيدير` | `ffn.data.DataProvider` | دالة |
| `فن_بيانات_جلب` | `ffn.data.get` | دالة |
| `فن_بيانات_جلب_بروفيدير` | `ffn.data.get_provider` | دالة |
| `فن_بيانات_كسف` | `ffn.data.csv` | دالة |
| `فن_بيانات_ويب` | `ffn.data.web` | دالة |
| `فن_بيانات_يف` | `ffn.data.yf` | دالة |
| `فن_كور_أسقط_دوبليكات_كولس` | `ffn.core.drop_duplicate_cols` | دالة |
| `فن_كور_إلى_بريك_فهرس` | `ffn.core.to_price_index` | دالة |
| `فن_كور_إلى_دراودون_سيريس` | `ffn.core.to_drawdown_series` | دالة |
| `فن_كور_إلى_ريتورنس` | `ffn.core.to_returns` | دالة |
| `فن_كور_إلى_سجل_ريتورنس` | `ffn.core.to_log_returns` | دالة |
| `فن_كور_إلى_مونثلي` | `ffn.core.to_monthly` | دالة |
| `فن_كور_إلى_ولسير_بيرفورمانك_فهرس` | `ffn.core.to_ulcer_performance_index` | دالة |
| `فن_كور_إلى_ولسير_فهرس` | `ffn.core.to_ulcer_index` | دالة |
| `فن_كور_إلى_يكسيس_ريتورنس` | `ffn.core.to_excess_returns` | دالة |
| `فن_كور_اسفريق_اكتوال` | `ffn.core.asfreq_actual` | دالة |
| `فن_كور_انواليز` | `ffn.core.annualize` | دالة |
| `فن_كور_بلوت_كور_هيتماب` | `ffn.core.plot_corr_heatmap` | دالة |
| `فن_كور_بلوت_هيتماب` | `ffn.core.plot_heatmap` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات` | `ffn.core.PerformanceStats` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_إلى_كسف` | `ffn.core.PerformanceStats.to_csv` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_بلوت` | `ffn.core.PerformanceStats.plot` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_بلوت_هيستوجرام` | `ffn.core.PerformanceStats.plot_histogram` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_ديسبلي` | `ffn.core.PerformanceStats.display` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_ديسبلي_لوكباك_ريتورنس` | `ffn.core.PerformanceStats.display_lookback_returns` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_ديسبلي_مونثلي_ريتورنس` | `ffn.core.PerformanceStats.display_monthly_returns` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_ضبط_تاريخ_مدى` | `ffn.core.PerformanceStats.set_date_range` | دالة |
| `فن_كور_بيرفورمانك_إحصاءات_ضبط_ريسكفري_معدل` | `ffn.core.PerformanceStats.set_riskfree_rate` | دالة |
| `فن_كور_جلب_نوم_أيام_ريكويريد` | `ffn.core.get_num_days_required` | دالة |
| `فن_كور_جمّع_إحصاءات` | `ffn.core.GroupStats` | دالة |
| `فن_كور_جمّع_إحصاءات_إلى_كسف` | `ffn.core.GroupStats.to_csv` | دالة |
| `فن_كور_جمّع_إحصاءات_بلوت` | `ffn.core.GroupStats.plot` | دالة |
| `فن_كور_جمّع_إحصاءات_بلوت_سكاتير_ماتريكس` | `ffn.core.GroupStats.plot_scatter_matrix` | دالة |
| `فن_كور_جمّع_إحصاءات_بلوت_كوريلاتيون` | `ffn.core.GroupStats.plot_correlation` | دالة |
| `فن_كور_جمّع_إحصاءات_بلوت_هيستوجرامس` | `ffn.core.GroupStats.plot_histograms` | دالة |
| `فن_كور_جمّع_إحصاءات_ديسبلي` | `ffn.core.GroupStats.display` | دالة |
| `فن_كور_جمّع_إحصاءات_ديسبلي_لوكباك_ريتورنس` | `ffn.core.GroupStats.display_lookback_returns` | دالة |
| `فن_كور_جمّع_إحصاءات_ضبط_تاريخ_مدى` | `ffn.core.GroupStats.set_date_range` | دالة |
| `فن_كور_جمّع_إحصاءات_ضبط_ريسكفري_معدل` | `ffn.core.GroupStats.set_riskfree_rate` | دالة |
| `فن_كور_حد_ويغتس` | `ffn.core.limit_weights` | دالة |
| `فن_كور_دراودون_ديتيلس` | `ffn.core.drawdown_details` | دالة |
| `فن_كور_دينواليز` | `ffn.core.deannualize` | دالة |
| `فن_كور_رولابلي` | `ffn.core.rollapply` | دالة |
| `فن_كور_ريباس` | `ffn.core.rebase` | دالة |
| `فن_كور_ريسامبل_ريتورنس` | `ffn.core.resample_returns` | دالة |
| `فن_كور_ريسكال` | `ffn.core.rescale` | دالة |
| `فن_كور_سنة_فراك` | `ffn.core.year_frac` | دالة |
| `فن_كور_عشوائي_ويغتس` | `ffn.core.random_weights` | دالة |
| `فن_كور_كالك_أقصى_دراودون` | `ffn.core.calc_max_drawdown` | دالة |
| `فن_كور_كالك_إجمالي_ريتورن` | `ffn.core.calc_total_return` | دالة |
| `فن_كور_كالك_إحصاءات` | `ffn.core.calc_stats` | دالة |
| `فن_كور_كالك_بروب_باكتيست_وفيرفيتينج` | `ffn.core.calc_prob_backtest_overfitting` | دالة |
| `فن_كور_كالك_بروب_موم` | `ffn.core.calc_prob_mom` | دالة |
| `فن_كور_كالك_بيرف_إحصاءات` | `ffn.core.calc_perf_stats` | دالة |
| `فن_كور_كالك_ديفلاتيد_شارب_راتيو` | `ffn.core.calc_deflated_sharpe_ratio` | دالة |
| `فن_كور_كالك_ريسك_ريتورن_راتيو` | `ffn.core.calc_risk_return_ratio` | دالة |
| `فن_كور_كالك_سورتينو_راتيو` | `ffn.core.calc_sortino_ratio` | دالة |
| `فن_كور_كالك_شارب` | `ffn.core.calc_sharpe` | دالة |
| `فن_كور_كالك_فتكا` | `ffn.core.calc_ftca` | دالة |
| `فن_كور_كالك_كاجر` | `ffn.core.calc_cagr` | دالة |
| `فن_كور_كالك_كالمار_راتيو` | `ffn.core.calc_calmar_ratio` | دالة |
| `فن_كور_كالك_كلوستيرس` | `ffn.core.calc_clusters` | دالة |
| `فن_كور_كالك_متد` | `ffn.core.calc_mtd` | دالة |
| `فن_كور_كالك_متوسط_فار_ويغتس` | `ffn.core.calc_mean_var_weights` | دالة |
| `فن_كور_كالك_يتد` | `ffn.core.calc_ytd` | دالة |
| `فن_كور_كالك_يرك_ويغتس` | `ffn.core.calc_erc_weights` | دالة |
| `فن_كور_كالك_يكسبيكتيد_أقصى_شارب` | `ffn.core.calc_expected_max_sharpe` | دالة |
| `فن_كور_كالك_ينف_فول_ويغتس` | `ffn.core.calc_inv_vol_weights` | دالة |
| `فن_كور_كالك_ينفورماتيون_راتيو` | `ffn.core.calc_information_ratio` | دالة |
| `فن_كور_مدّد_بانداس` | `ffn.core.extend_pandas` | دالة |
| `فن_كور_ميرج` | `ffn.core.merge` | دالة |
| `فن_كور_وينسوريز` | `ffn.core.winsorize` | دالة |
| `فن_كور_ينفير_فريق` | `ffn.core.infer_freq` | دالة |
| `فن_كور_ينفير_نبيريودس` | `ffn.core.infer_nperiods` | دالة |
| `فن_وتيلس_اس_بيرسينت` | `ffn.utils.as_percent` | دالة |
| `فن_وتيلس_اس_فورمات` | `ffn.utils.as_format` | دالة |
| `فن_وتيلس_بارس_ارج` | `ffn.utils.parse_arg` | دالة |
| `فن_وتيلس_جلب_فريق_اسم` | `ffn.utils.get_freq_name` | دالة |
| `فن_وتيلس_سكال` | `ffn.utils.scale` | دالة |
| `فن_وتيلس_فمتب` | `ffn.utils.fmtp` | دالة |
| `فن_وتيلس_فمتبن` | `ffn.utils.fmtpn` | دالة |
| `فن_وتيلس_فمتن` | `ffn.utils.fmtn` | دالة |
| `فن_وتيلس_كلين_تيكير` | `ffn.utils.clean_ticker` | دالة |
| `فن_وتيلس_كلين_تيكيرس` | `ffn.utils.clean_tickers` | دالة |
| `فن_وتيلس_ميمويز` | `ffn.utils.memoize` | دالة |
| `فن_ياهو_دونلود` | `ffn.yahoo.download` | دالة |
| `فن_ترادينج_DAYS_PER_YEAR` | `ffn.TRADING_DAYS_PER_YEAR` | ثابت |
| `فن_كور_ترادينج_DAYS_PER_YEAR` | `ffn.core.TRADING_DAYS_PER_YEAR` | ثابت |

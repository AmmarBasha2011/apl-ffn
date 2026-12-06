"""مولّد تلقائياً — مكتبة ffn لـ APL.

مكتبة ffn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ffn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FFN_FUNCS = {
    "فن_بيانات_بيانات_بروفيدير": "ffn.data.DataProvider",
    "فن_بيانات_جلب": "ffn.data.get",
    "فن_بيانات_جلب_بروفيدير": "ffn.data.get_provider",
    "فن_بيانات_كسف": "ffn.data.csv",
    "فن_بيانات_ويب": "ffn.data.web",
    "فن_بيانات_يف": "ffn.data.yf",
    "فن_كور_أسقط_دوبليكات_كولس": "ffn.core.drop_duplicate_cols",
    "فن_كور_إلى_بريك_فهرس": "ffn.core.to_price_index",
    "فن_كور_إلى_دراودون_سيريس": "ffn.core.to_drawdown_series",
    "فن_كور_إلى_ريتورنس": "ffn.core.to_returns",
    "فن_كور_إلى_سجل_ريتورنس": "ffn.core.to_log_returns",
    "فن_كور_إلى_مونثلي": "ffn.core.to_monthly",
    "فن_كور_إلى_ولسير_بيرفورمانك_فهرس": "ffn.core.to_ulcer_performance_index",
    "فن_كور_إلى_ولسير_فهرس": "ffn.core.to_ulcer_index",
    "فن_كور_إلى_يكسيس_ريتورنس": "ffn.core.to_excess_returns",
    "فن_كور_اسفريق_اكتوال": "ffn.core.asfreq_actual",
    "فن_كور_انواليز": "ffn.core.annualize",
    "فن_كور_بلوت_كور_هيتماب": "ffn.core.plot_corr_heatmap",
    "فن_كور_بلوت_هيتماب": "ffn.core.plot_heatmap",
    "فن_كور_بيرفورمانك_إحصاءات": "ffn.core.PerformanceStats",
    "فن_كور_بيرفورمانك_إحصاءات_إلى_كسف": "ffn.core.PerformanceStats.to_csv",
    "فن_كور_بيرفورمانك_إحصاءات_بلوت": "ffn.core.PerformanceStats.plot",
    "فن_كور_بيرفورمانك_إحصاءات_بلوت_هيستوجرام": "ffn.core.PerformanceStats.plot_histogram",
    "فن_كور_بيرفورمانك_إحصاءات_ديسبلي": "ffn.core.PerformanceStats.display",
    "فن_كور_بيرفورمانك_إحصاءات_ديسبلي_لوكباك_ريتورنس": "ffn.core.PerformanceStats.display_lookback_returns",
    "فن_كور_بيرفورمانك_إحصاءات_ديسبلي_مونثلي_ريتورنس": "ffn.core.PerformanceStats.display_monthly_returns",
    "فن_كور_بيرفورمانك_إحصاءات_ضبط_تاريخ_مدى": "ffn.core.PerformanceStats.set_date_range",
    "فن_كور_بيرفورمانك_إحصاءات_ضبط_ريسكفري_معدل": "ffn.core.PerformanceStats.set_riskfree_rate",
    "فن_كور_جلب_نوم_أيام_ريكويريد": "ffn.core.get_num_days_required",
    "فن_كور_جمّع_إحصاءات": "ffn.core.GroupStats",
    "فن_كور_جمّع_إحصاءات_إلى_كسف": "ffn.core.GroupStats.to_csv",
    "فن_كور_جمّع_إحصاءات_بلوت": "ffn.core.GroupStats.plot",
    "فن_كور_جمّع_إحصاءات_بلوت_سكاتير_ماتريكس": "ffn.core.GroupStats.plot_scatter_matrix",
    "فن_كور_جمّع_إحصاءات_بلوت_كوريلاتيون": "ffn.core.GroupStats.plot_correlation",
    "فن_كور_جمّع_إحصاءات_بلوت_هيستوجرامس": "ffn.core.GroupStats.plot_histograms",
    "فن_كور_جمّع_إحصاءات_ديسبلي": "ffn.core.GroupStats.display",
    "فن_كور_جمّع_إحصاءات_ديسبلي_لوكباك_ريتورنس": "ffn.core.GroupStats.display_lookback_returns",
    "فن_كور_جمّع_إحصاءات_ضبط_تاريخ_مدى": "ffn.core.GroupStats.set_date_range",
    "فن_كور_جمّع_إحصاءات_ضبط_ريسكفري_معدل": "ffn.core.GroupStats.set_riskfree_rate",
    "فن_كور_حد_ويغتس": "ffn.core.limit_weights",
    "فن_كور_دراودون_ديتيلس": "ffn.core.drawdown_details",
    "فن_كور_دينواليز": "ffn.core.deannualize",
    "فن_كور_رولابلي": "ffn.core.rollapply",
    "فن_كور_ريباس": "ffn.core.rebase",
    "فن_كور_ريسامبل_ريتورنس": "ffn.core.resample_returns",
    "فن_كور_ريسكال": "ffn.core.rescale",
    "فن_كور_سنة_فراك": "ffn.core.year_frac",
    "فن_كور_عشوائي_ويغتس": "ffn.core.random_weights",
    "فن_كور_كالك_أقصى_دراودون": "ffn.core.calc_max_drawdown",
    "فن_كور_كالك_إجمالي_ريتورن": "ffn.core.calc_total_return",
    "فن_كور_كالك_إحصاءات": "ffn.core.calc_stats",
    "فن_كور_كالك_بروب_باكتيست_وفيرفيتينج": "ffn.core.calc_prob_backtest_overfitting",
    "فن_كور_كالك_بروب_موم": "ffn.core.calc_prob_mom",
    "فن_كور_كالك_بيرف_إحصاءات": "ffn.core.calc_perf_stats",
    "فن_كور_كالك_ديفلاتيد_شارب_راتيو": "ffn.core.calc_deflated_sharpe_ratio",
    "فن_كور_كالك_ريسك_ريتورن_راتيو": "ffn.core.calc_risk_return_ratio",
    "فن_كور_كالك_سورتينو_راتيو": "ffn.core.calc_sortino_ratio",
    "فن_كور_كالك_شارب": "ffn.core.calc_sharpe",
    "فن_كور_كالك_فتكا": "ffn.core.calc_ftca",
    "فن_كور_كالك_كاجر": "ffn.core.calc_cagr",
    "فن_كور_كالك_كالمار_راتيو": "ffn.core.calc_calmar_ratio",
    "فن_كور_كالك_كلوستيرس": "ffn.core.calc_clusters",
    "فن_كور_كالك_متد": "ffn.core.calc_mtd",
    "فن_كور_كالك_متوسط_فار_ويغتس": "ffn.core.calc_mean_var_weights",
    "فن_كور_كالك_يتد": "ffn.core.calc_ytd",
    "فن_كور_كالك_يرك_ويغتس": "ffn.core.calc_erc_weights",
    "فن_كور_كالك_يكسبيكتيد_أقصى_شارب": "ffn.core.calc_expected_max_sharpe",
    "فن_كور_كالك_ينف_فول_ويغتس": "ffn.core.calc_inv_vol_weights",
    "فن_كور_كالك_ينفورماتيون_راتيو": "ffn.core.calc_information_ratio",
    "فن_كور_مدّد_بانداس": "ffn.core.extend_pandas",
    "فن_كور_ميرج": "ffn.core.merge",
    "فن_كور_وينسوريز": "ffn.core.winsorize",
    "فن_كور_ينفير_فريق": "ffn.core.infer_freq",
    "فن_كور_ينفير_نبيريودس": "ffn.core.infer_nperiods",
    "فن_وتيلس_اس_بيرسينت": "ffn.utils.as_percent",
    "فن_وتيلس_اس_فورمات": "ffn.utils.as_format",
    "فن_وتيلس_بارس_ارج": "ffn.utils.parse_arg",
    "فن_وتيلس_جلب_فريق_اسم": "ffn.utils.get_freq_name",
    "فن_وتيلس_سكال": "ffn.utils.scale",
    "فن_وتيلس_فمتب": "ffn.utils.fmtp",
    "فن_وتيلس_فمتبن": "ffn.utils.fmtpn",
    "فن_وتيلس_فمتن": "ffn.utils.fmtn",
    "فن_وتيلس_كلين_تيكير": "ffn.utils.clean_ticker",
    "فن_وتيلس_كلين_تيكيرس": "ffn.utils.clean_tickers",
    "فن_وتيلس_ميمويز": "ffn.utils.memoize",
    "فن_ياهو_دونلود": "ffn.yahoo.download",
}

FFN_CONSTS = {
    "فن_ترادينج_DAYS_PER_YEAR": "ffn.TRADING_DAYS_PER_YEAR",
    "فن_كور_ترادينج_DAYS_PER_YEAR": "ffn.core.TRADING_DAYS_PER_YEAR",
}

IMPORT_MODULES = ['ffn', 'ffn.core', 'ffn.data', 'ffn.utils', 'ffn.yahoo']
IMPORT_CHECK = r"(?<![\w.])(?:ffn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FFN_HELP = [
    "# ffn - مكتبة ffn للغة APL",
]

_FFN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ffn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FFN_CONSTS:
        return FFN_CONSTS[word]
    if word in FFN_FUNCS:
        return FFN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FFN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FFN_TOKEN.sub(_ffn_replace, text)

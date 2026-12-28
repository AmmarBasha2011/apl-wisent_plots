"""مولّد تلقائياً — مكتبة wisent_plots لـ APL.

مكتبة wisent_plots للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wisent_plots، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WISENT_PLOTS_FUNCS = {
    "مكتبة_تشارتس_اري_اري_تشارت_اري_تشارت": "wisent_plots.charts.area.area_chart.AreaChart",
    "مكتبة_تشارتس_اري_اري_تشارت_اري_تشارت_بلوت": "wisent_plots.charts.area.area_chart.AreaChart.plot",
    "مكتبة_تشارتس_اري_اري_تشارت_اري_تشارت_بلوت_مولتيبل": "wisent_plots.charts.area.area_chart.AreaChart.plot_multiple",
    "مكتبة_تشارتس_اري_اري_تشارت_اري_تشارت_ساف": "wisent_plots.charts.area.area_chart.AreaChart.save",
    "مكتبة_تشارتس_اري_اري_تشارت_رينديرير_ريندير_اري_تشارت": "wisent_plots.charts.area.area_chart_renderer.render_area_chart",
    "مكتبة_تشارتس_اري_اري_تشارت_كومبونينتس_ريندير_تيتل_اند_ليجيند": "wisent_plots.charts.area.area_chart_components.render_title_and_legend",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_2_باتيرنس_SVG_اري_تشارت_2_باتيرنس": "wisent_plots.charts.area.svg_area_chart_2patterns.SVGAreaChart2Patterns",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_2_باتيرنس_SVG_اري_تشارت_2_باتيرنس_إنشاء_تشارت": "wisent_plots.charts.area.svg_area_chart_2patterns.SVGAreaChart2Patterns.create_chart",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_2_باتيرنس_SVG_اري_تشارت_2_باتيرنس_ساف_سفج": "wisent_plots.charts.area.svg_area_chart_2patterns.SVGAreaChart2Patterns.save_svg",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_SVG_اري_تشارت": "wisent_plots.charts.area.svg_area_chart.SVGAreaChart",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_SVG_اري_تشارت_إنشاء_تشارت": "wisent_plots.charts.area.svg_area_chart.SVGAreaChart.create_chart",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_SVG_اري_تشارت_ساف_بنج": "wisent_plots.charts.area.svg_area_chart.SVGAreaChart.save_png",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_SVG_اري_تشارت_ساف_سفج": "wisent_plots.charts.area.svg_area_chart.SVGAreaChart.save_svg",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_باتيرن_SVG_اري_تشارت_باتيرن": "wisent_plots.charts.area.svg_area_chart_pattern.SVGAreaChartPattern",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_باتيرن_SVG_اري_تشارت_باتيرن_إنشاء_تشارت": "wisent_plots.charts.area.svg_area_chart_pattern.SVGAreaChartPattern.create_chart",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_باتيرن_SVG_اري_تشارت_باتيرن_ساف_سفج": "wisent_plots.charts.area.svg_area_chart_pattern.SVGAreaChartPattern.save_svg",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_جرادينت_SVG_اري_تشارت_جرادينت": "wisent_plots.charts.area.svg_area_chart_gradient.SVGAreaChartGradient",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_جرادينت_SVG_اري_تشارت_جرادينت_إنشاء_تشارت": "wisent_plots.charts.area.svg_area_chart_gradient.SVGAreaChartGradient.create_chart",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_جرادينت_SVG_اري_تشارت_جرادينت_ساف_سفج": "wisent_plots.charts.area.svg_area_chart_gradient.SVGAreaChartGradient.save_svg",
    "مكتبة_تشارتس_بار_بار_تشارت_بار_تشارت": "wisent_plots.charts.bar.bar_chart.BarChart",
    "مكتبة_تشارتس_بار_بار_تشارت_بار_تشارت_بلوت": "wisent_plots.charts.bar.bar_chart.BarChart.plot",
    "مكتبة_تشارتس_بار_سفج_بار_تشارت_SVG_بار_تشارت": "wisent_plots.charts.bar.svg_bar_chart.SVGBarChart",
    "مكتبة_تشارتس_بار_سفج_بار_تشارت_SVG_بار_تشارت_إنشاء_تشارت": "wisent_plots.charts.bar.svg_bar_chart.SVGBarChart.create_chart",
    "مكتبة_تشارتس_بوبل_بوبل_تشارت_بوبل_تشارت": "wisent_plots.charts.bubble.bubble_chart.BubbleChart",
    "مكتبة_تشارتس_بوبل_بوبل_تشارت_بوبل_تشارت_بلوت": "wisent_plots.charts.bubble.bubble_chart.BubbleChart.plot",
    "مكتبة_تشارتس_بوبل_بوبل_تشارت_بوبل_تشارت_ساف_سفج": "wisent_plots.charts.bubble.bubble_chart.BubbleChart.save_svg",
    "مكتبة_تشارتس_بوبل_سفج_بوبل_تشارت_SVG_بوبل_تشارت": "wisent_plots.charts.bubble.svg_bubble_chart.SVGBubbleChart",
    "مكتبة_تشارتس_بوبل_سفج_بوبل_تشارت_SVG_بوبل_تشارت_إنشاء_تشارت": "wisent_plots.charts.bubble.svg_bubble_chart.SVGBubbleChart.create_chart",
    "مكتبة_تشارتس_بوبل_سفج_بوبل_تشارت_SVG_بوبل_تشارت_ساف_سفج": "wisent_plots.charts.bubble.svg_bubble_chart.SVGBubbleChart.save_svg",
    "مكتبة_تشارتس_بوبل_سفج_رادار_بوبل_تشارت_SVG_رادار_بوبل_تشارت": "wisent_plots.charts.bubble.svg_radar_bubble_chart.SVGRadarBubbleChart",
    "مكتبة_تشارتس_بوبل_سفج_رادار_بوبل_تشارت_SVG_رادار_بوبل_تشارت_إنشاء_تشارت": "wisent_plots.charts.bubble.svg_radar_bubble_chart.SVGRadarBubbleChart.create_chart",
    "مكتبة_تشارتس_بوبل_سفج_رادار_بوبل_تشارت_SVG_رادار_بوبل_تشارت_ساف_سفج": "wisent_plots.charts.bubble.svg_radar_bubble_chart.SVGRadarBubbleChart.save_svg",
    "مكتبة_تشارتس_بي_بي_تشارت_بي_تشارت": "wisent_plots.charts.pie.pie_chart.PieChart",
    "مكتبة_تشارتس_بي_بي_تشارت_بي_تشارت_بلوت": "wisent_plots.charts.pie.pie_chart.PieChart.plot",
    "مكتبة_تشارتس_بي_بي_تشارت_بي_تشارت_ساف_سفج": "wisent_plots.charts.pie.pie_chart.PieChart.save_svg",
    "مكتبة_تشارتس_بي_سفج_بي_تشارت_SVG_بي_تشارت": "wisent_plots.charts.pie.svg_pie_chart.SVGPieChart",
    "مكتبة_تشارتس_بي_سفج_بي_تشارت_SVG_بي_تشارت_إنشاء_سفج": "wisent_plots.charts.pie.svg_pie_chart.SVGPieChart.create_svg",
    "مكتبة_تشارتس_رادار_رادار_تشارت_رادار_تشارت": "wisent_plots.charts.radar.radar_chart.RadarChart",
    "مكتبة_تشارتس_رادار_رادار_تشارت_رادار_تشارت_بلوت": "wisent_plots.charts.radar.radar_chart.RadarChart.plot",
    "مكتبة_تشارتس_رادار_رادار_تشارت_رادار_تشارت_ساف_سفج": "wisent_plots.charts.radar.radar_chart.RadarChart.save_svg",
    "مكتبة_تشارتس_رادار_سفج_رادار_تشارت_SVG_رادار_تشارت": "wisent_plots.charts.radar.svg_radar_chart.SVGRadarChart",
    "مكتبة_تشارتس_رادار_سفج_رادار_تشارت_SVG_رادار_تشارت_إنشاء_سفج": "wisent_plots.charts.radar.svg_radar_chart.SVGRadarChart.create_svg",
    "مكتبة_تشارتس_سطر_سطر_تشارت_سطر_تشارت": "wisent_plots.charts.line.line_chart.LineChart",
    "مكتبة_تشارتس_سطر_سطر_تشارت_سطر_تشارت_بلوت": "wisent_plots.charts.line.line_chart.LineChart.plot",
    "مكتبة_تشارتس_سطر_سطر_تشارت_سطر_تشارت_بلوت_مولتيبل": "wisent_plots.charts.line.line_chart.LineChart.plot_multiple",
    "مكتبة_تشارتس_سطر_سطر_تشارت_سطر_تشارت_ساف": "wisent_plots.charts.line.line_chart.LineChart.save",
    "مكتبة_تشارتس_سطر_سفج_سطر_تشارت_SVG_سطر_تشارت": "wisent_plots.charts.line.svg_line_chart.SVGLineChart",
    "مكتبة_تشارتس_سطر_سفج_سطر_تشارت_SVG_سطر_تشارت_إنشاء_تشارت": "wisent_plots.charts.line.svg_line_chart.SVGLineChart.create_chart",
    "مكتبة_تشارتس_سطر_سفج_سطر_تشارت_SVG_سطر_تشارت_ساف_سفج": "wisent_plots.charts.line.svg_line_chart.SVGLineChart.save_svg",
    "مكتبة_تشارتس_كولومن_سفج_كولومن_تشارت_SVG_كولومن_تشارت": "wisent_plots.charts.column.svg_column_chart.SVGColumnChart",
    "مكتبة_تشارتس_كولومن_سفج_كولومن_تشارت_SVG_كولومن_تشارت_إنشاء_تشارت": "wisent_plots.charts.column.svg_column_chart.SVGColumnChart.create_chart",
    "مكتبة_تشارتس_كولومن_كولومن_تشارت_كولومن_تشارت": "wisent_plots.charts.column.column_chart.ColumnChart",
    "مكتبة_تشارتس_كولومن_كولومن_تشارت_كولومن_تشارت_بلوت": "wisent_plots.charts.column.column_chart.ColumnChart.plot",
    "مكتبة_ستيليس_ستيل_إعداد_جلب_ستيل": "wisent_plots.styles.style_config.get_style",
    "مكتبة_ستيليس_ستيل_إعداد_قائمة_ستيليس": "wisent_plots.styles.style_config.list_styles",
}

WISENT_PLOTS_CONSTS = {
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_2_باتيرنس_باتيرن_TOP_B64": "wisent_plots.charts.area.svg_area_chart_2patterns.PATTERN_TOP_B64",
    "مكتبة_تشارتس_اري_سفج_اري_تشارت_2_باتيرنس_باتيرن_سكواريس_B64": "wisent_plots.charts.area.svg_area_chart_2patterns.PATTERN_SQUARES_B64",
    "مكتبة_ستيليس_ستيل_إعداد_ستيليس": "wisent_plots.styles.style_config.STYLES",
}

IMPORT_MODULES = ['wisent_plots', 'wisent_plots.styles.style_config']
IMPORT_CHECK = r"(?<![\w.])(?:wisent_plots)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WISENT_PLOTS_HELP = [
    "# wisent_plots - مكتبة wisent_plots للغة APL",
]

_WISENT_PLOTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wisent_plots_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WISENT_PLOTS_CONSTS:
        return WISENT_PLOTS_CONSTS[word]
    if word in WISENT_PLOTS_FUNCS:
        return WISENT_PLOTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WISENT_PLOTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WISENT_PLOTS_TOKEN.sub(_wisent_plots_replace, text)

from flask import Blueprint, render_template_string  # type: ignore # pyrefly: ignore
from backend.services.analytics_engine import AnalyticsEngine  # type: ignore # pyrefly: ignore
from backend.services.report_generator import ReportGenerator  # type: ignore # pyrefly: ignore

report_bp = Blueprint("report", __name__)

@report_bp.route("/api/report/view", methods=["GET"])
def view_report():
    analytics = AnalyticsEngine.get_analytics()
    html_code = ReportGenerator.generate_html_report(analytics)
    return render_template_string(html_code)

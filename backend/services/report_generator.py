class ReportGenerator:
    @staticmethod
    def generate_html_report(analytics_data: dict) -> str:
        overall = analytics_data.get("overall", {})
        rec = analytics_data.get("recommendation", {})
        topics = analytics_data.get("topic_performance", [])

        topic_rows = ""
        for t in topics:
            topic_rows += f"""
            <tr>
                <td style="padding:10px; border-bottom:1px solid #ddd;">{t['topic']}</td>
                <td style="padding:10px; border-bottom:1px solid #ddd;">{t['correct']} / {t['total']}</td>
                <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>{t['accuracy']}%</strong></td>
            </tr>
            """

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>AI Flashcard Learning Report - TCS Use Case 32</title>
            <style>
                body {{ font-family: 'Helvetica Neue', Arial, sans-serif; margin: 40px; color: #333; }}
                .header {{ border-bottom: 2px solid #6366f1; padding-bottom: 15px; margin-bottom: 30px; }}
                .title {{ font-size: 24px; font-weight: bold; color: #1e1b4b; }}
                .subtitle {{ color: #666; font-size: 14px; margin-top: 5px; }}
                .stats-grid {{ display: flex; gap: 20px; margin-bottom: 30px; }}
                .stat-box {{ background: #f3f4f6; padding: 20px; border-radius: 8px; flex: 1; text-align: center; }}
                .stat-num {{ font-size: 28px; font-weight: bold; color: #4f46e5; margin-top: 5px; }}
                .rec-box {{ background: #eef2ff; border-left: 4px solid #6366f1; padding: 20px; border-radius: 4px; margin-bottom: 30px; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                th {{ background: #f8fafc; text-align: left; padding: 12px; border-bottom: 2px solid #ddd; }}
            </style>
        </head>
        <body>
            <div class="header">
                <div class="title">⚡ AI Flashcard Learning Report</div>
                <div class="subtitle">TCS Use Case 32 — AI-Based Flashcard Creator Prototype</div>
            </div>

            <div class="stats-grid">
                <div class="stat-box"><div>Total Studied</div><div class="stat-num">{overall.get('cards_studied', 0)}</div></div>
                <div class="stat-box"><div>Correct Answers</div><div class="stat-num">{overall.get('correct_count', 0)}</div></div>
                <div class="stat-box"><div>Accuracy Rate</div><div class="stat-num">{overall.get('accuracy', 0)}%</div></div>
                <div class="stat-box"><div>Weak Topic</div><div class="stat-num" style="color:#ef4444;">{rec.get('weak_topic', 'None')}</div></div>
            </div>

            <div class="rec-box">
                <h3 style="margin-top:0; color:#3730a3;">🧠 Explainable AI Recommendation</h3>
                <p><strong>Reason:</strong> {rec.get('reason', '')}</p>
                <p><strong>Actionable Step:</strong> {rec.get('suggested_action', '')}</p>
            </div>

            <h3>📊 Topic Performance Breakdown</h3>
            <table>
                <thead>
                    <tr><th>Topic Name</th><th>Score</th><th>Accuracy</th></tr>
                </thead>
                <tbody>
                    {topic_rows or "<tr><td colspan='3' style='padding:10px;'>No study attempts recorded yet.</td></tr>"}
                </tbody>
            </table>
        </body>
        </html>
        """
        return html_content

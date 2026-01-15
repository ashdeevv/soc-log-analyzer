from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import red, orange, green, black


def score_alert(alert):
    if "Bruteforce" in alert:
        return "HIGH"
    if "scan" in alert.lower():
        return "MEDIUM"
    return "LOW"


def color_by_severity(severity):
    if severity == "HIGH":
        return red
    if severity == "MEDIUM":
        return orange
    return green


def generate_report(alerts, output="report.pdf"):
    c = canvas.Canvas(output, pagesize=A4)
    width, height = A4

    y = height - 50

    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "SOC Log Analyzer Report")
    y -= 30

    # Date
    c.setFont("Helvetica", 10)
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    c.drawString(50, y, f"Generated: {date}")
    y -= 40

    # Alerts
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Detected Alerts:")
    y -= 20

    c.setFont("Helvetica", 10)

    if not alerts:
        c.setFillColor(green)
        c.drawString(50, y, "No suspicious activity detected.")
    else:
        for alert in alerts:
            severity = score_alert(alert)
            c.setFillColor(color_by_severity(severity))
            c.drawString(50, y, f"[{severity}] {alert}")
            y -= 15

            if y < 50:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)

    c.setFillColor(black)
    c.showPage()
    c.save()

    print(f"[+] PDF report generated: {output}")
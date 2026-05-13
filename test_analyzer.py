from app import create_app
from app.services.analysis.industry_analyzer import analyze_industry
app = create_app()
with app.app_context():
    res = analyze_industry("RELIANCE.NS", None)
    import pprint
    pprint.pprint(res)

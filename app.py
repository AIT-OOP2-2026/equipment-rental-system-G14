
from flask import Flask, render_template
from models import initialize_database
from routes import blueprints

# 3つのグラフの集計関数
from services.statistics.equipment_stats import get_equipment_stock_data
from services.statistics.monthly_stats import get_monthly_stats
from services.statistics.grade_stats import get_grade_stats

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)


# ホームページ
@app.route('/')
def index():

    # 備品の残り在庫数
    chart_data = get_equipment_stock_data()

    # 月別貸出件数
    monthly_stats = get_monthly_stats()

    # 学年別利用回数
    grade_stats = get_grade_stats()

    return render_template(
        'index.html',
        chart_data=chart_data,
        monthly_stats=monthly_stats,
        grade_stats=grade_stats
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

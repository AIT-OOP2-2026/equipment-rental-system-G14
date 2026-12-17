
from models import Equipment


def get_equipment_stock_data():
    """
    備品の残り在庫数を取得し、
    グラフ表示用のデータを作成する。
    """

    # データベースから備品情報を取得
    equipments = Equipment.select().order_by(Equipment.equipment_id)

    # グラフ用データ
    labels = []
    values = []

    # 備品ごとに名前と残り在庫数を取得
    for equipment in equipments:
        labels.append(equipment.equipment_name)
        values.append(float(equipment.available_quantity))

    # グラフ表示用のデータを返す
    return {
        "labels": labels,
        "values": values
    }

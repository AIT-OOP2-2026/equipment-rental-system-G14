
from .db import db
from .student import Student
from .equipment import Equipment
from .loan import Loan


MODELS = [
    Student,
    Equipment,
    Loan,
]


# 固定備品の初期データ
INITIAL_EQUIPMENTS = [
    {
        'equipment_id': 1,
        'equipment_name': 'グローブ',
        'total_quantity': 8,
        'available_quantity': 8
    },
    {
        'equipment_id': 2,
        'equipment_name': '野球ボール',
        'total_quantity': 5,
        'available_quantity': 5
    },
    {
        'equipment_id': 3,
        'equipment_name': 'バスケットボール',
        'total_quantity': 2,
        'available_quantity': 2
    },
    {
        'equipment_id': 4,
        'equipment_name': 'テニスラケット',
        'total_quantity': 10,
        'available_quantity': 10
    },
    {
        'equipment_id': 5,
        'equipment_name': 'テニスボール',
        'total_quantity': 10,
        'available_quantity': 10
    },
]


# データベースの初期化
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)

    # 備品が登録されていない場合のみ初期登録
    if Equipment.select().count() == 0:
        Equipment.insert_many(INITIAL_EQUIPMENTS).execute()

    db.close()

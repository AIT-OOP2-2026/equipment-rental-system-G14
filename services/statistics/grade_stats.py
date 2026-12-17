from peewee import fn
from models.loan import Loan
from models.student import Student

# 集計の対象にする学年
GRADES = [1, 2, 3, 4]


def get_grade_stats():
    """学年ごとの利用回数（貸出件数）を集計して、グラフ用のデータを返す。

    Loan（貸出）から Student（学生）をたどり、Student.grade ごとに
    Loan の件数を数える。貸出が1件もない学年も0回として含める。

    戻り値の例:
        {
            'labels': ['1年', '2年', '3年', '4年'],
            'counts': [8, 19, 7, 13],
            'total': 47,
        }
    """
    query = (Loan
             .select(Student.grade, fn.COUNT(Loan.loan_id).alias('loan_count'))
             .join(Student)                 # Loan.student → Student
             .group_by(Student.grade))

    # {学年: 件数} の辞書にする
    count_by_grade = {row.student.grade: row.loan_count for row in query}

    counts = [count_by_grade.get(grade, 0) for grade in GRADES]
    return {
        'labels': [f'{grade}年' for grade in GRADES],
        'counts': counts,
        'total': sum(counts),
    }
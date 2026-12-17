
from collections import Counter
from datetime import date
from models.loan import Loan


def get_monthly_stats():
    # 貸出日を取得
    loans = Loan.select(Loan.loan_date)

    # 年月ごとの貸出件数を集計
    monthly_counts = Counter()

    for loan in loans:
        month = loan.loan_date.strftime("%Y-%m")
        monthly_counts[month] += 1

    # 貸出データが存在しない場合
    if not monthly_counts:
        return {
            "labels": [],
            "counts": []
        }

    # 最も古い年月と最新の年月を取得
    start = min(monthly_counts)
    end = max(monthly_counts)

    current = date.fromisoformat(start + "-01")
    end_date = date.fromisoformat(end + "-01")

    labels = []
    counts = []

    # 最初の月から最後の月まで順番に処理
    while current <= end_date:
        month = current.strftime("%Y-%m")

        labels.append(month)
        counts.append(monthly_counts.get(month, 0))

        # 翌月に進む
        if current.month == 12:
            current = date(current.year + 1, 1, 1)
        else:
            current = date(
                current.year,
                current.month + 1,
                1
            )

    return {
        "labels": labels,
        "counts": counts
    }

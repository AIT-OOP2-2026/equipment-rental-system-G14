
from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, abort

from models.loan import Loan
from models.student import Student
from models.equipment import Equipment
from models.db import db


loan_bp = Blueprint('loan', __name__, url_prefix='/loans')


# 貸出一覧
@loan_bp.route('/')
def list_loans():
    loans = Loan.select().order_by(Loan.loan_date.desc())
    return render_template('loan_list.html', items=loans)


# 貸出登録・編集の共通処理
def loan_form(loan=None):
    error = None

    student_id = loan.student_id if loan else None
    equipment_id = loan.equipment_id if loan else None
    quantity = loan.quantity if loan else 1
    loan_date = loan.loan_date.isoformat() if loan else date.today().isoformat()

    if request.method == 'POST':
        student_id = request.form.get('student_id', type=int)
        equipment_id = request.form.get('equipment_id', type=int)
        quantity = request.form.get('quantity', type=int)
        loan_date = request.form.get('loan_date', '')

        try:
            day = date.fromisoformat(loan_date)

            if day > date.today():
                raise ValueError('未来の貸出日は指定できません。')

            if quantity is None or quantity <= 0:
                raise ValueError('貸出数量は1以上を指定してください。')

            with db.atomic('IMMEDIATE'):

                student = Student.get_or_none(
                    Student.student_id == student_id
                )

                equipment = Equipment.get_or_none(
                    Equipment.equipment_id == equipment_id
                )

                if not student or not equipment:
                    raise ValueError('学生と備品を選択してください。')

                if loan and loan.return_date is not None:
                    raise ValueError('返却済みの貸出は編集できません。')

                if loan:
                    old_equipment = loan.equipment
                    old_quantity = loan.quantity

                    if old_equipment.equipment_id == equipment.equipment_id:

                        # 同じ備品の場合は数量の差だけ調整
                        difference = quantity - old_quantity

                        if difference > equipment.available_quantity:
                            raise ValueError('貸出可能な在庫が不足しています。')

                        equipment.available_quantity -= difference
                        equipment.save()

                    else:
                        # 備品を変更する場合
                        if equipment.available_quantity < quantity:
                            raise ValueError('貸出可能な在庫が不足しています。')

                        old_equipment.available_quantity += old_quantity
                        old_equipment.save()

                        equipment.available_quantity -= quantity
                        equipment.save()

                    loan.student = student
                    loan.equipment = equipment
                    loan.quantity = quantity
                    loan.loan_date = day
                    loan.save()

                else:
                    # 新規貸出
                    if equipment.available_quantity < quantity:
                        raise ValueError('貸出可能な在庫が不足しています。')

                    equipment.available_quantity -= quantity
                    equipment.save()

                    Loan.create(
                        student=student,
                        equipment=equipment,
                        quantity=quantity,
                        loan_date=day
                    )

            return redirect(url_for('loan.list_loans'))

        except ValueError as exc:
            error = str(exc)

    return render_template(
        'loan_edit.html' if loan else 'loan_add.html',
        loan=loan,
        students=Student.select(),
        equipments=Equipment.select(),
        student_id=student_id,
        equipment_id=equipment_id,
        quantity=quantity,
        loan_date=loan_date,
        error=error
    )


# 新規貸出
@loan_bp.route('/add', methods=['GET', 'POST'])
def add_loan():
    return loan_form()


# 貸出編集
@loan_bp.route('/edit/<int:loan_id>', methods=['GET', 'POST'])
def edit_loan(loan_id):
    loan = Loan.get_or_none(Loan.loan_id == loan_id)

    if not loan:
        abort(404)

    return loan_form(loan)


# 返却処理
@loan_bp.route('/return/<int:loan_id>', methods=['POST'])
def return_loan(loan_id):

    with db.atomic('IMMEDIATE'):

        loan = Loan.get_or_none(Loan.loan_id == loan_id)

        if not loan:
            abort(404)

        if loan.return_date is None:

            equipment = loan.equipment

            # 貸出数量分の在庫を戻す
            equipment.available_quantity += loan.quantity
            equipment.save()

            loan.return_date = date.today()
            loan.save()

    return redirect(url_for('loan.list_loans'))

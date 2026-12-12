from flask import Blueprint, render_template, request, redirect, url_for
from models import Equipment

# Blueprintの作成
equipment_bp = Blueprint('equipment', __name__, url_prefix='/equipments')


@equipment_bp.route('/')
def list():
    equipments = Equipment.select()
    return render_template('equipment_list.html', title='製品一覧', items=equipments)


@equipment_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        name = request.form['name']
        quantity = request.form['quantity']
        available = request.form['available']
        Equipment.create(
                        equipment_name = name,
                        total_quantity = quantity,
                        available_quantity = available
                        )
        
        return redirect(url_for('equipment.list'))
    
    return render_template('equipment_add.html')


@equipment_bp.route('/edit/<int:equipment_id>', methods=['GET', 'POST'])
def edit(equipment_id):
    equipment = Equipment.get_or_none(Equipment.equipment_id == equipment_id)
    if not equipment:
        return redirect(url_for('equipment.list'))

    if request.method == 'POST':
        equipment.equipment_name = request.form['name']
        equipment.total_quantity = request.form['quantity']
        equipment.available_quantity = request.form['available']
        
        equipment.save()
        return redirect(url_for('equipment.list'))

    return render_template('equipment_edit.html', equipment=equipment)
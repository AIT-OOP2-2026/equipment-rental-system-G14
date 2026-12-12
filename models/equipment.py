from peewee import Model, AutoField, CharField, IntegerField
from .db import db

class Equipment(Model):
    equipment_id = AutoField()
    equipment_name = CharField()
    total_quantity = IntegerField()
    available_quantity = IntegerField()

    class Meta:
        database = db
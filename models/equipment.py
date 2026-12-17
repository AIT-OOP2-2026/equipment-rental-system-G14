
from peewee import Model, CharField, IntegerField
from .db import db


class Equipment(Model):
    equipment_id = IntegerField(primary_key=True)
    equipment_name = CharField(unique=True)
    total_quantity = IntegerField()
    available_quantity = IntegerField()

    class Meta:
        database = db

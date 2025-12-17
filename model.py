from peewee import *

db= SqliteDatabase("weatherrr.db")

class Weather(Model):
    temp=FloatField()
    windspeed=FloatField()
    city=CharField()
    date=DateField()
    humidity=FloatField()
    class Meta:
        database=db
        db_database="Weather"


Weather.create_table()

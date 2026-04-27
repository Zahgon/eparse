"""
excel parser interfaces
"""
import importlib
import re
from abc import abstractmethod
from collections.abc import Iterable, Mapping
from datetime import datetime
from pprint import PrettyPrinter
from typing import Dict, Optional
from uuid import uuid4
import pandas as pd
from peewee import AutoField, CharField, DatabaseProxy, DateTimeField, IntegerField, Model, PostgresqlDatabase, SqliteDatabase, fn
from .core import html_to_serialized_data
DATABASE = DatabaseProxy()

class ExcelParse(Model):
    """
    excel parse model
    """
    id = AutoField()
    row = IntegerField()
    column = IntegerField()
    value = CharField()
    type = CharField()
    c_header = CharField(index=True)
    r_header = CharField(index=True)
    excel_RC = CharField(index=True)
    name = CharField(index=True)
    sheet = CharField(index=True)
    f_name = CharField(index=True)
    timestamp = DateTimeField(default=datetime.utcnow)

    @classmethod
    def get_queryset(cls, *args, **kwargs):
        pass

    @classmethod
    def get_column(cls, column, *args, **kwargs):
        pass

    class Meta:
        database = DATABASE
        indexes = ((('f_name', 'sheet', 'name'), False),)

class BaseInterface:
    """
    base interface class
    """
    endpoint = ''
    user = ''
    password = ''
    host = ''
    port = 0
    name = ''
    Database = None
    Model = None

    def __init__(self, uri: str, Model: Optional[Model]=None):
        pass

    @abstractmethod
    def input(self):
        pass

    @abstractmethod
    def output(self, data: pd.DataFrame, obj: Dict) -> pd.DataFrame:
        pass

    @abstractmethod
    def migrate(self, migration: str):
        pass

    @classmethod
    def parse_uri(self, uri: str) -> Dict:
        pass

class NullInterface(BaseInterface):
    """
    null interface
    """

    def input(self):
        pass

    def output(self, *args, **kwargs):
        pass

    def migrate(self, *args, **kwargs):
        pass

class StdoutInterface(BaseInterface):
    """
    stdout interface
    """

    def input(self):
        pass

    def output(self, data, *args, **kwargs):
        pass

    def migrate(self, *args, **kwargs):
        pass

class BaseDatabaseInterface(BaseInterface):
    """
    base database interface
    """

    @abstractmethod
    def initialize(self, *args, **kwargs):
        pass

    def input(self, method, **kwargs):
        pass

    def output(self, data, *args, **kwargs):
        pass

    def migrate(self, migration):
        pass

class Sqlite3Interface(BaseDatabaseInterface):
    """
    sqlite3 interface
    """

    def __init__(self, *args, **kwargs):
        pass

    def initialize(self, db):
        pass

class PostgresInterface(BaseDatabaseInterface):
    """
    postgres interface
    """

    def initialize(self, db):
        pass

class HtmlInterface(Sqlite3Interface):
    """
    html data interface using sqlite3
    """

    def __init__(self, *args, html: Optional[str]=None, **kwargs):
        pass

def i_factory(uri, Model=None, **kwargs):
    pass

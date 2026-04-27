"""
excel parser cli module
"""
import sys
from collections.abc import Iterable
from pathlib import Path
from pprint import PrettyPrinter
import click
import pandas as pd
from .core import df_find_tables, df_normalize_data, df_serialize_table, get_df_from_file
from .interfaces import ExcelParse, i_factory

def handle(e, exceptions=None, msg=None, debug=False, exit=True):
    pass

@click.group()
@click.pass_context
@click.option('--input', '-i', type=str, default='null:///', help='input source')
@click.option('--output', '-o', type=str, default='null:///', help='output destination')
@click.option('--file', '-f', type=str, multiple=True, help='file(s) or dir(s) to target')
@click.option('--debug', '-d', is_flag=True, default=False, help='use debug mode')
@click.option('--loose', '-l', is_flag=True, default=True, help='find tables loosely')
@click.option('--recursive', '-r', is_flag=True, default=False, help='find files recursively')
@click.option('--truncate', '-t', is_flag=True, default=True, help='truncate dataframe output')
@click.option('--verbose', '-v', count=True, help='increase output verbosity')
def main(ctx, input, output, file, debug, loose, recursive, truncate, verbose):
    pass

@main.command()
@click.pass_context
@click.option('--number', '-n', type=int, default=None, help='stop after n excel files')
@click.option('--sheet', '-s', type=str, default=None, help='name of sheet to scan for')
@click.option('--tables', '-t', is_flag=True, default=False, help='count tables in scanned sheets')
def scan(ctx, number, sheet, tables):
    pass

@main.command()
@click.pass_context
@click.option('--sheet', '-s', type=str, multiple=True, help='name of sheet(s) to parse')
@click.option('--serialize', '-z', is_flag=True, default=False, help='serialize table output')
@click.option('--table', '-t', type=str, default=None, help='name of table to parse')
@click.option('--nacount', type=int, default=0, help='allow for this many NA values when spanning rows and columns')
@click.option('--exclude-nested', is_flag=True, default=False, help='exclude nested tables from output (only top-level tables)')
def parse(ctx, sheet, serialize, table, nacount, exclude_nested):
    pass

@main.command()
@click.pass_context
@click.option('--filter', '-f', type=str, nargs=2, multiple=True, help='django-style filter(s) to apply to base queryset')
@click.option('--method', '-m', type=str, default='get_queryset', help='method to call on eparse model')
@click.option('--serialize', '-z', is_flag=True, default=False, help='serialize query output')
def query(ctx, filter, method, serialize):
    pass

@main.command()
@click.pass_context
@click.option('--migration', '-m', required=True, type=str, multiple=True, help='database migration(s) to apply')
def migrate(ctx, migration):
    pass

def entry_point():
    pass
if __name__ == '__main__':
    entry_point()

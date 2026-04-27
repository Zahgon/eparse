"""
excel parser core module
"""
from io import StringIO
from typing import Any, Dict, Iterable, List, Optional, Tuple
import pandas as pd
from openpyxl.utils.cell import get_column_letter
TableRef = Tuple[int, int, str, str]

def df_find_tables(df: pd.DataFrame, loose: bool=False) -> List[TableRef]:
    pass

def _get_table_bounds(df: pd.DataFrame, r: int, c: int) -> Tuple[int, int, int, int]:
    pass

def _is_inside_bounds(candidate: TableRef, bounds: Tuple[int, int, int, int]) -> bool:
    pass

def _filter_nested_tables(candidates: List[TableRef], df: pd.DataFrame) -> List[TableRef]:
    pass

def _is_rowspan(df: pd.DataFrame, r: int, c: int) -> bool:
    pass

def _has_empty_corner(df: pd.DataFrame, r: int, c: int) -> bool:
    pass

def df_parse_table(df: pd.DataFrame, r: int, c: int, na_tolerance_r: int=1, na_tolerance_c: int=1, na_strip: bool=True) -> pd.DataFrame:
    pass

def df_normalize_data(data: Dict) -> Dict:
    pass

def df_serialize_table(df: pd.DataFrame, **other_data) -> List[Dict]:
    pass

def get_df_from_file(io: Any, loose: bool=True, sheet: Iterable=[], table: str=None, na_tolerance_r: int=1, na_tolerance_c: int=1, na_strip: bool=True, exclude_nested: bool=False):
    pass

def get_table_digest(serialized_table: List[Dict], table_name: str, filename: Optional[str]=None, sheet: Optional[str]=None) -> str:
    pass

def html_to_df(html: str) -> pd.DataFrame:
    pass

def html_to_serialized_data(html: str, **other_data) -> List[Dict]:
    pass

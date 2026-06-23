import pandas as pd
from typing import Optional


class DataManager:
    """Управление загрузкой и хранением данных"""
    
    def __init__(self):
        self.df: Optional[pd.DataFrame] = None
        self.file_path: Optional[str] = None
    
    def load_file(self, path: str) -> pd.DataFrame:
        """Загружает файл данных"""
        
        if path.endswith(".csv"):
            self.df = pd.read_csv(path)
        elif path.endswith(".xlsx"):
            self.df = pd.read_excel(path)
        else:
            raise ValueError("Unsupported file format. Use CSV or XLSX.")
        
        # Удаляем дублирующиеся колонки
        self.df = self.df.loc[:, ~self.df.columns.duplicated()]
        self.file_path = path
        
        return self.df
    
    def get_columns(self) -> list:
        """Возвращает список колонок"""
        if self.df is None:
            return []
        return list(self.df.columns)
    
    def get_data(self) -> Optional[pd.DataFrame]:
        """Возвращает данные"""
        return self.df
    
    def get_row_count(self) -> int:
        """Возвращает количество строк"""
        if self.df is None:
            return 0
        return len(self.df)
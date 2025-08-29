import os
import pandas as pd

class Data:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self):
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Файл '{self.file_path}' не найден.")

        try:
            return pd.read_csv(self.file_path)
        except pd.errors.EmptyDataError:
            raise ValueError("Файл пуст.")
        except Exception as e:
            raise IOError(f"Ошибка загрузки файла: {e}")

    def data_types(self, df: pd.DataFrame):
        for col in df.columns:
            if pd.api.types.is_numeric_dtype(df[col]):
                if not pd.api.types.is_numeric_dtype(df[col]):
                    raise TypeError(f"Столбец '{col}' должен быть числовым.")
            else:
                if not pd.api.types.is_string_dtype(df[col]):
                    raise TypeError(f"Столбец '{col}' должен быть строковым.")

    def processing(self):
        try:
            df = self.load()
            self.data_types(df)
            print("Чтение и проверка завершены успешно.")
        except Exception as e:
            print(f"Ошибка: {e}")

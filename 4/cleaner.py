import pandas as pd

class Data_cleaner:
    def __init__(self, csv_path):
        self.data = pd.read_csv(csv_path)
        self.csv_path = csv_path
        print(f"Загружен файл: {csv_path}")
        print(f"Строк: {len(self.data)}, колонок: {len(self.data.columns)}")
    
    def __invert__(self):
        initial_count = len(self.data)
        self.data = self.data.drop_duplicates()
        removed_count = initial_count - len(self.data)
        
        filename = "cleaned_data.csv"
        self.data.to_csv(filename, index=False)
        
        print(f"Удалено дубликатов: {removed_count}")
        print(f"Сохранено: {filename}")
        
        return filename, removed_count
    
    def split_by_operation(self, operation_column="Тип операции", input_file=None):
        if input_file:
            self.data = pd.read_csv(input_file)
            print(f"Загружен файл: {input_file}")
        
        if operation_column not in self.data.columns:
            print(f"Колонка '{operation_column}' не найдена")
            return {}
        
        operation_types = self.data[operation_column].unique()
        saved_files = {}
        
        for operation in operation_types:
            filtered_data = self.data[self.data[operation_column] == operation]
            safe_name = str(operation).lower().replace(' ', '_').replace('/', '_')
            filename = f"{safe_name}_data.csv"
            
            filtered_data.to_csv(filename, index=False)
            saved_files[operation] = filename
            
            print(f"Сохранен: {filename} ({len(filtered_data)} строк)")
        
        return saved_files
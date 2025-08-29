from cleaner import Data_cleaner

def main():
    csv_file = "var2.csv"
    
    data = Data_cleaner(csv_file)
    
    print("\nУдаление дубликатов:")
    cleaned_file, removed_count = ~data
    
    print("\nРазделение по типам операций:")
    files = data.split_by_operation(input_file=cleaned_file)
    
    print(f"\nРезультат:")
    print(f"Удалено дубликатов: {removed_count}")
    for operation, filename in files.items():
        print(f"{operation} -> {filename}")

if __name__ == "__main__":
    main()
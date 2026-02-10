from datetime import datetime

def get_employees():
    print(f"👥 Сотрудники: {datetime.now().strftime('%H:%M:%S')}")
    print("Иванов, Петров, Сидорова")
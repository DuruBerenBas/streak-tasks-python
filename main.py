import json
from datetime import date

DATA_FILE = "data.json"
LOGO = """
  ____  _                      _     _____           _        
 / ___|| |_ _ __ ___  __ _ | | __|_   _|_ _  ___| | _____ 
 \___ \| __| '__/ _ \/ _` |/ / / / | | / _` / __| |/ / __|
  ___) | |_| | |  __/ (_| |   <    | || (_| \__ \   <\__ \\
 |____/ \__|_|  \___|\__,_|_|\_\   |_| \__,_|___/_|\_\___/

"""

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_task(data):
    name = input("Görev adı: ")
    new_task = {
        "name": name,
        "streak": 0,
        "completed_today": False
    }
    data["tasks"].append(new_task)
    save_data(data)
    print(f"✔ '{name}' görevi eklendi.")

def list_tasks(data):
    if not data["tasks"]:
        print("Henüz hiç görev eklenmemiş.")
        return
    print("\n--- Görevler ---")
    for i, task in enumerate(data["tasks"], start=1):
        status = "✓" if task["completed_today"] else "✗"
        print(f"{i}) {task['name']} - Streak: {task['streak']} - Bugün: {status}")
    print()

def complete_task(data):
    list_tasks(data)
    if not data["tasks"]:
        return
    try:
        choice = int(input("Tamamlamak istediğin görevin numarası: "))
        task = data["tasks"][choice - 1]
        if task["completed_today"]:
            print("Bu görev bugün zaten tamamlandı!")
            return
        task["streak"] += 1
        task["completed_today"] = True
        save_data(data)
        print(f"✔ '{task['name']}' görevi tamamlandı! Yeni streak: {task['streak']}")
    except:
        print("Geçersiz seçim.")

# --- EKSİK OLAN FONKSİYON BURASIYDI ---
def delete_task(data):
    list_tasks(data)
    if not data["tasks"]:
        return
    try:
        choice = int(input("Silmek istediğin görevin numarası: "))
        removed_task = data["tasks"].pop(choice - 1)
        save_data(data)
        print(f"🗑️ '{removed_task['name']}' görevi silindi.")
    except:
        print("Geçersiz seçim.")

def check_date_reset(data):
    today = str(date.today())
    if data["last_date"] != today:
        for task in data["tasks"]:
            task["completed_today"] = False
        data["last_date"] = today
        save_data(data)

def main():
    data = load_data()
    check_date_reset(data)
    print(LOGO)

    while True:
        print("\n--- StreakTasks ---")
        print("1) Görev ekle")
        print("2) Görevleri listele")
        print("3) Görev tamamla")
        print("4) Görev sil")
        print("5) Çıkış")

        choice = input("Seçim: ")

        if choice == "1":
            add_task(data)
        elif choice == "2":
            list_tasks(data)
        elif choice == "3":
            complete_task(data)
        elif choice == "4":
            delete_task(data) # Artık yukarıda tanımlı olduğu için hata vermez
        elif choice == "5":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()



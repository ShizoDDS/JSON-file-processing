import json
from collections import Counter



JSON_FILE = 'actions.json'
JSON_FILE_CLEANNED = 'stats.json'
TXT_FILE = 'report.txt'




def main():
    result = read_json()
    if result:
        total_actions, most_popular, user_actions = result
        write_report(total_actions, most_popular, user_actions)
        write_json(total_actions, most_popular, user_actions)




def read_json():
    '''Чтение JSON файла и основная работа'''
    
    seen_rows = set()  # Индивудальные записи
    actions = []  # Действия
    user_actions = {}  

    total_actions = 0
    popular = None


    try:
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            users = json.load(file)
    except FileNotFoundError:
        print(f"Error: The file '{JSON_FILE}' was not found.")
        return None
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{JSON_FILE}'.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None


    for user in users:
        user_tuple = tuple(sorted(user.items()))

        if user_tuple in seen_rows:  # Убираем дубликаты.
                continue
        seen_rows.add(user_tuple)
        

        action = user.get('action')
        if action:
            actions.append(action)

        user_id = user.get('user_id')
        if user_id is not None:
            user_actions[user_id] = user_actions.get(user_id, 0) + 1

            
    if actions: 
        total_actions = len(actions)  # Считчик действий.
        popular = Counter(actions).most_common(1)[0]  # Элемент популярного действия.
        

    return total_actions, popular, user_actions




def write_report(total_actions, popular, user_actions):
    '''Запись TXT файла'''
    
    try:
        with open(TXT_FILE, 'w', encoding='utf-8') as file:
            file.write(f'Всего действий: {total_actions}\n')
            popular_action = popular[0] if popular else 'нет данных'
            file.write(f'Самое популярное действие: {popular_action}\n')
            file.write('\n')
            file.write('Действия по пользователям:\n')
            for id, count in user_actions.items():
                file.write(f'{id} - {count}\n')
    except FileNotFoundError:
        print(f"Error: The file '{JSON_FILE}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{JSON_FILE}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")




def write_json(total_actions, popular, user_actions):
    '''Запись в JSON Файл'''

    data = {
        "total_actions": total_actions,
        "most_popular_action": popular[0] if popular else None,
        "users": user_actions
    }


    try:
        with open(JSON_FILE_CLEANNED, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except FileNotFoundError:
        print(f"Error: The file '{JSON_FILE}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{JSON_FILE}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")




if __name__ == "__main__":
    main()
import config

class Item:
    def __init__(self, item_id, name):
        self.id = item_id
        self.name = name
        self.is_bought = False

class Task:
    def __init__(self, task_id, title, item_id=None):
        self.id = task_id
        self.title = title
        self.item_id = item_id
        self.is_done = False



def get_db_info():
    return f"Ulandi {config.DB_NAME} (User: {config.DB_USER})"
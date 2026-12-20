from botc_data.consts import *

def getObjectById(role_id, data):
    if not isinstance(data, list):
        return None
    
    for obj in data:
        if isinstance(obj, dict) and obj.get("id") == role_id:
            return obj

    return None

def getObjectByKeyValue(find, value, data):
    for item in data:
        if item[find] == value:
            return {key: item.get(key) for key in ALLOWED_KEYS if key in item}
    return None



def get_night_order_from_list(role, night_order_data):
    """
    Определяет порядок пробуждения для роли.
    Если роль присутствует в списке firstNight или otherNight (или otherNights),
    возвращает словарь с найденными значениями.
    """
    result = {}
    first_night = night_order_data.get("firstNight", [])
    if role in first_night:
        result["firstNight"] = first_night.index(role)
    # Проверяем оба варианта для других ночей
    other_night_arr = night_order_data.get("otherNights") or night_order_data.get("otherNight") or []
    if isinstance(other_night_arr, list) and role in other_night_arr:
        result["otherNight"] = other_night_arr.index(role)
    return result
import json
import math
from rag import ask, rag_answer

def watch_time(a, b):
    total = round(a + b, 2)
    hours = round(total / 60, 2)
    return f"Общая длительность просмотра: {total} мин. ({hours} ч.)"

def run_agent(client, question):
    rules = ('Выбери инструмент. Если явно просят '
             'посчитать общую длительность просмотра двух фильмов и даны оба числа в минутах, '
             'верни {"tool":"watch_time","a":169,"b":138} '
             'с числами пользователя. Иначе {"tool":"search"}. '
             'Только JSON без Markdown.')
    call = json.loads(ask(client, rules, question))
    if not isinstance(call, dict):
        raise ValueError("Ожидался объект JSON")
    if call.get("tool") == "search":
        answer, sources = rag_answer(client, question)
        return "search", answer, sources
    if call.get("tool") == "watch_time":
        a, b = call.get("a"), call.get("b")
        if any(type(x) not in (int,float) or not math.isfinite(x)
               or not 0 <= x <= 1e9 for x in (a,b)):
            raise ValueError("Некорректные числа")
        return "watch_time", str(watch_time(a,b)), []
    raise ValueError("Неизвестный инструмент")
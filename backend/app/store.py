def get_store():
    return {"visits": [
        {"id": 1, "customer": "Northwind Cafe", "address": "12 Market Street", "priority": 2, "status": "scheduled"},
        {"id": 2, "customer": "Elm Workshop", "address": "8 River Road", "priority": 1, "status": "completed"},
    ]}

visits = get_store()

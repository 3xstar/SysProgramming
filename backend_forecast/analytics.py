def calculate_general_stats(records: list) -> dict:
    if not records:
        return {"message": "Нет данных для анализа"}

    temps = []
    for record in records:
        temps.append(record["temperature"])

    mid_temp = round(sum(temps)/len(temps), 1)
    
    most_warm = max(records, key=lambda x: x["temperature"])

    most_cold = min(records, key=lambda x: x["temperature"])

    most_windy = max(records, key=lambda x: x["wind_speed"])

    city_counts: dict[str, int] = {}
    for record in records:
        city = record["city"]

        if city in city_counts:
            city_counts[city] += 1
        else:
            city_counts[city] = 1

    most_checked_city = max(city_counts, key=lambda city: city_counts[city])

    return {
        "total_records": len(records),
        "avg_temperature": mid_temp,
        "hottest": {"city": most_warm["city"], "temperature": most_warm["temperature"]},
        "coldest": {"city": most_cold["city"], "temperature": most_cold["temperature"]},
        "windiest": {"city": most_windy["city"], "wind_speed": most_windy["wind_speed"]},
        "most_checked_city": most_checked_city

    }


def get_city_summary(records: list, city: str) -> dict:
    filtered_records = []
    for record in records:
        if record["city"].lower() == city.lower():
            filtered_records.append(record)

    if not filtered_records:
        return {"message": f"Нет данных по городу {city}"}

    temps = []
    for record in filtered_records:
        temps.append(record["temperature"])

    mid_temp = round(sum(temps)/len(temps), 1)

    min_temp = min(temps)

    max_temp = max(temps)

    advice = ""
    if mid_temp < 0:
        advice = "Одевайтесь тепло, на улице мороз!"
    elif mid_temp <= 15:
        advice = "Прохладно, лучше взять куртку."
    else:
        advice = "Тепло, можно идти налегке."

    return {
        "total_filtered_records": len(filtered_records),
        "avg_temperature": mid_temp,
        "min_temperature": min_temp,
        "max_temperature": max_temp,
        "advice": advice
    }

def get_windy_records(records, min_speed):
    filtered_records = []

    for record in records:
        if record["wind_speed"] > min_speed:
            filtered_records.append(record)

    return filtered_records

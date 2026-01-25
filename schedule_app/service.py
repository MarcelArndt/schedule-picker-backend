from schedule_app.models import Holiday
from django.utils.timezone import now as timezone_now
from datetime import datetime
import requests

def is_date_in_weekend(date):
    if date.weekday() >= 5:
        return True

def is_date_in_holiday(date):
    date_is_in_holiday = Holiday.objects.filter(start__lte=date, end__gte=date).exists()
    return date_is_in_holiday

def ensure_holidays_exist(year: int):
    holidays_exist = Holiday.objects.filter(start__year=year).exists()
    return holidays_exist

def ensure_holidays_data():
    now = timezone_now()
    current_year = ensure_holidays_exist(now.year)
    next_year = ensure_holidays_exist(now.year + 1)
    last_year = ensure_holidays_exist(now.year - 1)
    if not current_year or not next_year:
        year = now.year if not current_year else now.year + 1
        response = pull_holidays_from_API(year)
        save_response_in_database(response)
        print('Offizielle Feiertage wurden aktualisiert!')
    if last_year:
         delete_old_data(now.year - 1)
         print('Alte Feiertage wurden gelöscht!')

def pull_holidays_from_API(year: int, land = 'NW'):
    response = requests.get(f'https://feiertage-api.de/api/?jahr={year}&nur_land={land}')
    response.raise_for_status()
    print(response)
    return response.json()

def save_response_in_database(response):
        for name, data in response.items():
            date_str = data.get("datum")
            date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
            Holiday.objects.update_or_create(start=date_obj, end=date_obj, defaults={"name": name})

def delete_old_data(year):
    Holiday.objects.filter(start__year__lte=year).delete()
from schedule_app.models import OfficialHoliday
from django.utils.timezone import now as timezone_now
from datetime import datetime
import requests

def ensure_holidays_exist(year: int):
    holidays_exist = OfficialHoliday.objects.filter(date__year=year).exists()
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
            OfficialHoliday.objects.update_or_create(date=date_obj, defaults={"name": name})

def delete_old_data(year):
    OfficialHoliday.objects.filter(date__year__lte=year).delete()
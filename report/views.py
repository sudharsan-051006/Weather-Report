import requests
from datetime import datetime, time
from django.shortcuts import render
from .models import DailyWeather
from django.conf import settings

def weather_report(request):
    city = request.GET.get('city')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    data = []

    if city and start_date and end_date:
        API_KEY = settings.VISUAL_CROSSING_API_KEY
        url = (
            f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/"
            f"timeline/{city}/{start_date}/{end_date}?unitGroup=metric&key={API_KEY}&contentType=json"
        )
        response = requests.get(url)

        if response.status_code == 200:
            result = response.json()
            DailyWeather.objects.all().delete()  # Optional: clear old records

            for day in result['days']:
                try:
                    record = DailyWeather.objects.create(
                        datetime=datetime.strptime(day.get('datetime', ''), "%Y-%m-%d"),
                        name=result.get('resolvedAddress', city),
                        tempmax=day.get('tempmax', 0),
                        tempmin=day.get('tempmin', 0),
                        temp=day.get('temp', 0),
                        humidity=day.get('humidity', 0),
                        dew=day.get('dew', 0),
                        preciptype=','.join(day.get('preciptype', [])) if isinstance(day.get('preciptype'), list) else day.get('preciptype', ''),
                        conditions=day.get('conditions', ''),
                        sunrise=datetime.strptime(day.get('sunrise', '00:00:00'), "%H:%M:%S").time(),
                        sunset=datetime.strptime(day.get('sunset', '00:00:00'), "%H:%M:%S").time()
                    )
                    data.append(record)
                except Exception as e:
                    print(f"Error creating weather record: {e}")
        else:
            print("Weather API request failed:", response.status_code)

    return render(request, 'report/weather_report.html', {'data': data})

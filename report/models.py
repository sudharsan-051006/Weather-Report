from django.db import models

class DailyWeather(models.Model):
    datetime = models.DateTimeField(primary_key=True)  # Use proper datetime type
    name = models.CharField(max_length=255)  # Location or place name
    tempmax = models.FloatField()  # Maximum temperature
    tempmin = models.FloatField()  # Minimum temperature
    temp = models.FloatField()  # Average or current temperature
    humidity = models.FloatField()  # Humidity percentage
    dew = models.FloatField()  # Dew point as a float
    preciptype = models.CharField(max_length=50, null=True, blank=True)  # Optional precipitation type
    conditions = models.CharField(max_length=100)  # Weather condition description
    sunrise = models.TimeField()  # Sunrise time
    sunset = models.TimeField()  # Sunset time

    class Meta:
        db_table = 'daily_weather'
        ordering = ['-datetime']  # Order by newest first

    def __str__(self):
        return f"{self.datetime.strftime('%Y-%m-%d %H:%M:%S')} - {self.name} - {self.temp}°C"

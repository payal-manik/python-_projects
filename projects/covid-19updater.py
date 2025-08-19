import requests
from win10toast import ToastNotifier
import time

def update():
    r = requests.get('https://disease.sh/v3/covid-19/all')
    data = r.json()

    text = f'Confirmed cases: {data["cases"]}\nDeaths: {data["deaths"]}\nRecovered: {data["recovered"]}'

    toast = ToastNotifier()

    while True:
        toast.show_toast("Covid-19 Updates", text, duration=20)
        time.sleep(60 * 60)  # Wait 1 hour before showing again

update()

import requests
from datetime import datetime
import smtplib
import schedule
import time

def my_code():
    MY_LAT = 53.143291 # Your latitude
    MY_LONG = 23.164089 # Your longitude

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    #Your position is within +5 or -5 degrees of the ISS position.
    def is_iss_near():
        Lat_area = MY_LAT - iss_latitude
        Long_area = MY_LONG - iss_longitude
        if (Lat_area <= 5 and Lat_area >= -5):
            if(Long_area <= 5 and Long_area >= -5):
                return True
            else: return False
        else: return False

    is_here = is_iss_near()

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    time_now = datetime.now()

    #If the ISS is close to my current position
    if is_here:
    # and it is currently dark
        if time_now.hour >= sunset or time_now.hour <= sunrise:
            # sending me an email to tell me to look up.
            my_email = "your_email@gmail.com"
            my_password = "your_password"
            with smtplib.SMTP("smtp.gmail.com") as connection:
                connection.starttls() #make our connection secure
                connection.login(user= my_email, password=my_password)
                connection.sendmail(from_addr=my_email, to_addrs="Your_email@gmail.com", msg=f"Subject:The ISS is above you\n\n The ISS is above u take a look outside")
        else: print("The ISS is not here")
    else: print("The ISS is not here")

# BONUS: run the code every 60 seconds.
schedule.every(60).seconds.do(my_code)

while True:
    schedule.run_pending()
    time.sleep(1)

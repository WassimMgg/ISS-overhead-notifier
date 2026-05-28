# 🚀 ISS Overhead Notifier

A Python automation script that tracks the **International Space Station (ISS)** in real time and sends you an **email alert** when the ISS is passing over your location at night — so you can go outside and spot it with the naked eye!

---

## 📋 How It Works

1. Every 60 seconds the script fetches the current ISS position from a live API
2. It checks if the ISS is within **±5 degrees** of your latitude and longitude
3. It checks if it is currently **dark** at your location (after sunset or before sunrise)
4. If both conditions are met — it **sends you an email** telling you to look up!

---

## 🛠️ Technologies Used

- **Python 3**
- `requests` — for API calls
- `smtplib` — for sending emails
- `schedule` — for running the script every 60 seconds
- `datetime` — for checking current time

---

## 🌐 APIs Used

| API | Purpose |
|---|---|
| [Open Notify](http://api.open-notify.org/iss-now.json) | Get real-time ISS position |
| [Sunrise Sunset](https://api.sunrise-sunset.org/json) | Get sunrise/sunset times for your location |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/iss-overhead-notifier.git
cd iss-overhead-notifier
```

### 2. Install dependencies
```bash
pip install requests schedule
```

### 3. Set up environment variables
Never hardcode your credentials! Set your Gmail app password as an environment variable:

```bash
# Windows
set EMAIL_PASSWORD=your_app_password_here

# macOS/Linux
export EMAIL_PASSWORD=your_app_password_here
```

> 💡 You need to generate a **Gmail App Password** — not your regular Gmail password.
> Go to: Google Account → Security → 2-Step Verification → App Passwords

### 4. Update your coordinates
In `main.py`, update these values to your location:
```python
MY_LAT = 53.143291   # your latitude
MY_LONG = 23.164089  # your longitude
```

### 5. Run the script
```bash
python main.py
```

---

## 📁 Project Structure

```
iss-overhead-notifier/
│
├── main.py        # Main script
└── README.md      # Documentation
```

---

## 💡 Example Email

> **Subject:** The ISS is above you
>
> The ISS is above you, take a look outside!

---

## 📌 Notes

- The script runs **indefinitely** every 60 seconds — keep your terminal open
- Make sure **2-Step Verification** is enabled on your Gmail account for App Passwords to work
- The ISS is only visible to the naked eye when it is **dark** at your location

---

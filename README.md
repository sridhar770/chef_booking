# 👨‍🍳 ChefBook — Personal Chef Booking Platform

A full Django web app to browse, filter, and book personal chefs.
Includes authentication, chef approval system, and booking management.

---

## 📁 Project Structure

```
chef_booking/
├── manage.py
├── requirements.txt
├── chef_booking/          ← Django config
│   ├── settings.py
│   └── urls.py
├── accounts/              ← Register, Login, Logout, Profile
│   ├── models.py          ← Profile model
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── chefs/                 ← Chef listings, detail, become chef
│   ├── models.py          ← Cuisine, Chef models
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── bookings/              ← Book chef, my bookings, cancel
│   ├── models.py          ← Booking model
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── templates/
│   ├── base.html
│   ├── accounts/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── logout.html
│   │   └── profile.html
│   ├── chefs/
│   │   ├── home.html
│   │   ├── chef_detail.html
│   │   └── become_chef.html
│   └── bookings/
│       ├── book_chef.html
│       └── my_bookings.html
├── static/
└── media/
```

---

## 🚀 Setup Commands (Run in order)

```cmd
cd chef_booking
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open → http://127.0.0.1:8000

---

## 👨‍💼 Admin Panel

Go to → http://127.0.0.1:8000/admin/

From admin you can:
- Add Cuisines (Indian, Chinese, Italian etc.)
- Approve / Reject chef applications
- View all bookings

---

## 🔗 URL Routes

| URL               | Page                        |
|-------------------|-----------------------------|
| `/`               | Home — Browse chefs         |
| `/register/`      | Register                    |
| `/login/`         | Login                       |
| `/logout/`        | Logout                      |
| `/profile/`       | My Profile                  |
| `/chef/<id>/`     | Chef detail page            |
| `/become-chef/`   | Apply to be a chef          |
| `/edit-chef/`     | Edit chef profile           |
| `/book/<id>/`     | Book a chef                 |
| `/my-bookings/`   | My booking history          |
| `/cancel/<id>/`   | Cancel a booking            |
| `/admin/`         | Django admin panel          |

---

## ✨ Features

- ✅ Register / Login / Logout
- ✅ Browse chefs with search & cuisine filter
- ✅ Price filter
- ✅ Chef detail page with profile
- ✅ Become a Chef form (with approval system)
- ✅ Admin can approve / reject chefs
- ✅ Book a chef (date, time, guests, special request)
- ✅ My Bookings page with cancel option
- ✅ Profile page with chef status
- ✅ Photo upload for chefs and users
- ✅ Responsive design

---

## 📋 Step-by-Step After Running Server

1. Go to `/admin/` → Add some **Cuisines** (Indian 🍛, Chinese 🥢, Italian 🍝 etc.)
2. Go to `/register/` → Create a user account
3. Go to `/become-chef/` → Submit chef profile
4. Go to `/admin/` → Approve the chef
5. Go to `/` → Chef now appears on homepage
6. Click **Book Now** → Fill booking form
7. Go to `/my-bookings/` → See your booking

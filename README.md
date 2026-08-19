# ✈️ TravelMate

> Plan your trip. Pack smart. Travel better.

TravelMate is a personal travel planning and trip management application built with **Python** and **Streamlit**.

It helps travelers organize trips, itineraries, places, packing lists, expenses, documents, and notes in one place.

## 🚀 Features

- 🏠 **Dashboard**
  - View all trips
  - Upcoming, active and completed trip counts
  - Search trips
  - View trip notes
  - Packing progress
  - Expense summary

- ➕ **Create Trip**
  - Trip name
  - Destination
  - Start and end dates
  - Number of travelers
  - Trip type
  - Trip notes

- 📅 **Itinerary**
  - Add daily activities
  - Select date and time
  - Add places and activity notes
  - Delete activities

- 📍 **Places & Map**
  - Save travel destinations
  - Categorize places
  - Store latitude and longitude
  - View places on a map

- 🎒 **Packing Checklist**
  - Add packing items
  - Organize items by category
  - Mark items as packed
  - Track packing progress

- 💰 **Budget**
  - Add travel expenses
  - Categorize expenses
  - View total spending
  - Expense breakdown chart

- 📄 **Travel Documents**
  - Upload documents
  - Download documents
  - Delete documents
  - Organize documents by type

- 📝 **Trip Notes**
  - Save important travel notes
  - Display notes directly on the dashboard

- 💾 **SQLite Database**
  - Persistent local storage
  - Automatic database schema migration
  - Existing database can be updated without manually deleting it

## 🛠️ Tech Stack

- Python
- Streamlit
- SQLite
- Pandas

## 📁 Project Structure

```text
TravelMate/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ▶️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/kuruvaakhila27-source/TravelMate.git
```

### 2. Open the project folder

```bash
cd TravelMate
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment on Windows

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 🎯 Purpose

TravelMate was created to provide a simple and organized way to manage important parts of a trip from a single application.

## 👩‍💻 Built With

Built with Python and Streamlit as a practical project combining UI, database management, data visualization, file handling, and interactive travel planning.

## 📌 Future Improvements

- 🌦️ Live weather information
- ✈️ Flight information
- 🏨 Hotel search
- 🤖 Smart travel suggestions
- 📱 Improved mobile experience
- 🌍 Multi-destination trip planning

## ⭐ Support

If you find TravelMate useful, consider giving the repository a star!

---

**Made with ❤️ using Python and Streamlit**
Terminal:
git add README.md
git commit -m "Add TravelMate README"
git push

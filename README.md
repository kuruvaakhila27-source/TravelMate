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
  - Organize by category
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
Run Locally
Clone the repository:
git clone https://github.com/kuruvaakhila27-source/TravelMate.git
Go into the project folder:
cd TravelMate
Create a virtual environment:
python -m venv venv
Activate it on Windows:
venv\Scripts\activate
Install dependencies:
pip install -r requirements.txt
Run the application:
streamlit run app.py
🎯 Purpose
TravelMate was created to provide a simple and organized way to manage important parts of a trip from a single application.
👩‍💻 Built With
Built with Python and Streamlit as a practical full-stack style project combining UI, database management, data visualization, file handling, and interactive travel planning.
📌 Future Improvements
- 🌦️ Live weather information
- ✈️ Flight information
- 🏨 Hotel search
- 🤖 Smart travel suggestions
- 📱 Improved mobile experience
- 🌍 Multi-destination trip planning
⭐ If you find TravelMate useful, consider giving the repository a star!

### Step 3 — Save

`Ctrl + S`

### Step 4 — Terminal

Nee VS Code terminal lo:

```powershell
git add README.md
Then:
git commit -m "Add TravelMate README"
Then:
git push

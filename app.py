import os
import sqlite3
from datetime import date, timedelta

import pandas as pd
import streamlit as st


# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="TravelMate",
    page_icon="✈️",
    layout="wide",
)

DB_FILE = "travelmate.db"
DOCUMENT_FOLDER = "travel_documents"

os.makedirs(DOCUMENT_FOLDER, exist_ok=True)


# =========================================================
# DATABASE
# =========================================================

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_columns(cursor, table_name):
    cursor.execute(f"PRAGMA table_info({table_name})")
    return [row[1] for row in cursor.fetchall()]


def add_column_if_missing(
    cursor,
    table_name,
    column_name,
    definition,
):
    columns = get_columns(cursor, table_name)

    if column_name not in columns:
        cursor.execute(
            f"""
            ALTER TABLE {table_name}
            ADD COLUMN {column_name} {definition}
            """
        )


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    # -----------------------------------------------------
    # TRIPS
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            destination TEXT NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            travelers INTEGER DEFAULT 1,
            trip_type TEXT DEFAULT 'Vacation',
            notes TEXT DEFAULT ''
        )
    """)

    add_column_if_missing(
        cursor, "trips", "name", "TEXT DEFAULT ''"
    )
    add_column_if_missing(
        cursor, "trips", "destination", "TEXT DEFAULT ''"
    )
    add_column_if_missing(
        cursor, "trips", "start_date", "TEXT DEFAULT ''"
    )
    add_column_if_missing(
        cursor, "trips", "end_date", "TEXT DEFAULT ''"
    )
    add_column_if_missing(
        cursor, "trips", "travelers", "INTEGER DEFAULT 1"
    )
    add_column_if_missing(
        cursor, "trips", "trip_type",
        "TEXT DEFAULT 'Vacation'"
    )
    add_column_if_missing(
        cursor, "trips", "notes", "TEXT DEFAULT ''"
    )

    # -----------------------------------------------------
    # ITINERARY
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itinerary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            day_number INTEGER DEFAULT 1,
            activity_date TEXT,
            place TEXT,
            activity TEXT,
            start_time TEXT,
            end_time TEXT,
            notes TEXT DEFAULT ''
        )
    """)

    add_column_if_missing(
        cursor, "itinerary", "trip_id", "INTEGER"
    )
    add_column_if_missing(
        cursor, "itinerary", "day_number",
        "INTEGER DEFAULT 1"
    )
    add_column_if_missing(
        cursor, "itinerary", "activity_date", "TEXT"
    )
    add_column_if_missing(
        cursor, "itinerary", "place", "TEXT"
    )
    add_column_if_missing(
        cursor, "itinerary", "activity", "TEXT"
    )
    add_column_if_missing(
        cursor, "itinerary", "start_time", "TEXT"
    )
    add_column_if_missing(
        cursor, "itinerary", "end_time", "TEXT"
    )
    add_column_if_missing(
        cursor, "itinerary", "notes",
        "TEXT DEFAULT ''"
    )

    # -----------------------------------------------------
    # PLACES
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS places (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            place TEXT,
            category TEXT,
            latitude REAL DEFAULT 0,
            longitude REAL DEFAULT 0,
            notes TEXT DEFAULT ''
        )
    """)

    # IMPORTANT:
    # Fixes old database automatically.

    add_column_if_missing(
        cursor, "places", "trip_id", "INTEGER"
    )
    add_column_if_missing(
        cursor, "places", "place", "TEXT"
    )
    add_column_if_missing(
        cursor, "places", "category", "TEXT"
    )
    add_column_if_missing(
        cursor, "places", "latitude",
        "REAL DEFAULT 0"
    )
    add_column_if_missing(
        cursor, "places", "longitude",
        "REAL DEFAULT 0"
    )
    add_column_if_missing(
        cursor, "places", "notes",
        "TEXT DEFAULT ''"
    )

    # -----------------------------------------------------
    # PACKING
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS packing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            item TEXT,
            category TEXT,
            packed INTEGER DEFAULT 0
        )
    """)

    add_column_if_missing(
        cursor, "packing", "trip_id", "INTEGER"
    )
    add_column_if_missing(
        cursor, "packing", "item", "TEXT"
    )
    add_column_if_missing(
        cursor, "packing", "category", "TEXT"
    )
    add_column_if_missing(
        cursor, "packing", "packed",
        "INTEGER DEFAULT 0"
    )

    # -----------------------------------------------------
    # BUDGET
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budget (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            category TEXT,
            item TEXT,
            amount REAL DEFAULT 0
        )
    """)

    add_column_if_missing(
        cursor, "budget", "trip_id", "INTEGER"
    )
    add_column_if_missing(
        cursor, "budget", "category", "TEXT"
    )
    add_column_if_missing(
        cursor, "budget", "item", "TEXT"
    )
    add_column_if_missing(
        cursor, "budget", "amount",
        "REAL DEFAULT 0"
    )

    # -----------------------------------------------------
    # DOCUMENTS
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            document_name TEXT,
            document_type TEXT,
            file_path TEXT
        )
    """)

    add_column_if_missing(
        cursor, "documents", "trip_id", "INTEGER"
    )
    add_column_if_missing(
        cursor, "documents", "document_name", "TEXT"
    )
    add_column_if_missing(
        cursor, "documents", "document_type", "TEXT"
    )
    add_column_if_missing(
        cursor, "documents", "file_path", "TEXT"
    )

    conn.commit()
    conn.close()


init_database()


# =========================================================
# HELPERS
# =========================================================

def get_trips():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            destination,
            start_date,
            end_date,
            travelers,
            trip_type,
            notes
        FROM trips
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows


def get_trip(trip_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            destination,
            start_date,
            end_date,
            travelers,
            trip_type,
            notes
        FROM trips
        WHERE id = ?
    """, (trip_id,))

    row = cursor.fetchone()
    conn.close()

    return row


def parse_date(value):
    try:
        return date.fromisoformat(value)
    except Exception:
        return date.today()


def get_duration(trip):
    start = parse_date(trip[3])
    end = parse_date(trip[4])

    return max((end - start).days + 1, 1)


def get_stats(trip_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM places WHERE trip_id = ?",
        (trip_id,)
    )
    places = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM itinerary WHERE trip_id = ?",
        (trip_id,)
    )
    activities = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM packing WHERE trip_id = ?",
        (trip_id,)
    )
    total_packing = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM packing
        WHERE trip_id = ?
        AND packed = 1
    """, (trip_id,))

    packed = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM budget
        WHERE trip_id = ?
    """, (trip_id,))

    expenses = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM documents WHERE trip_id = ?",
        (trip_id,)
    )
    documents = cursor.fetchone()[0]

    conn.close()

    progress = (
        packed / total_packing
        if total_packing
        else 0
    )

    return {
        "places": places,
        "activities": activities,
        "packing": progress,
        "expenses": expenses,
        "documents": documents,
    }


def delete_trip(trip_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Remove document files
    cursor.execute("""
        SELECT file_path
        FROM documents
        WHERE trip_id = ?
    """, (trip_id,))

    files = cursor.fetchall()

    for row in files:
        try:
            if row[0] and os.path.exists(row[0]):
                os.remove(row[0])
        except Exception:
            pass

    for table in [
        "itinerary",
        "places",
        "packing",
        "budget",
        "documents",
    ]:
        cursor.execute(
            f"DELETE FROM {table} WHERE trip_id = ?",
            (trip_id,)
        )

    cursor.execute(
        "DELETE FROM trips WHERE id = ?",
        (trip_id,)
    )

    conn.commit()
    conn.close()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("✈️ TravelMate")
st.sidebar.caption(
    "Plan your trip. Pack smart. Travel better."
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Menu",
    [
        "🏠 Dashboard",
        "➕ Create Trip",
        "📅 Itinerary",
        "📍 Places",
        "🎒 Packing",
        "💰 Budget",
        "📄 Documents",
        "📝 Notes",
    ],
)

st.sidebar.divider()
st.sidebar.caption("TravelMate • Personal Trip Planner")


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.title("✈️ TravelMate")
    st.subheader("Plan your trip. Pack smart. Travel better.")

    trips = get_trips()
    today = date.today()

    upcoming = 0
    active = 0
    completed = 0

    for trip in trips:

        start = parse_date(trip[3])
        end = parse_date(trip[4])

        if start > today:
            upcoming += 1

        elif start <= today <= end:
            active += 1

        else:
            completed += 1

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Total Trips", len(trips))

    with c2:
        st.metric("Upcoming", upcoming)

    with c3:
        st.metric("Active", active)

    with c4:
        st.metric("Completed", completed)

    st.divider()

    st.subheader("🗺️ My Trips")

    search = st.text_input(
        "🔎 Search",
        placeholder="Search trip or destination..."
    )

    if search:
        filtered = [
            trip
            for trip in trips
            if search.lower()
            in f"{trip[1]} {trip[2]}".lower()
        ]
    else:
        filtered = trips

    if not filtered:
        st.info("No trips found.")

    for trip in filtered:

        trip_id = trip[0]
        duration = get_duration(trip)
        stats = get_stats(trip_id)

        with st.container(border=True):

            st.header(f"✈️ {trip[1]}")

            c1, c2 = st.columns(2)

            with c1:

                st.write(
                    f"📍 **Destination:** {trip[2]}"
                )

                st.write(
                    f"📅 **Dates:** "
                    f"{trip[3]} → {trip[4]}"
                )

                st.write(
                    f"🗓️ **Duration:** "
                    f"{duration} day(s)"
                )

            with c2:

                st.write(
                    f"👥 **Travelers:** "
                    f"{trip[5]}"
                )

                st.write(
                    f"🎯 **Trip Type:** "
                    f"{trip[6]}"
                )

            # ---------------------------------------------
            # NOTES
            # ---------------------------------------------

            if trip[7] and trip[7].strip():

                st.info(
                    f"📝 **Trip Notes**\n\n"
                    f"{trip[7]}"
                )

            else:

                st.caption(
                    "📝 No trip notes added yet."
                )

            # ---------------------------------------------
            # STATS
            # ---------------------------------------------

            st.divider()

            s1, s2, s3, s4 = st.columns(4)

            with s1:
                st.metric(
                    "📍 Places",
                    stats["places"]
                )

            with s2:
                st.metric(
                    "📅 Activities",
                    stats["activities"]
                )

            with s3:
                st.metric(
                    "💰 Expenses",
                    f"₹{stats['expenses']:,.0f}"
                )

            with s4:
                st.metric(
                    "🎒 Packed",
                    f"{stats['packing'] * 100:.0f}%"
                )

            st.progress(
                stats["packing"],
                text="Packing progress"
            )

            st.caption(
                f"📄 Documents: "
                f"{stats['documents']}"
            )

            if st.button(
                "🗑️ Delete Trip",
                key=f"delete_trip_{trip_id}"
            ):

                delete_trip(trip_id)

                st.success(
                    "Trip deleted successfully."
                )

                st.rerun()


# =========================================================
# CREATE TRIP
# =========================================================

elif page == "➕ Create Trip":

    st.title("➕ Create Trip")

    with st.form("create_trip"):

        name = st.text_input(
            "Trip Name",
            placeholder="Goa Trip"
        )

        destination = st.text_input(
            "Destination",
            placeholder="Goa"
        )

        c1, c2 = st.columns(2)

        with c1:

            start_date = st.date_input(
                "Start Date",
                date.today()
            )

        with c2:

            end_date = st.date_input(
                "End Date",
                date.today()
                + timedelta(days=2)
            )

        travelers = st.number_input(
            "Travelers",
            min_value=1,
            max_value=100,
            value=2
        )

        trip_type = st.selectbox(
            "Trip Type",
            [
                "Vacation",
                "Family",
                "Solo",
                "Adventure",
                "Business",
                "Honeymoon",
                "Road Trip",
                "Other"
            ]
        )

        notes = st.text_area(
            "📝 Trip Notes",
            placeholder=(
                "Important things about this trip..."
            )
        )

        submit = st.form_submit_button(
            "🚀 Create Trip",
            use_container_width=True
        )

    if submit:

        if not name.strip():
            st.error("Enter a trip name.")

        elif not destination.strip():
            st.error("Enter a destination.")

        elif end_date < start_date:
            st.error(
                "End date cannot be before start date."
            )

        else:

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO trips
                (
                    name,
                    destination,
                    start_date,
                    end_date,
                    travelers,
                    trip_type,
                    notes
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                name.strip(),
                destination.strip(),
                str(start_date),
                str(end_date),
                travelers,
                trip_type,
                notes.strip()
            ))

            conn.commit()
            conn.close()

            st.success(
                "🎉 Trip created successfully!"
            )

            st.balloons()


# =========================================================
# ITINERARY
# =========================================================

elif page == "📅 Itinerary":

    st.title("📅 Itinerary")

    trips = get_trips()

    if not trips:

        st.info(
            "Create a trip first."
        )

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]
        trip = get_trip(trip_id)

        duration = get_duration(trip)

        day_number = st.number_input(
            "Trip Day",
            min_value=1,
            max_value=duration,
            value=1
        )

        activity_date = (
            parse_date(trip[3])
            + timedelta(days=day_number - 1)
        )

        st.info(
            f"📅 Day {day_number} — "
            f"{activity_date}"
        )

        with st.form("add_activity"):

            place = st.text_input(
                "📍 Place",
                placeholder="Baga Beach"
            )

            activity = st.text_input(
                "🎯 Activity",
                placeholder="Beach Visit"
            )

            c1, c2 = st.columns(2)

            with c1:
                start_time = st.time_input(
                    "Start Time"
                )

            with c2:
                end_time = st.time_input(
                    "End Time"
                )

            notes = st.text_area(
                "📝 Notes"
            )

            submit = st.form_submit_button(
                "➕ Add Activity",
                use_container_width=True
            )

        if submit:

            if not place.strip():
                st.error("Enter a place.")

            elif not activity.strip():
                st.error("Enter an activity.")

            else:

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO itinerary
                    (
                        trip_id,
                        day_number,
                        activity_date,
                        place,
                        activity,
                        start_time,
                        end_time,
                        notes
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    trip_id,
                    day_number,
                    str(activity_date),
                    place.strip(),
                    activity.strip(),
                    str(start_time),
                    str(end_time),
                    notes.strip()
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Activity added successfully."
                )

                st.rerun()

        st.divider()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                day_number,
                activity_date,
                place,
                activity,
                start_time,
                end_time,
                notes
            FROM itinerary
            WHERE trip_id = ?
            ORDER BY day_number, start_time
        """, (trip_id,))

        activities = cursor.fetchall()
        conn.close()

        if not activities:

            st.info(
                "No activities added yet."
            )

        for item in activities:

            with st.container(border=True):

                st.subheader(
                    f"📅 Day {item[1]} — "
                    f"{item[2]}"
                )

                st.write(
                    f"📍 **{item[3]}**"
                )

                st.write(
                    f"🎯 {item[4]}"
                )

                st.caption(
                    f"⏰ {item[5]} → {item[6]}"
                )

                if item[7]:

                    st.write(
                        f"📝 {item[7]}"
                    )

                if st.button(
                    "🗑️ Delete Activity",
                    key=f"delete_activity_{item[0]}"
                ):

                    conn = get_connection()
                    cursor = conn.cursor()

                    cursor.execute(
                        "DELETE FROM itinerary WHERE id = ?",
                        (item[0],)
                    )

                    conn.commit()
                    conn.close()

                    st.rerun()


# =========================================================
# PLACES
# =========================================================

elif page == "📍 Places":

    st.title("📍 Places")

    trips = get_trips()

    if not trips:

        st.info("Create a trip first.")

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]

        with st.form("add_place"):

            place = st.text_input(
                "Place Name",
                placeholder="Baga Beach"
            )

            category = st.selectbox(
                "Category",
                [
                    "Beach",
                    "Restaurant",
                    "Temple",
                    "Museum",
                    "Shopping",
                    "Nature",
                    "Adventure",
                    "Historical",
                    "Park",
                    "Other"
                ]
            )

            c1, c2 = st.columns(2)

            with c1:

                latitude = st.number_input(
                    "Latitude",
                    value=15.5557,
                    format="%.6f"
                )

            with c2:

                longitude = st.number_input(
                    "Longitude",
                    value=73.7517,
                    format="%.6f"
                )

            notes = st.text_area(
                "Notes"
            )

            submit = st.form_submit_button(
                "➕ Add Place",
                use_container_width=True
            )

        if submit:

            if not place.strip():

                st.error(
                    "Enter a place name."
                )

            else:

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO places
                    (
                        trip_id,
                        place,
                        category,
                        latitude,
                        longitude,
                        notes
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    trip_id,
                    place.strip(),
                    category,
                    latitude,
                    longitude,
                    notes.strip()
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Place added successfully."
                )

                st.rerun()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                place,
                category,
                latitude,
                longitude,
                notes
            FROM places
            WHERE trip_id = ?
            ORDER BY id DESC
        """, (trip_id,))

        places = cursor.fetchall()
        conn.close()

        if places:

            map_points = []

            for item in places:

                with st.container(border=True):

                    c1, c2 = st.columns(
                        [5, 1]
                    )

                    with c1:

                        st.subheader(
                            f"📍 {item[1]}"
                        )

                        st.write(
                            f"🏷️ Category: "
                            f"{item[2]}"
                        )

                        st.caption(
                            f"🌐 "
                            f"{item[3]:.6f}, "
                            f"{item[4]:.6f}"
                        )

                        if item[5]:

                            st.write(
                                f"📝 {item[5]}"
                            )

                    with c2:

                        if st.button(
                            "🗑️ Delete",
                            key=f"delete_place_{item[0]}"
                        ):

                            conn = get_connection()
                            cursor = conn.cursor()

                            cursor.execute(
                                "DELETE FROM places WHERE id = ?",
                                (item[0],)
                            )

                            conn.commit()
                            conn.close()

                            st.rerun()

                try:

                    if (
                        float(item[3]) != 0
                        and float(item[4]) != 0
                    ):

                        map_points.append({
                            "latitude": float(item[3]),
                            "longitude": float(item[4])
                        })

                except Exception:
                    pass

            if map_points:

                st.subheader(
                    "🗺️ Places Map"
                )

                map_df = pd.DataFrame(
                    map_points
                )

                st.map(
                    map_df,
                    latitude="latitude",
                    longitude="longitude"
                )

        else:

            st.info(
                "No places added yet."
            )


# =========================================================
# PACKING
# =========================================================

elif page == "🎒 Packing":

    st.title("🎒 Packing Checklist")

    trips = get_trips()

    if not trips:

        st.info("Create a trip first.")

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]

        c1, c2 = st.columns(2)

        with c1:

            item_name = st.text_input(
                "Item",
                placeholder="Passport"
            )

        with c2:

            category = st.selectbox(
                "Category",
                [
                    "Documents",
                    "Clothes",
                    "Electronics",
                    "Toiletries",
                    "Medicine",
                    "Accessories",
                    "Other"
                ]
            )

        if st.button(
            "➕ Add Item",
            use_container_width=True
        ):

            if not item_name.strip():

                st.error(
                    "Enter an item."
                )

            else:

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO packing
                    (
                        trip_id,
                        item,
                        category,
                        packed
                    )
                    VALUES (?, ?, ?, 0)
                """, (
                    trip_id,
                    item_name.strip(),
                    category
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Packing item added."
                )

                st.rerun()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                item,
                category,
                packed
            FROM packing
            WHERE trip_id = ?
            ORDER BY id
        """, (trip_id,))

        items = cursor.fetchall()
        conn.close()

        if items:

            packed = sum(
                int(item[3])
                for item in items
            )

            progress = packed / len(items)

            st.progress(
                progress,
                text=(
                    f"{packed}/{len(items)} packed"
                )
            )

            for item in items:

                c1, c2 = st.columns(
                    [6, 1]
                )

                with c1:

                    checked = st.checkbox(
                        f"{item[1]} — {item[2]}",
                        value=bool(item[3]),
                        key=f"pack_{item[0]}"
                    )

                    if checked != bool(item[3]):

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute("""
                            UPDATE packing
                            SET packed = ?
                            WHERE id = ?
                        """, (
                            int(checked),
                            item[0]
                        ))

                        conn.commit()
                        conn.close()

                        st.rerun()

                with c2:

                    if st.button(
                        "🗑️",
                        key=f"delete_pack_{item[0]}"
                    ):

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute(
                            "DELETE FROM packing WHERE id = ?",
                            (item[0],)
                        )

                        conn.commit()
                        conn.close()

                        st.rerun()

        else:

            st.info(
                "No packing items added yet."
            )


# =========================================================
# BUDGET
# =========================================================

elif page == "💰 Budget":

    st.title("💰 Budget")

    trips = get_trips()

    if not trips:

        st.info("Create a trip first.")

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]

        with st.form("add_expense"):

            category = st.selectbox(
                "Category",
                [
                    "Transport",
                    "Hotel",
                    "Food",
                    "Activities",
                    "Shopping",
                    "Tickets",
                    "Other"
                ]
            )

            item = st.text_input(
                "Expense Name",
                placeholder="Goa Hotel"
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                step=100.0
            )

            submit = st.form_submit_button(
                "➕ Add Expense",
                use_container_width=True
            )

        if submit:

            if not item.strip():

                st.error(
                    "Enter expense name."
                )

            elif amount <= 0:

                st.error(
                    "Enter a valid amount."
                )

            else:

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO budget
                    (
                        trip_id,
                        category,
                        item,
                        amount
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    trip_id,
                    category,
                    item.strip(),
                    amount
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Expense added."
                )

                st.rerun()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                category,
                item,
                amount
            FROM budget
            WHERE trip_id = ?
            ORDER BY id DESC
        """, (trip_id,))

        expenses = cursor.fetchall()
        conn.close()

        total = sum(
            expense[3]
            for expense in expenses
        )

        st.metric(
            "💰 Total Expenses",
            f"₹{total:,.2f}"
        )

        if expenses:

            category_data = {}

            for expense in expenses:

                category_data[
                    expense[1]
                ] = (
                    category_data.get(
                        expense[1], 0
                    )
                    + expense[3]
                )

            st.subheader(
                "📊 Expense Breakdown"
            )

            chart_df = pd.DataFrame({
                "Category":
                    list(category_data.keys()),
                "Amount":
                    list(category_data.values())
            })

            st.bar_chart(
                chart_df,
                x="Category",
                y="Amount"
            )

            st.subheader(
                "🧾 Expenses"
            )

            for expense in expenses:

                c1, c2, c3 = st.columns(
                    [4, 2, 1]
                )

                with c1:
                    st.write(
                        f"**{expense[2]}**"
                    )

                with c2:
                    st.caption(
                        expense[1]
                    )

                with c3:

                    st.write(
                        f"₹{expense[3]:,.2f}"
                    )

                    if st.button(
                        "🗑️",
                        key=f"delete_exp_{expense[0]}"
                    ):

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute(
                            "DELETE FROM budget WHERE id = ?",
                            (expense[0],)
                        )

                        conn.commit()
                        conn.close()

                        st.rerun()

        else:

            st.info(
                "No expenses added yet."
            )


# =========================================================
# DOCUMENTS
# =========================================================

elif page == "📄 Documents":

    st.title("📄 Travel Documents")

    trips = get_trips()

    if not trips:

        st.info("Create a trip first.")

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]

        document_type = st.selectbox(
            "Document Type",
            [
                "Passport",
                "ID Proof",
                "Flight Ticket",
                "Train Ticket",
                "Hotel Booking",
                "Travel Insurance",
                "Other"
            ]
        )

        uploaded_file = st.file_uploader(
            "Upload Document",
            type=[
                "pdf",
                "png",
                "jpg",
                "jpeg"
            ]
        )

        if uploaded_file:

            if st.button(
                "💾 Save Document",
                use_container_width=True
            ):

                filename = os.path.basename(
                    uploaded_file.name
                )

                saved_name = (
                    f"{trip_id}_"
                    f"{filename}"
                )

                file_path = os.path.join(
                    DOCUMENT_FOLDER,
                    saved_name
                )

                with open(
                    file_path,
                    "wb"
                ) as file:

                    file.write(
                        uploaded_file.getbuffer()
                    )

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO documents
                    (
                        trip_id,
                        document_name,
                        document_type,
                        file_path
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    trip_id,
                    filename,
                    document_type,
                    file_path
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Document saved successfully."
                )

                st.rerun()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                document_name,
                document_type,
                file_path
            FROM documents
            WHERE trip_id = ?
            ORDER BY id DESC
        """, (trip_id,))

        documents = cursor.fetchall()
        conn.close()

        if documents:

            for document in documents:

                with st.container(border=True):

                    st.subheader(
                        f"📄 {document[1]}"
                    )

                    st.caption(
                        document[2]
                    )

                    if os.path.exists(
                        document[3]
                    ):

                        with open(
                            document[3],
                            "rb"
                        ) as file:

                            st.download_button(
                                "⬇️ Download",
                                data=file,
                                file_name=document[1],
                                key=f"download_{document[0]}"
                            )

                    else:

                        st.warning(
                            "File not found."
                        )

                    if st.button(
                        "🗑️ Delete Document",
                        key=f"delete_doc_{document[0]}"
                    ):

                        try:

                            if os.path.exists(
                                document[3]
                            ):
                                os.remove(
                                    document[3]
                                )

                        except Exception:
                            pass

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute(
                            "DELETE FROM documents WHERE id = ?",
                            (document[0],)
                        )

                        conn.commit()
                        conn.close()

                        st.rerun()

        else:

            st.info(
                "No documents uploaded yet."
            )


# =========================================================
# NOTES
# =========================================================

elif page == "📝 Notes":

    st.title("📝 Trip Notes")

    trips = get_trips()

    if not trips:

        st.info("Create a trip first.")

    else:

        options = {
            f"{t[1]} — {t[2]}": t[0]
            for t in trips
        }

        selected = st.selectbox(
            "Select Trip",
            list(options.keys())
        )

        trip_id = options[selected]
        trip = get_trip(trip_id)

        notes = st.text_area(
            "Your Trip Notes",
            value=trip[7] or "",
            height=300,
            placeholder=(
                "Write important notes "
                "about your trip..."
            )
        )

        if st.button(
            "💾 Save Notes",
            use_container_width=True
        ):

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE trips
                SET notes = ?
                WHERE id = ?
            """, (
                notes.strip(),
                trip_id
            ))

            conn.commit()
            conn.close()

            st.success(
                "✅ Notes saved successfully."
            )

            st.rerun()
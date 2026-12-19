
import streamlit as st
import uuid
from datetime import date, timedelta

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="StayEase | Hotel Booking",
    page_icon="🏨",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
defaults = {
    "page": "Home",
    "search": {},
    "selected_room": None,
    "guest": {},
    "bookings": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #f5f6ff;
}
[data-testid="stSidebar"] {
    background: #141b31;
    border-right: 1px solid #293653;
}
h1 {
    color: #ffffff !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}
h2, h3 {
    color: #b9a7ff !important;
}
p, label, span, .stMarkdown {
    color: #e2e6f0;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg,#202d4c,#293c62);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #42537a;
}
[data-testid="stMetricLabel"] {
    color: #c7cce0 !important;
}
[data-testid="stMetricValue"] {
    color: white !important;
}
.hotel-card {
    background: linear-gradient(135deg,#1b2742,#25385c);
    border: 1px solid #40547b;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
}
.price {
    color: #63e6be;
    font-size: 25px;
    font-weight: bold;
}
.small-text {
    color: #bdc7df;
}
.stButton > button {
    background: linear-gradient(90deg,#7562df,#9b78ed);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 20px;
}
.stButton > button:hover {
    background: #604bc4;
    color: white;
}
div[data-baseweb="select"] > div,
input, textarea {
    background-color: #202b43 !important;
    color: white !important;
}
[data-testid="stForm"] {
    background: #17233b;
    padding: 22px;
    border: 1px solid #354766;
    border-radius: 15px;
}
hr {
    border-color: #35415d;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE HOTEL DATA ----------------
hotels = {
    "Chennai": [
        {"name": "Grand Palace Hotel", "rating": "4.8", "price": 2200, "type": "Luxury"},
        {"name": "Ocean View Residency", "rating": "4.5", "price": 1800, "type": "Deluxe"},
        {"name": "City Comfort Inn", "rating": "4.2", "price": 1200, "type": "Budget"}
    ],
    "Bangalore": [
        {"name": "Royal Garden Stay", "rating": "4.7", "price": 2500, "type": "Luxury"},
        {"name": "Green Leaf Hotel", "rating": "4.4", "price": 1900, "type": "Deluxe"},
        {"name": "Metro Comfort", "rating": "4.1", "price": 1300, "type": "Budget"}
    ],
    "Coimbatore": [
        {"name": "Hill View Resort", "rating": "4.6", "price": 2300, "type": "Luxury"},
        {"name": "Park Residency", "rating": "4.3", "price": 1600, "type": "Deluxe"},
        {"name": "Comfort Stay", "rating": "4.0", "price": 1100, "type": "Budget"}
    ],
    "Ooty": [
        {"name": "Mountain Mist Resort", "rating": "4.9", "price": 3200, "type": "Luxury"},
        {"name": "Pine Valley Stay", "rating": "4.5", "price": 2400, "type": "Deluxe"},
        {"name": "Hill Nest Inn", "rating": "4.1", "price": 1500, "type": "Budget"}
    ],
    "Kochi": [
        {"name": "Backwater Grand", "rating": "4.8", "price": 2800, "type": "Luxury"},
        {"name": "Harbour Residency", "rating": "4.4", "price": 1900, "type": "Deluxe"},
        {"name": "City Nest", "rating": "4.0", "price": 1300, "type": "Budget"}
    ]
}

room_types = [
    {"name": "Standard Room", "icon": "🛏️", "price": 1.0, "capacity": 2,
     "description": "Comfortable room with essential facilities."},
    {"name": "Deluxe Room", "icon": "✨", "price": 1.4, "capacity": 3,
     "description": "Spacious room with premium interiors."},
    {"name": "Family Suite", "icon": "🏡", "price": 1.9, "capacity": 5,
     "description": "Large room suitable for family stays."}
]

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("# 🏨 StayEase")
st.sidebar.caption("HOTEL BOOKING MANAGEMENT")
st.sidebar.markdown("---")
st.sidebar.markdown("### Navigation")

pages = {
    "🏠 Home": "Home",
    "🔍 Search Hotels": "Search",
    "🛏️ Available Rooms": "Rooms",
    "📋 My Bookings": "My Bookings"
}

for label, page in pages.items():
    if st.sidebar.button(label, use_container_width=True):
        st.session_state.page = page
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption("Your journey starts with a stay.")

# ---------------- HEADER ----------------
st.markdown("# StayEase")
st.markdown("### HOTEL BOOKING & RESERVATION PLATFORM")
st.markdown("---")

# ==================================================
# HOME PAGE
# ==================================================
if st.session_state.page == "Home":

    st.markdown("""
    <div class="hotel-card">
        <h1>Find Your Perfect Stay 🏨</h1>
        <p class="small-text">
        Discover comfortable hotels, explore rooms and book your next stay.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Explore StayEase")

    c1, c2, c3 = st.columns(3)
    c1.metric("Destinations", "5")
    c2.metric("Hotels Listed", "15")
    c3.metric("Room Categories", "3")

    st.markdown("---")
    st.markdown("## Popular Destinations")

    cols = st.columns(3)

    destinations = [
        ("🌊", "Chennai", "City and beach stays"),
        ("🌳", "Bangalore", "Modern city hotels"),
        ("⛰️", "Ooty", "Relaxing hill stays")
    ]

    for col, item in zip(cols, destinations):
        with col:
            st.markdown(f"""
            <div class="hotel-card">
                <h1>{item[0]}</h1>
                <h3>{item[1]}</h3>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("## Why Choose StayEase?")

    a, b, c = st.columns(3)
    a.info("🏨 Multiple Hotels\n\nExplore different hotel categories.")
    b.info("💰 Budget Friendly\n\nChoose rooms according to your budget.")
    c.info("📅 Easy Reservation\n\nComplete your booking in simple steps.")

    if st.button("Start Your Booking →", use_container_width=True):
        st.session_state.page = "Search"
        st.rerun()

# ==================================================
# SEARCH PAGE
# ==================================================
elif st.session_state.page == "Search":

    st.markdown("# 🔍 Search Your Stay")
    st.write("Enter your travel details to explore hotels.")

    with st.form("search_form"):

        location = st.selectbox(
            "Destination",
            list(hotels.keys())
        )

        col1, col2 = st.columns(2)

        with col1:
            checkin = st.date_input(
                "Check-in",
                value=date.today() + timedelta(days=1),
                min_value=date.today()
            )

        with col2:
            checkout = st.date_input(
                "Check-out",
                value=date.today() + timedelta(days=2),
                min_value=date.today() + timedelta(days=1)
            )

        col3, col4 = st.columns(2)

        with col3:
            guests = st.number_input("Guests", 1, 10, 2)

        with col4:
            rooms = st.number_input("Number of Rooms", 1, 5, 1)

        submitted = st.form_submit_button(
            "Search Hotels →",
            use_container_width=True
        )

    if submitted:
        if checkout <= checkin:
            st.error("Check-out date must be after check-in date.")
        else:
            st.session_state.search = {
                "location": location,
                "checkin": checkin,
                "checkout": checkout,
                "guests": guests,
                "rooms": rooms
            }
            st.session_state.page = "Hotels"
            st.rerun()

# ==================================================
# HOTEL RESULTS PAGE
# ==================================================
elif st.session_state.page == "Hotels":

    st.markdown("# 🏨 Hotels Available")

    if not st.session_state.search:
        st.warning("Please search for a destination first.")
        st.stop()

    search = st.session_state.search
    nights = (search["checkout"] - search["checkin"]).days

    st.caption(
        f"{search['location']}  |  {nights} nights  |  "
        f"{search['guests']} guests"
    )

    st.markdown("---")

    for hotel in hotels[search["location"]]:

        st.markdown(f"""
        <div class="hotel-card">
            <h2>🏨 {hotel['name']}</h2>
            <p>⭐ {hotel['rating']} / 5 &nbsp; | &nbsp; {hotel['type']} Hotel</p>
            <p class="price">₹{hotel['price']:,} / night</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            f"View Rooms - {hotel['name']}",
            key=hotel["name"],
            use_container_width=True
        ):
            st.session_state.selected_hotel = hotel
            st.session_state.page = "Rooms"
            st.rerun()

# ==================================================
# ROOM SELECTION PAGE
# ==================================================
elif st.session_state.page == "Rooms":

    st.markdown("# 🛏️ Select Your Room")

    if not st.session_state.search or "selected_hotel" not in st.session_state:
        st.warning("Please select a hotel first.")
        st.stop()

    search = st.session_state.search
    hotel = st.session_state.selected_hotel
    nights = (search["checkout"] - search["checkin"]).days

    st.markdown(f"### {hotel['name']}")
    st.caption(f"📍 {search['location']} | ⭐ {hotel['rating']}")

    available = [
        room for room in room_types
        if room["capacity"] >= search["guests"]
    ]

    if not available:
        st.warning("No suitable room for the selected number of guests.")
        st.stop()

    room_choice = st.radio(
        "Choose a room category",
        available,
        format_func=lambda r: (
            f"{r['icon']} {r['name']} — "
            f"₹{int(hotel['price'] * r['price']):,} per night"
        )
    )

    nightly_price = int(hotel["price"] * room_choice["price"])
    total = nightly_price * nights * search["rooms"]

    st.markdown(f"""
    <div class="hotel-card">
        <h2>{room_choice['icon']} {room_choice['name']}</h2>
        <p>{room_choice['description']}</p>
        <p>Maximum capacity: {room_choice['capacity']} guests</p>
        <div class="price">₹{nightly_price:,} / night</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Booking Summary")

    x, y, z = st.columns(3)
    x.metric("Nights", nights)
    y.metric("Rooms", search["rooms"])
    z.metric("Total Amount", f"₹{total:,}")

    if st.button("Continue to Guest Details →", use_container_width=True):
        st.session_state.selected_room = room_choice
        st.session_state.total = total
        st.session_state.page = "Details"
        st.rerun()

# ==================================================
# GUEST DETAILS PAGE
# ==================================================
elif st.session_state.page == "Details":

    st.markdown("# 📝 Guest Information")
    st.write("Enter the details of the person making the reservation.")

    with st.form("guest_details"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Mobile Number")
        address = st.text_area("Address")

        submitted = st.form_submit_button(
            "Continue to Payment →",
            use_container_width=True
        )

    if submitted:

        if not all([name.strip(), email.strip(), phone.strip(), address.strip()]):
            st.error("Please complete all fields.")

        elif "@" not in email or "." not in email.split("@")[-1]:
            st.error("Enter a valid email address.")

        elif not phone.isdigit() or len(phone) != 10:
            st.error("Enter a valid 10-digit mobile number.")

        else:
            st.session_state.guest = {
                "name": name,
                "email": email,
                "phone": phone,
                "address": address
            }
            st.session_state.page = "Payment"
            st.rerun()

# ==================================================
# PAYMENT PAGE
# ==================================================
elif st.session_state.page == "Payment":

    st.markdown("# 💳 Booking Payment")

    st.markdown("### Reservation Summary")

    search = st.session_state.search
    hotel = st.session_state.selected_hotel
    room = st.session_state.selected_room
    guest = st.session_state.guest

    st.markdown(f"""
    <div class="hotel-card">
        <h2>{hotel['name']}</h2>
        <p>Guest: {guest['name']}</p>
        <p>Room: {room['name']}</p>
        <p>Destination: {search['location']}</p>
        <p>Check-in: {search['checkin']}</p>
        <p>Check-out: {search['checkout']}</p>
        <h2>₹{st.session_state.total:,}</h2>
    </div>
    """, unsafe_allow_html=True)

    payment = st.radio(
        "Select Payment Method",
        ["UPI (Demo)", "Credit / Debit Card (Demo)", "Pay at Hotel"]
    )

    st.info("Demo payment only. No real money will be collected.")

    if st.button("Confirm My Booking ✓", use_container_width=True):

        booking = {
            "Booking ID": "ST" + uuid.uuid4().hex[:8].upper(),
            "Guest": guest["name"],
            "Hotel": hotel["name"],
            "Destination": search["location"],
            "Room": room["name"],
            "Check-in": str(search["checkin"]),
            "Check-out": str(search["checkout"]),
            "Amount": st.session_state.total,
            "Payment": payment,
            "Status": "Confirmed"
        }

        st.session_state.bookings.append(booking)
        st.session_state.confirmed_booking = booking
        st.session_state.page = "Confirmation"
        st.rerun()

# ==================================================
# CONFIRMATION PAGE
# ==================================================
elif st.session_state.page == "Confirmation":

    st.markdown("# 🎉 Booking Successful!")

    booking = st.session_state.confirmed_booking

    st.success("Your reservation has been confirmed.")

    st.markdown(f"""
    <div class="hotel-card">
        <h1>🏨 StayEase</h1>
        <h2>Booking Confirmation</h2>
        <h3>{booking['Booking ID']}</h3>
        <p>Guest Name: {booking['Guest']}</p>
        <p>Hotel: {booking['Hotel']}</p>
        <p>Destination: {booking['Destination']}</p>
        <p>Room: {booking['Room']}</p>
        <p>Check-in: {booking['Check-in']}</p>
        <p>Check-out: {booking['Check-out']}</p>
        <h2>Amount: ₹{booking['Amount']:,}</h2>
        <p>Status: Confirmed</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Book Another Hotel →", use_container_width=True):
        st.session_state.search = {}
        st.session_state.selected_room = None
        st.session_state.guest = {}
        st.session_state.page = "Home"
        st.rerun()

# ==================================================
# MY BOOKINGS PAGE
# ==================================================
elif st.session_state.page == "My Bookings":

    st.markdown("# 📋 My Reservations")

    if not st.session_state.bookings:
        st.info("No reservations found. Start booking your hotel!")
    else:
        for booking in reversed(st.session_state.bookings):
            st.markdown(f"""
            <div class="hotel-card">
                <h3>{booking['Hotel']}</h3>
                <p>Booking ID: {booking['Booking ID']}</p>
                <p>Guest: {booking['Guest']}</p>
                <p>Room: {booking['Room']}</p>
                <p>Check-in: {booking['Check-in']}</p>
                <p>Check-out: {booking['Check-out']}</p>
                <h3>₹{booking['Amount']:,}</h3>
                <p>Status: {booking['Status']}</p>
            </div>
            """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("STAYEASE | HOTEL BOOKING MANAGEMENT SYSTEM")

"""Reference list: 28 states + 8 union territories with major districts (approximate coordinates).

Used for (1) the sample dataset, (2) guessing the State when an uploaded CSV has only City/District,
(3) the map. Your real dataset can contain ANY districts: the app reads them from the CSV.
Format: "State": (base_aqi, [(district, latitude, longitude), ...])
"""
STATES = {
    # ---------------- 28 STATES ----------------
    "Andhra Pradesh": (95, [("Visakhapatnam", 17.69, 83.22), ("Vijayawada", 16.51, 80.65), ("Guntur", 16.31, 80.44), ("Tirupati", 13.63, 79.42), ("Kurnool", 15.83, 78.04), ("Nellore", 14.44, 79.99), ("Anantapur", 14.68, 77.60), ("Kadapa", 14.47, 78.82)]),
    "Arunachal Pradesh": (45, [("Papum Pare", 27.10, 93.62), ("Tawang", 27.59, 91.86), ("West Siang", 28.17, 94.80), ("Lohit", 27.92, 96.16), ("Changlang", 27.13, 95.74)]),
    "Assam": (90, [("Kamrup Metropolitan", 26.14, 91.74), ("Dibrugarh", 27.48, 94.91), ("Jorhat", 26.75, 94.20), ("Cachar", 24.83, 92.78), ("Nagaon", 26.35, 92.69), ("Tinsukia", 27.49, 95.36), ("Sonitpur", 26.63, 92.80)]),
    "Bihar": (190, [("Patna", 25.59, 85.14), ("Gaya", 24.80, 85.00), ("Muzaffarpur", 26.12, 85.39), ("Bhagalpur", 25.24, 86.97), ("Darbhanga", 26.16, 85.90), ("Purnia", 25.78, 87.47), ("Bhojpur", 25.56, 84.67), ("Begusarai", 25.42, 86.13)]),
    "Chhattisgarh": (135, [("Raipur", 21.25, 81.63), ("Bilaspur", 22.08, 82.15), ("Durg", 21.19, 81.28), ("Korba", 22.35, 82.68), ("Raigarh", 21.90, 83.40), ("Bastar", 19.07, 82.02)]),
    "Goa": (60, [("North Goa", 15.50, 73.83), ("South Goa", 15.27, 73.96)]),
    "Gujarat": (130, [("Ahmedabad", 23.03, 72.58), ("Surat", 21.17, 72.83), ("Vadodara", 22.31, 73.18), ("Rajkot", 22.30, 70.80), ("Gandhinagar", 23.22, 72.65), ("Bhavnagar", 21.76, 72.15), ("Jamnagar", 22.47, 70.07), ("Kutch", 23.25, 69.67)]),
    "Haryana": (200, [("Gurugram", 28.46, 77.03), ("Faridabad", 28.41, 77.31), ("Panipat", 29.39, 76.97), ("Rohtak", 28.89, 76.61), ("Hisar", 29.15, 75.72), ("Ambala", 30.38, 76.78), ("Karnal", 29.69, 76.99), ("Sonipat", 28.99, 77.02), ("Bhiwani", 28.79, 76.13), ("Yamunanagar", 30.13, 77.27)]),
    "Himachal Pradesh": (55, [("Shimla", 31.10, 77.17), ("Kangra", 32.22, 76.32), ("Solan", 30.91, 77.10), ("Mandi", 31.71, 76.93), ("Kullu", 31.96, 77.11), ("Una", 31.46, 76.27), ("Lahaul and Spiti", 32.57, 77.03)]),
    "Jharkhand": (150, [("Ranchi", 23.34, 85.31), ("Dhanbad", 23.80, 86.43), ("East Singhbhum", 22.80, 86.20), ("Bokaro", 23.67, 86.15), ("Hazaribagh", 23.99, 85.36), ("Deoghar", 24.48, 86.70)]),
    "Karnataka": (85, [("Bengaluru Urban", 12.97, 77.59), ("Mysuru", 12.30, 76.64), ("Dakshina Kannada", 12.91, 74.86), ("Dharwad", 15.36, 75.12), ("Belagavi", 15.85, 74.50), ("Kalaburagi", 17.33, 76.83), ("Ballari", 15.14, 76.92), ("Shivamogga", 13.93, 75.57)]),
    "Kerala": (60, [("Thiruvananthapuram", 8.52, 76.94), ("Ernakulam", 9.98, 76.28), ("Kozhikode", 11.26, 75.78), ("Thrissur", 10.53, 76.21), ("Kollam", 8.89, 76.61), ("Palakkad", 10.78, 76.65), ("Kannur", 11.87, 75.37), ("Alappuzha", 9.49, 76.34)]),
    "Madhya Pradesh": (140, [("Bhopal", 23.26, 77.41), ("Indore", 22.72, 75.86), ("Gwalior", 26.22, 78.18), ("Jabalpur", 23.18, 79.94), ("Ujjain", 23.18, 75.78), ("Sagar", 23.84, 78.74), ("Satna", 24.60, 80.83), ("Singrauli", 24.20, 82.67), ("Rewa", 24.53, 81.30)]),
    "Maharashtra": (110, [("Mumbai", 19.08, 72.88), ("Pune", 18.52, 73.86), ("Nagpur", 21.15, 79.09), ("Nashik", 20.00, 73.79), ("Chhatrapati Sambhajinagar", 19.88, 75.34), ("Thane", 19.22, 72.98), ("Solapur", 17.66, 75.91), ("Kolhapur", 16.70, 74.24), ("Chandrapur", 19.96, 79.30), ("Amravati", 20.93, 77.75)]),
    "Manipur": (60, [("Imphal West", 24.81, 93.94), ("Bishnupur", 24.63, 93.77), ("Churachandpur", 24.33, 93.68), ("Ukhrul", 25.12, 94.36), ("Thoubal", 24.64, 94.01)]),
    "Meghalaya": (55, [("East Khasi Hills", 25.58, 91.89), ("West Garo Hills", 25.51, 90.22), ("West Jaintia Hills", 25.43, 92.20), ("Ri Bhoi", 25.90, 91.88)]),
    "Mizoram": (40, [("Aizawl", 23.73, 92.72), ("Lunglei", 22.89, 92.73), ("Champhai", 23.46, 93.33), ("Kolasib", 24.22, 92.68)]),
    "Nagaland": (50, [("Kohima", 25.67, 94.11), ("Dimapur", 25.91, 93.73), ("Mokokchung", 26.32, 94.52), ("Wokha", 26.10, 94.26)]),
    "Odisha": (130, [("Khordha", 20.30, 85.82), ("Cuttack", 20.46, 85.88), ("Sambalpur", 21.47, 83.98), ("Sundargarh", 22.23, 84.86), ("Ganjam", 19.31, 84.79), ("Angul", 20.95, 85.22), ("Jharsuguda", 21.86, 84.01), ("Puri", 19.81, 85.83)]),
    "Punjab": (180, [("Ludhiana", 30.90, 75.86), ("Amritsar", 31.63, 74.87), ("Jalandhar", 31.33, 75.58), ("Patiala", 30.34, 76.39), ("Bathinda", 30.21, 74.95), ("SAS Nagar", 30.70, 76.72), ("Fatehgarh Sahib", 30.64, 76.31), ("Pathankot", 32.27, 75.65)]),
    "Rajasthan": (140, [("Jaipur", 26.91, 75.79), ("Jodhpur", 26.24, 73.02), ("Udaipur", 24.58, 73.68), ("Kota", 25.18, 75.84), ("Ajmer", 26.45, 74.64), ("Bikaner", 28.02, 73.31), ("Alwar", 27.55, 76.63), ("Jaisalmer", 26.92, 70.90), ("Sri Ganganagar", 29.92, 73.88)]),
    "Sikkim": (35, [("Gangtok", 27.33, 88.61), ("Gyalshing", 27.29, 88.26), ("Mangan", 27.51, 88.53), ("Namchi", 27.17, 88.36)]),
    "Tamil Nadu": (80, [("Chennai", 13.08, 80.27), ("Coimbatore", 11.02, 76.96), ("Madurai", 9.93, 78.12), ("Tiruchirappalli", 10.79, 78.70), ("Salem", 11.66, 78.15), ("Tirunelveli", 8.73, 77.70), ("Thoothukudi", 8.76, 78.13), ("Vellore", 12.92, 79.13), ("Erode", 11.34, 77.72), ("Kanyakumari", 8.18, 77.43)]),
    "Telangana": (100, [("Hyderabad", 17.39, 78.49), ("Warangal", 17.97, 79.59), ("Nizamabad", 18.67, 78.09), ("Karimnagar", 18.44, 79.13), ("Khammam", 17.25, 80.15), ("Medchal-Malkajgiri", 17.54, 78.57), ("Rangareddy", 17.25, 78.15)]),
    "Tripura": (60, [("West Tripura", 23.83, 91.28), ("Dhalai", 23.93, 91.85), ("Unakoti", 24.33, 92.00), ("Gomati", 23.53, 91.49)]),
    "Uttar Pradesh": (210, [("Lucknow", 26.85, 80.95), ("Kanpur Nagar", 26.45, 80.35), ("Varanasi", 25.32, 82.97), ("Agra", 27.18, 78.01), ("Prayagraj", 25.43, 81.85), ("Ghaziabad", 28.67, 77.45), ("Gautam Buddha Nagar", 28.54, 77.39), ("Meerut", 28.98, 77.71), ("Gorakhpur", 26.76, 83.37), ("Bareilly", 28.37, 79.43), ("Moradabad", 28.84, 78.78), ("Jhansi", 25.45, 78.57), ("Muzaffarnagar", 29.47, 77.70), ("Aligarh", 27.88, 78.08)]),
    "Uttarakhand": (95, [("Dehradun", 30.32, 78.03), ("Haridwar", 29.95, 78.16), ("Nainital", 29.39, 79.45), ("Udham Singh Nagar", 28.98, 79.40), ("Almora", 29.60, 79.66), ("Chamoli", 30.40, 79.32)]),
    "West Bengal": (160, [("Kolkata", 22.57, 88.36), ("Howrah", 22.59, 88.31), ("Paschim Bardhaman", 23.68, 86.98), ("Siliguri (Darjeeling)", 26.72, 88.43), ("Purba Medinipur", 22.06, 88.06), ("Malda", 25.01, 88.14), ("Murshidabad", 24.10, 88.25), ("North 24 Parganas", 22.72, 88.48), ("Purba Bardhaman", 23.23, 87.86)]),
    # ---------------- 8 UNION TERRITORIES ----------------
    "Andaman and Nicobar Islands": (30, [("South Andaman", 11.62, 92.73), ("North and Middle Andaman", 12.88, 92.93), ("Nicobar", 9.17, 92.76)]),
    "Chandigarh": (110, [("Chandigarh", 30.73, 76.78)]),
    "Dadra and Nagar Haveli and Daman and Diu": (80, [("Dadra and Nagar Haveli", 20.27, 73.02), ("Daman", 20.41, 72.83), ("Diu", 20.71, 70.98)]),
    "Delhi": (230, [("Central Delhi", 28.64, 77.22), ("New Delhi", 28.61, 77.21), ("North Delhi", 28.71, 77.20), ("South Delhi", 28.52, 77.22), ("East Delhi", 28.63, 77.30), ("West Delhi", 28.65, 77.07), ("North West Delhi", 28.73, 77.10), ("South West Delhi", 28.58, 77.03), ("Shahdara", 28.67, 77.29)]),
    "Jammu and Kashmir": (80, [("Srinagar", 34.08, 74.80), ("Jammu", 32.73, 74.86), ("Anantnag", 33.73, 75.15), ("Baramulla", 34.20, 74.34), ("Kathua", 32.37, 75.52), ("Udhampur", 32.92, 75.14)]),
    "Ladakh": (30, [("Leh", 34.16, 77.58), ("Kargil", 34.56, 76.13)]),
    "Lakshadweep": (35, [("Lakshadweep", 10.57, 72.64)]),
    "Puducherry": (70, [("Puducherry", 11.93, 79.83), ("Karaikal", 10.92, 79.84), ("Mahe", 11.70, 75.54), ("Yanam", 16.73, 82.22)]),
}

# City names used in the popular Kaggle "city_day.csv" file (it has no State column)
CITY_ALIASES = {
    "Ahmedabad": "Gujarat", "Aizawl": "Mizoram", "Amaravati": "Andhra Pradesh", "Amritsar": "Punjab",
    "Bengaluru": "Karnataka", "Bhopal": "Madhya Pradesh", "Brajrajnagar": "Odisha", "Chandigarh": "Chandigarh",
    "Chennai": "Tamil Nadu", "Coimbatore": "Tamil Nadu", "Delhi": "Delhi", "Ernakulam": "Kerala",
    "Gurugram": "Haryana", "Guwahati": "Assam", "Hyderabad": "Telangana", "Jaipur": "Rajasthan",
    "Jorapokhar": "Jharkhand", "Kochi": "Kerala", "Kolkata": "West Bengal", "Lucknow": "Uttar Pradesh",
    "Mumbai": "Maharashtra", "Patna": "Bihar", "Shillong": "Meghalaya", "Talcher": "Odisha",
    "Thiruvananthapuram": "Kerala", "Visakhapatnam": "Andhra Pradesh",
}
# Coordinates for those alias cities (when they are not in the list above)
EXTRA_COORDS = {
    "Amaravati": (16.51, 80.52), "Aizawl": (23.73, 92.72), "Brajrajnagar": (21.82, 83.92), "Delhi": (28.61, 77.21),
    "Bengaluru": (12.97, 77.59), "Guwahati": (26.14, 91.74), "Jorapokhar": (23.71, 86.41), "Kochi": (9.93, 76.27),
    "Shillong": (25.58, 91.89), "Talcher": (20.95, 85.22), "Gurugram": (28.46, 77.03), "Ernakulam": (9.98, 76.28),
    "Amritsar": (31.63, 74.87), "Lucknow": (26.85, 80.95), "Patna": (25.59, 85.14),
}

COORDS = {(s, d): (lat, lon) for s, (_, ds) in STATES.items() for d, lat, lon in ds}
_DISTRICT_TO_STATE = {}
for _s, (_, _ds) in STATES.items():
    for _d, _, _ in _ds:
        _DISTRICT_TO_STATE.setdefault(_d, _s)


def guess_state(name):
    return CITY_ALIASES.get(name) or _DISTRICT_TO_STATE.get(name) or "Other"


def coords_for(state, district):
    return COORDS.get((state, district)) or EXTRA_COORDS.get(district)

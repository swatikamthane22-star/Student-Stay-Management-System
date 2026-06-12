from database import admins, buildings, rooms, students
from werkzeug.security import generate_password_hash

def seed_data():
    # 1. Clear existing data (Optional - use with caution!)
    print("Cleaning database...")
    admins.delete_many({})
    buildings.delete_many({})
    rooms.delete_many({})
    students.delete_many({})

    # 2. Create Admin
    print("Seeding Admins...")
    admins.insert_one({
        "username": "admin01",
        "password": generate_password_hash("admin123"),
        "role": "superadmin"
    })

    # 3. Create Buildings
    print("Seeding Buildings...")
    buildings_list = [
        {"name": "North Hall", "location": "Main Campus", "total_rooms": 10},
        {"name": "West Wing", "location": "South Campus", "total_rooms": 5}
    ]
    buildings.insert_many(buildings_list)

    # 4. Create Rooms
    print("Seeding Rooms...")
    sample_rooms = [
        {
            "room_number": "N-101",
            "building": "North Hall",
            "room_type": "2-bed",
            "gender_type": "Male",
            "capacity": 2,
            "occupancy_count": 0,
            "price": 1200
        },
        {
            "room_number": "N-102",
            "building": "North Hall",
            "room_type": "2-bed",
            "gender_type": "Female",
            "capacity": 2,
            "occupancy_count": 0,
            "price": 1200
        },
        {
            "room_number": "W-201",
            "building": "West Wing",
            "room_type": "3-bed",
            "gender_type": "Female",
            "capacity": 3,
            "occupancy_count": 0,
            "price": 1500
        }
    ]
    rooms.insert_many(sample_rooms)

    # 5. Create a Test Student
    print("Seeding Students...")
    students.insert_one({
        "student_id": "STU2026",
        "name": "Alex Johnson",
        "password": generate_password_hash("pass123"),
        "gender": "Male",
        "wallet_balance": 500.0,
        "email": "alex@university.edu"
    })

    print("✅ Database successfully seeded!")

if __name__ == "__main__":
    seed_data()
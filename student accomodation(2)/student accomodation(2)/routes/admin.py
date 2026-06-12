from flask import Blueprint, request, redirect, url_for, flash
from database import rooms, requests as room_requests, students, payments
from bson.objectid import ObjectId

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/approve_request/<request_id>', methods=['POST'])
def approve_request(request_id):
    selected_room_id = request.form.get('room_id')
    
    # 1. Validation: Ensure a room was actually selected in the dropdown
    if not selected_room_id:
        flash("Please select a room before approving.", "warning")
        return redirect(url_for('admin.admin_panel'))

    # 2. Fetch details and handle potential missing data
    try:
        req = room_requests.find_one({"_id": ObjectId(request_id)})
        room = rooms.find_one({"_id": ObjectId(selected_room_id)})
        
        if not req or not room:
            flash("Request or Room not found.", "danger")
            return redirect(url_for('admin.admin_panel'))

        student = students.find_one({"student_id": req['student_id']})
        if not student:
            flash("Student record not found.", "danger")
            return redirect(url_for('admin.admin_panel'))

        # 3. Check Wallet (Security Double Check)
        if student.get('wallet_balance', 0) < room['price']:
            flash(f"Approval failed: {student['student_id']} has insufficient balance.", "danger")
            return redirect(url_for('admin.admin_panel'))

        # 4. Process Transaction
        # Deduct Money
        new_balance = student['wallet_balance'] - room['price']
        students.update_one({"student_id": student['student_id']}, {"$set": {"wallet_balance": new_balance}})
        
        # Update Room Occupancy
        rooms.update_one({"_id": ObjectId(selected_room_id)}, {"$inc": {"occupancy_count": 1}})
        
        # Update Request Status
        room_requests.update_one({"_id": ObjectId(request_id)}, {"$set": {
            "status": "Approved", 
            "assigned_room": room['room_number']
        }})
        
        # Create Payment Record
        payments.insert_one({
            "student_id": student['student_id'],
            "amount": room['price'],
            "room_number": room['room_number'],
            "status": "Success",
            "type": "Accommodation Fee"
        })

        flash(f"Room {room['room_number']} successfully assigned to {student['student_id']}", "success")
        
    except Exception as e:
        flash(f"An error occurred: {str(e)}", "danger")
        
    return redirect(url_for('admin.admin_panel'))
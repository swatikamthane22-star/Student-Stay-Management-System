from flask import Blueprint, request, redirect, url_for, session, flash
# Make sure to import your collections from your database file
from database import students, payments 

@student_bp.route('/process_topup', methods=['POST'])
def process_topup():
    # 1. Session Check: Ensure user is logged in
    if 'student_id' not in session:
        return redirect('/') 

    # 2. Input Validation: Check if amount is a valid positive number
    amount_raw = request.form.get('amount')
    
    try:
        if not amount_raw:
            raise ValueError
        amount_to_add = float(amount_raw)
        if amount_to_add <= 0:
            raise ValueError
    except ValueError:
        flash("Please enter a valid positive amount.", "danger")
        return redirect(url_for('student.dashboard'))

    student_id = session['student_id']

    # 3. Database Update: Use $inc for atomic balance update
    # We round to 2 decimal places to keep currency clean
    update_result = students.update_one(
        {"student_id": student_id},
        {"$inc": {"wallet_balance": round(amount_to_add, 2)}}
    )

    # 4. Record Transaction: Logging for the student dashboard
    if update_result.modified_count > 0:
        payments.insert_one({
            "student_id": student_id,
            "amount": round(amount_to_add, 2),
            "type": "Top-Up",
            "status": "Completed",
            "date": "2026-01-30" # You can use datetime.now() here
        })
        flash(f"Successfully added ${amount_to_add:.2f} to your wallet!", "success")
    else:
        flash("Failed to update wallet. Student record not found.", "danger")

    return redirect(url_for('student.dashboard'))
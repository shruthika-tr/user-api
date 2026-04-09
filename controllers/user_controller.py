# USER CONTROLLER

from flask import request, jsonify
from models.db import get_db_connection


# -------------------------
# CREATE USER
# -------------------------
def create_user_controller():

    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    # DUPLICATE EMAIL CHECK
    cur.execute("SELECT id FROM users WHERE email=%s",(data["email"],))
    if cur.fetchone():
        return jsonify({"error":"User exists"}),400

    # GENERATE EMPLOYEE ID
    cur.execute("SELECT employee_id FROM users ORDER BY id DESC LIMIT 1")
    last = cur.fetchone()

    if last:
        last_id = int(last[0][3:])
        emp_id = f"EMP{last_id+1:04d}"
    else:
        emp_id = "EMP0001"

    # INSERT USER
    cur.execute("""
    INSERT INTO users
    (employee_id,first_name,last_name,date_of_birth,email,department_id)
    VALUES (%s,%s,%s,%s,%s,%s)
    """,(
        emp_id,
        data["first_name"],
        data["last_name"],
        data["date_of_birth"],
        data["email"],
        data["department_id"]
    ))

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"User created","employee_id":emp_id})


# -------------------------
# GET ALL USERS
# -------------------------
def get_users_controller():

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT u.id,u.employee_id,u.first_name,u.last_name,
           u.date_of_birth,u.email,d.name
    FROM users u
    LEFT JOIN departments d
    ON u.department_id=d.id
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    result = []

    for r in rows:
        result.append({
            "id":r[0],
            "employee_id":r[1],
            "first_name":r[2],
            "last_name":r[3],
            "date_of_birth":str(r[4]),
            "email":r[5],
            "department":r[6]
        })

    return jsonify(result)


# -------------------------
# GET USER BY ID
# -------------------------
def get_user_by_id_controller(id):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT u.id,u.employee_id,u.first_name,u.last_name,
           u.date_of_birth,u.email,d.name
    FROM users u
    LEFT JOIN departments d
    ON u.department_id=d.id
    WHERE u.id=%s
    """,(id,))

    user = cur.fetchone()

    cur.close()
    conn.close()

    if not user:
        return jsonify({"error":"User not found"}),404

    return jsonify({
        "id":user[0],
        "employee_id":user[1],
        "first_name":user[2],
        "last_name":user[3],
        "date_of_birth":str(user[4]),
        "email":user[5],
        "department":user[6]
    })


# -------------------------
# UPDATE USER
# -------------------------
def update_user_controller(id):

    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    # CHECK USER EXISTS
    cur.execute("SELECT id FROM users WHERE id=%s",(id,))
    if not cur.fetchone():
        return jsonify({"error":"User not found"}),404

    # UPDATE
    cur.execute("""
    UPDATE users
    SET first_name=%s,
        last_name=%s,
        date_of_birth=%s,
        department_id=%s
    WHERE id=%s
    """,(
        data["first_name"],
        data["last_name"],
        data["date_of_birth"],
        data["department_id"],
        id
    ))

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"User updated"})


# -------------------------
# DELETE USER
# -------------------------
def delete_user_controller(id):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id FROM users WHERE id=%s",(id,))
    if not cur.fetchone():
        return jsonify({"error":"User not found"}),404

    cur.execute("DELETE FROM users WHERE id=%s",(id,))

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"User deleted"})
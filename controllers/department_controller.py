# DEPARTMENT CONTROLLER

from flask import request, jsonify
from models.db import get_db_connection


# CREATE DEPARTMENT
def create_department():

    data = request.get_json()

    if not data or not data.get("name"):
        return jsonify({"error":"Department name required"}),400

    conn = get_db_connection()
    cur = conn.cursor()

    # duplicate check
    cur.execute("SELECT id FROM departments WHERE name=%s",(data["name"],))
    if cur.fetchone():
        return jsonify({"error":"Department already exists"}),400

    cur.execute(
        "INSERT INTO departments (name) VALUES (%s)",
        (data["name"],)
    )

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"Department created"})


# GET ALL
def get_departments():

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id,name FROM departments")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {"id":r[0],"name":r[1]} for r in rows
    ])


# GET BY ID
def get_department(id):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id,name FROM departments WHERE id=%s",
        (id,)
    )

    dept = cur.fetchone()

    cur.close()
    conn.close()

    if not dept:
        return jsonify({"error":"Department not found"}),404

    return jsonify({"id":dept[0],"name":dept[1]})


# UPDATE
def update_department(id):

    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id FROM departments WHERE id=%s",(id,))
    if not cur.fetchone():
        return jsonify({"error":"Department not found"}),404

    cur.execute(
        "UPDATE departments SET name=%s WHERE id=%s",
        (data["name"],id)
    )

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"Department updated"})


# DELETE
def delete_department(id):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id FROM departments WHERE id=%s",(id,))
    if not cur.fetchone():
        return jsonify({"error":"Department not found"}),404

    cur.execute("DELETE FROM departments WHERE id=%s",(id,))

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message":"Department deleted"})
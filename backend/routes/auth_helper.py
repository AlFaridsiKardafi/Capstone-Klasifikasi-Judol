from flask import request, jsonify

def admin_only():

    role = request.headers.get("Role")

    if role != "admin":

        return jsonify({
            "message": "Akses ditolak. Hanya admin."
        }), 403

    return None
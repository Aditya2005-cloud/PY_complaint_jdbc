from flask import Flask, request, jsonify

from ComplaintException import ComplaintException
from ComplaintServiceImpl import ComplaintServiceImpl

app = Flask(__name__)
service = ComplaintServiceImpl()


def generate_complaint_help(product):
    product_name = (product or "").strip()
    if not product_name:
        return "Please provide the product name and explain the issue clearly."

    return (
        f"For your {product_name} complaint, include the purchase date, "
        "problem details, troubleshooting already tried, and the resolution you want."
    )


def load_dummy():
    try:
        service.add_complaint({
            "name": "John",
            "product": "Mobile",
            "issue": "Battery issue"
        })
    except Exception:
        pass


load_dummy()


# CREATE
@app.route('/complaint', methods=['POST'])
def create():
    try:
        data = request.get_json() or {}
        service.add_complaint(data)
        return jsonify({"message": "Complaint added"}), 201
    except (ComplaintException, KeyError) as exc:
        return jsonify({"error": str(exc)}), 400


# READ
@app.route('/complaints', methods=['GET'])
def get_all():
    data = service.get_all_complaints()
    return jsonify(data)


# UPDATE
@app.route('/complaint/<int:id>', methods=['PUT'])
def update(id):
    try:
        status = (request.get_json() or {})["status"]
        service.update_status(id, status)
        return jsonify({"message": "Updated"})
    except ComplaintException as exc:
        return jsonify({"error": str(exc)}), 404
    except KeyError:
        return jsonify({"error": "status is required"}), 400


# DELETE
@app.route('/complaint/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        service.delete_complaint(id)
        return jsonify({"message": "Deleted"})
    except ComplaintException as exc:
        return jsonify({"error": str(exc)}), 404


# AI HELP
@app.route('/ai-help/<product>', methods=['GET'])
def ai_help(product):
    result = generate_complaint_help(product)
    return jsonify({"ai_suggestion": result})


if __name__ == "__main__":
    app.run(debug=True)

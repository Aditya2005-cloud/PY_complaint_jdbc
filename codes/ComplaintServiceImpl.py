from ComplaintException import ComplaintException
from ComplaintService import ComplaintService
from db import get_connection


class ComplaintServiceImpl(ComplaintService):

    def add_complaint(self, complaint):
        required_fields = ("name", "product", "issue")
        missing_fields = [field for field in required_fields if not complaint.get(field)]
        if missing_fields:
            raise ComplaintException(
                f"Missing required field(s): {', '.join(missing_fields)}"
            )

        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO complaints (name, product, issue, status) VALUES (:1, :2, :3, :4)",
            (complaint['name'], complaint['product'], complaint['issue'], "OPEN")
        )
        
        conn.commit()
        conn.close()

    def get_all_complaints(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM complaints")
        columns = [col[0].lower() for col in cursor.description]
        rows = cursor.fetchall()
        data = [dict(zip(columns, row)) for row in rows]
        
        conn.close()
        return data

    def update_status(self, complaint_id, status):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "UPDATE complaints SET status=:1 WHERE id=:2",
            (status, complaint_id)
        )
        
        if cursor.rowcount == 0:
            conn.close()
            raise ComplaintException("Complaint not found")
        
        conn.commit()
        conn.close()

    def delete_complaint(self, complaint_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "DELETE FROM complaints WHERE id=:1",
            (complaint_id,)
        )
        
        if cursor.rowcount == 0:
            conn.close()
            raise ComplaintException("Complaint not found")
        
        conn.commit()
        conn.close()

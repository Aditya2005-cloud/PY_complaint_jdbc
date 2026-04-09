from ComplaintServiceImpl import ComplaintServiceImpl

service = ComplaintServiceImpl()


def generate_complaint_help(product):
    product_name = (product or "").strip()
    if not product_name:
        return "Please provide the product name and explain the issue clearly."

    return (
        f"For your {product_name} complaint, include the purchase date, "
        "problem details, troubleshooting already tried, and the resolution you want."
    )

def dashboard():
    while True:
        print("\n1. Add Complaint")
        print("2. View Complaints")
        print("3. Update Status")
        print("4. Delete Complaint")
        print("5. AI Help")
        print("6. Exit")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        match choice:
            case 1:
                name = input("Name: ")
                product = input("Product: ")
                issue = input("Issue: ")
                
                service.add_complaint({
                    "name": name,
                    "product": product,
                    "issue": issue
                })
                print("Complaint added successfully")

            case 2:
                data = service.get_all_complaints()
                if not data:
                    print("No complaints found")
                else:
                    for d in data:
                        print(d)

            case 3:
                try:
                    cid = int(input("ID: "))
                    status = input("Status: ")
                    service.update_status(cid, status)
                    print("Status updated")
                except Exception as e:
                    print("Error:", e)

            case 4:
                try:
                    cid = int(input("ID: "))
                    service.delete_complaint(cid)
                    print("Complaint deleted")
                except Exception as e:
                    print("Error:", e)

            case 5:
                product = input("Enter product: ")
                result = generate_complaint_help(product)
                print("AI Suggestion:", result)

            case 6:
                print("Exiting...")
                break

            case _:
                print("Invalid choice")


if __name__ == "__main__":
    dashboard()

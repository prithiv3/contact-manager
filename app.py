
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary contact storage
contacts = []

# Home page - List and search contacts
@app.route("/")
def home():
    search = request.args.get("search", "")

    if search:
        filtered_contacts = [
            contact for contact in contacts
            if search.lower() in contact["name"].lower()
        ]
    else:
        filtered_contacts = contacts

    return render_template(
        "index.html",
        contacts=filtered_contacts,
        search=search,
        total_contacts=len(contacts)
    )

# Add contact
@app.route("/add", methods=["POST"])
def add_contact():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email", "").strip()

    if name and phone:
        contacts.append({
            "id": len(contacts) + 1,
            "name": name,
            "phone": phone,
            "email": email
        })

    return redirect(url_for("home"))

# Delete contact
@app.route("/delete/<int:contact_id>")
def delete_contact(contact_id):
    global contacts

    contacts = [
        contact for contact in contacts
        if contact["id"] != contact_id
    ]

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

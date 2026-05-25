from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import uuid

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///buspass.db'
db = SQLAlchemy(app)

class BusPass(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    route = db.Column(db.String(100), nullable=False)
    pass_type = db.Column(db.String(50), nullable=False)
    booked_at = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/book", methods=["POST"])
def book():
    data = request.json
    existing = BusPass.query.filter_by(email=data['email'], route=data['route']).first()
    if existing:
        return jsonify({"success": False, "message": "⚠️ You already have a pass for this route!"})
    new_pass = BusPass(
        name=data['name'],
        email=data['email'],
        route=data['route'],
        pass_type=data['pass_type']
    )
    db.session.add(new_pass)
    db.session.commit()
    return jsonify({"success": True, "message": "✅ Bus pass booked successfully!", "id": new_pass.id})

@app.route("/passes")
def passes():
    all_passes = BusPass.query.all()
    return jsonify([{
        "id": p.id,
        "name": p.name,
        "email": p.email,
        "route": p.route,
        "pass_type": p.pass_type,
        "booked_at": p.booked_at.strftime("%Y-%m-%d %H:%M")
    } for p in all_passes])

if __name__ == "__main__":
    app.run(debug=True)
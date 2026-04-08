from flask import Flask, request, jsonify
from config import Config
from models import db, bcrypt, User, Note
from flask_migrate import Migrate
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity,
)

app = Flask(__name__)
app.config.from_object(Config)

# INIT
db.init_app(app)
bcrypt.init_app(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)



@app.route("/")
def home():
    return {"message": "API is running"}


@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}

    username = data.get("username")
    password = data.get("password")

    # check if user exists
    if User.query.filter_by(username=username).first():
        return jsonify({"error": "User already exists"}), 400

    user = User(username=username)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created"}), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    user = User.query.filter_by(username=data.get("username")).first()

    if user and user.check_password(data.get("password")):
        token = create_access_token(identity=user.id)
        return jsonify({"token": token}), 200

    return jsonify({"error": "Invalid credentials"}), 401


@app.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    return jsonify({
        "id": user.id,
        "username": user.username
    })


@app.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    user_id = get_jwt_identity()
    data = request.get_json() or {}

    note = Note(
        title=data.get("title"),
        content=data.get("content"),
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({"message": "Note created"}), 201


@app.route("/notes", methods=["GET"])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()

    page = int(request.args.get("page", 1))
    per_page = 5

    notes = Note.query.filter_by(user_id=user_id).paginate(page=page, per_page=per_page)

    result = []

    for note in notes.items:
        result.append({
            "id": note.id,
            "title": note.title,
            "content": note.content
        })

    return jsonify({
        "notes": result,
        "total": notes.total,
        "pages": notes.pages
    })



@app.route("/notes/<int:id>", methods=["PATCH"])
@jwt_required()
def update_note(id):
    user_id = get_jwt_identity()

    note = Note.query.get(id)

    if not note or note.user_id != user_id:
        return jsonify({"error": "Not allowed"}), 403

    data = request.get_json() or {}

    note.title = data.get("title", note.title)
    note.content = data.get("content", note.content)

    db.session.commit()

    return jsonify({"message": "Updated"})


@app.route("/notes/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_note(id):
    user_id = get_jwt_identity()

    note = Note.query.get(id)

    if not note or note.user_id != user_id:
        return jsonify({"error": "Not allowed"}), 403

    db.session.delete(note)
    db.session.commit()

    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True)
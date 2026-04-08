from app import app, db
from models import User, Note

with app.app_context():
    db.drop_all()
    db.create_all()

    # create user
    user = User(username="testuser")
    user.set_password("1234")

    db.session.add(user)
    db.session.commit()

    # create notes
    note1 = Note(title="First Note", content="Hello world", user_id=user.id)
    note2 = Note(title="Second Note", content="Flask is fun", user_id=user.id)

    db.session.add_all([note1, note2])
    db.session.commit()

    print("seeded")
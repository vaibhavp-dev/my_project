from my_project.user.model import User

def create_user(db, user):
    db_user = User(
        name=user.name,
        phone_number=user.phone_number,
        email=user.email
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_all_users(db):
    return db.query(User).all()

def get_user_by_id(db, user_id):
    return db.query(User).filter(User.id == user_id).first()



def update_user(db, user_id, user_data):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None

    db_user.name = user_data.name
    db_user.phone_number = user_data.phone_number
    db_user.email = user_data.email

    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db, user_id):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None

    db.delete(db_user)
    db.commit()
    return db_user
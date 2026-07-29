from sqlalchemy.orm import Session

from backend.database.session import SessionLocal
from backend.database.models.role import Role


def seed_roles(db: Session):

    roles = [
        "CUSTOMER",
        "ADMIN"
    ]

    for role_name in roles:

        exists = db.query(Role).filter(
            Role.name == role_name
        ).first()

        if not exists:
            db.add(
                Role(name=role_name)
            )

    db.commit()


def main():

    db = SessionLocal()

    try:
        seed_roles(db)
        print("Seed executado com sucesso!")

    finally:
        db.close()


if __name__ == "__main__":
    main()

import getpass
import os

from sqlalchemy import select

from database import SessionLocal
from models import User
from security import hash_password


def main() -> None:
    db_host = os.getenv("DB_HOST", "").strip()
    db_name = os.getenv("DB_NAME", "").strip()
    db_username = os.getenv("DB_USERNAME", "").strip()
    db_password = os.getenv("DB_PASSWORD", "")

    if not all([db_host, db_name, db_username, db_password]):
        raise RuntimeError(
            "DB_HOST, DB_NAME, DB_USERNAME, and DB_PASSWORD must be configured."
        )

    if db_host.lower() in {"localhost", "127.0.0.1"}:
        raise RuntimeError(
            "Refusing to create an agent in a local database. "
            "Run this from the production backend environment."
        )

    print(f"Target database: {db_name} on {db_host}")
    confirmation = input('Type "CREATE AGENT" to continue: ').strip()
    if confirmation != "CREATE AGENT":
        print("Cancelled.")
        return

    name = input("Agent name: ").strip()
    email = input("Agent email: ").strip().lower()
    if not name or not email or "@" not in email:
        raise ValueError("Enter a name and a valid email address.")

    password = getpass.getpass("New agent password (12+ characters): ")
    if len(password) < 12:
        raise ValueError("The password must be at least 12 characters.")

    password_confirmation = getpass.getpass("Confirm password: ")
    if password != password_confirmation:
        raise ValueError("Passwords do not match.")

    db = SessionLocal()
    try:
        existing_user = db.scalar(
            select(User).where(User.email == email)
        )
        if existing_user is not None:
            if existing_user.role == "agent":
                print("An agent with that email already exists; no changes made.")
                return
            raise ValueError(
                "That email belongs to an existing non-agent account; no changes made."
            )

        agent = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role="agent",
        )
        db.add(agent)
        db.commit()
        db.refresh(agent)

        print(f"Agent created: {agent.email} (role: {agent.role})")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()

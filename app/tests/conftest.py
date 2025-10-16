import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.connection import Base, get_db
from app.main import app as fastapi_app
from fastapi.testclient import TestClient
from app.models.user import User
from app.services.auth_service import create_access_token
import app.models

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def db(setup_test_database):
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()

@pytest.fixture(scope="function")
def client(db):
    def override_get_db():
        yield db

    fastapi_app.dependency_overrides[get_db] = override_get_db
    with TestClient(fastapi_app) as c:
        yield c
    fastapi_app.dependency_overrides.clear()

@pytest.fixture(scope="function")
def test_user(db):
    from app.models.user import UserCreate
    from app.services.auth_service import create_user
    user_data = UserCreate(
        username="testuser",
        firstname="Test",
        lastname="User",
        dob="1990-01-01",
        email="testuser@example.com",
        password="password",
        user_type="resident"
    )
    user = create_user(db, user_data)
    return user

@pytest.fixture(scope="function")
def admin_user(db):
    from app.models.user import UserCreate
    from app.services.auth_service import create_user
    user_data = UserCreate(
        username="adminuser",
        firstname="Admin",
        lastname="User",
        dob="1980-01-01",
        email="adminuser@example.com",
        password="password",
        user_type="admin"
    )
    user = create_user(db, user_data)
    return user

@pytest.fixture
def auth_headers(test_user: User):
    access_token = create_access_token(data={"sub": test_user.email})
    return {"Authorization": f"Bearer {access_token}"}

@pytest.fixture
def admin_auth_headers(admin_user: User):
    access_token = create_access_token(data={"sub": admin_user.email})
    return {"Authorization": f"Bearer {access_token}"}
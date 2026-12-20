import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
#here we import what we need from our app: app, Base(Model of SQLAlchemy), get_db(also we need dependency which will be overridden)
from app import Base, get_db, app

#Testing database of SQLITE(not a working one):
TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

################################ HERE OUR TESTS ########################################################################
@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    #and here we override our database:
    app.dependency_overrides[get_db] = override_get_db

    yield TestClient(app)

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)

def test_create_book(client):
    response = client.post("/books/",json={'title': 'Clean Code'})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Clean Code"}

def test_get_book(client):
    response = client.get('/books/')
    assert response.status_code == 200
    assert response.json() == [] #it will prove that previous book was deleted







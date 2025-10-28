import pytest
from app import app
import os

@pytest.fixture
def client():
    app.config['TESTING'] = True
    client = app.test_client()
    yield client

def test_index(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Files' in response.data

def test_view_file(client):
    # Create a dummy file to view
    with open('test_file.txt', 'w') as f:
        f.write('hello world')
    response = client.get('/view/test_file.txt')
    assert response.status_code == 200
    assert b'hello world' in response.data
    os.remove('test_file.txt')

def test_view_nonexistent_file(client):
    response = client.get('/view/nonexistent_file.txt')
    assert response.status_code == 404

def test_path_traversal(client):
    response = client.get('/view/../..//etc/passwd')
    assert response.status_code == 403

def test_directories_not_listed(client):
    os.mkdir('test_dir')
    response = client.get('/')
    assert b'test_dir' not in response.data
    os.rmdir('test_dir')

import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from tasks.models import Task

@pytest.mark.django_db
def test_user_can_only_see_their_owntasks():
    # 1. Setup: Create two users
    user_malik = User.objects.create_user(username='malik', password='password123')
    user_hacker = User.objects.create_user(username='hacker', password='password123')

    # 2. Setup: Create a task belonging ONLY to Malik
    Task.objects.create(owner=user_malik, title="Malik's Secret Task")

    # 3. Act: The 'Hacker' logs in via JWT simulation
    client = APIClient()
    client.force_authenticate(user=user_hacker) # This simulates a valid JWT
    
    response = client.get('/api/tasks/')

    # 4. Assert: Status should be 200 OK, but the list should be EMPTY
    assert response.status_code == 200
    assert len(response.data) == 0  # Hacker shouldn't see Malik's task
    
@pytest.mark.django_db
def test_malik_can_see_his_own_task():
    user_malik = User.objects.create_user(username='malik_admin', password='password123')
    Task.objects.create(owner=user_malik, title="Malik's Task")

    client = APIClient()
    client.force_authenticate(user=user_malik)
    
    response = client.get('/api/tasks/')
    
    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]['title'] == "Malik's Task"
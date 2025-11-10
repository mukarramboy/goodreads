from django.test import TestCase
from django.urls import reverse
from users.models import CustomUser
from django.contrib.auth import get_user



class RegistrationTestCase(TestCase):
    def test_create_user(self):
        # This is a placeholder for the registration test
        self.client.post(
            reverse('users:register'), 
            {
                'username': 'testuser', 
                'password': 'password123',
            }
        )
        user_count = CustomUser.objects.count()
        user = CustomUser.objects.get(username='testuser')
        self.assertEqual(user_count, 1)
        self.assertEqual(user.username, 'testuser')
        self.assertNotEqual(user.password, 'password123')  # Password should be hashed
        self.assertEqual(user.check_password('password123'), True)

    def test_required_fields(self):
        response = self.client.post(
            reverse('users:register'),
            {
                'first_name': 'Test',
               'email': 'test@example.com',
            }
        )
        form = response.context.get('form')
        user_count = CustomUser.objects.count()
        self.assertEqual(user_count, 0)
        self.assertFormError(form, 'username', 'This field is required.')
        self.assertFormError(form, 'password', 'This field is required.')

    def test_invalid_email(self):
        response = self.client.post(
            reverse('users:register'),
            {
                'username': 'validuser',
                'email': 'invalidemail',
                'password': 'password123'
            }
        )
        form = response.context.get('form')
        user_count = CustomUser.objects.count()
        self.assertEqual(user_count, 0)
        self.assertTrue(form.errors)
        self.assertFormError(form, 'email', 'Enter a valid email address.')

    def test_unique_username(self):
        user = CustomUser.objects.create_user(username='testuser', password='password123')
        user.set_password('password123')
        user.save()
        response = self.client.post(
            reverse('users:register'),
            {
                'username': 'testuser',
                'email': 'test@example.com',
                'password': 'password123'
            }
        )
        form = response.context.get('form')
        user_count = CustomUser.objects.count()
        self.assertEqual(user_count, 1)
        self.assertTrue(form.errors)
        self.assertFormError(form, 'username', 'A user with that username already exists.')


class LoginTestCase(TestCase):
    def setUp(self):
        db_user = CustomUser.objects.create_user(username='testuser', password='password123')
        db_user.set_password('password123')
        db_user.save()

    def test_login_success(self):
        self.client.post(
            reverse('users:login'),
            {
                'username': 'testuser',
                'password': 'password123'
            }
        )
        user = get_user(self.client)

        self.assertTrue(user.is_authenticated)

    def test_login_failure(self):
        self.client.post(
            reverse('users:login'),
            data = {
                "username":"nousername",
                "password":"password123"
            }
        )

        user = get_user(self.client)

        self.assertFalse(user.is_authenticated)

        self.client.post(
            reverse('users:login'),
            data = {
                "username":"testuser",
                "password":"password12"
            }
        )

        user = get_user(self.client)

        self.assertFalse(user.is_authenticated)

class ProfileTestCase(TestCase):
    def setUp(self):
        db_user = CustomUser.objects.create_user(username='testuser', password='password123')
        db_user.set_password('password123')
        db_user.save()

    def test_profile_access_authenticated(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'testuser')

    def test_profile_access_unauthenticated(self):
        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('users:login')+'?next='+reverse('users:profile'))

class EditProfileTestCase(TestCase):
    def setUp(self):
        self.db_user = CustomUser.objects.create_user(username='testuser', password='password123', first_name='OldName')
        self.db_user.set_password('password123')
        self.db_user.save()

    def test_edit_profile_success(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.post(
            reverse('users:edit_profile'),
            {
                "username": 'testuser',
                'first_name': 'NewName'
                
            }
        )
        self.assertRedirects(response, reverse('users:profile'))
        self.db_user.refresh_from_db()
        self.assertEqual(self.db_user.first_name, 'NewName')
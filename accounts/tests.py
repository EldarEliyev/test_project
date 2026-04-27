from django.test import TestCase
from django.contrib.auth.models import User
from.models import Profile


class UserProfileIntegrationTest(TestCase):

    def test_user_creation_creates_profile_automatically(self):
        user = User.objects.create_user(username="eldar_test",  password="password123")

        profile_exists = Profile.objects.filter(user=user).exists()

        self.assertTrue(profile_exists)

        profile = Profile.objects.get(user=user)
        self.assertEqual(profile.user.username,  "eldar_test")



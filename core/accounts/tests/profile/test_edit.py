from django.test import TestCase
from common.tests.factories import accounts_factories as f
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class EditProfileTests(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test EditProfile view.
    """  
    url_name = "accounts:edit-profile"
    valid_data = {
        "first_name": "mohammadreza",
        "last_name": "admadi",
    }
    
    @classmethod
    def setUpTestData(cls):
        cls.user = f.create_test_user()
        
        cls.profile = cls.user.profile
        
    def test_users_can_edit_profile(self):
        """
        Test users can edit their profile.
        """
        self.client.force_login(self.user)
        
        response = self.client.post(
            self.get_url(),
            self.valid_data
        )
            
        self.assertEqual(response.status_code, 302)
        
        self.profile.refresh_from_db()
        
        self.assertEqual(
            self.profile.first_name,
            self.valid_data["first_name"]
        )
        
        self.assertEqual(
            self.profile.last_name,
            self.valid_data["last_name"]
        )
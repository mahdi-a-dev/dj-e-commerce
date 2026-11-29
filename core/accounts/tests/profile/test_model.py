from django.test import TestCase
from common.tests.factories import accounts_factories as f
from accounts.models import Profile


class TestProfileModel(TestCase):
    """
    Test profile model.
    """
    def setUp(self):
        self.user = f.create_test_user()
        
        self.profile = self.user.profile
        
        self.profile.first_name = "mohammadreza"
        self.profile.last_name = "ahmadi"
        
        self.profile.save(update_fields=["first_name", "last_name"])
    
    def test_profile_model_entry(self):
        """
        Test profile model data insertion/types/field attributes
        """
        data = self.profile
        self.assertTrue(isinstance(data, Profile))
        
        data_str = f"{data.first_name}-{data.last_name}"
        self.assertEqual(str(data), data_str)

        
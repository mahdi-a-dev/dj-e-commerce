from django.test import TestCase
from django.urls import reverse
from accounts.models import Address
from common.tests.factories import accounts_factories as f
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class DeleteAddressTests(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test DeleteAddress view.
    """
    url_name = "accounts:delete"
    
    expected_get_status = 200
    expected_post_status = 302
    
    @classmethod
    def setUpTestData(cls):
        cls.user = f.create_test_user()
           
        # The address we use for delete
        cls.address = f.create_test_address(
            user=cls.user
        )
        
        # other user
        cls.other_user = f.create_test_user(
            phone_number="09190000000"
        )
        
        # other address
        cls.other_address = f.create_test_address(
            user=cls.other_user,
            title="Work"
        )
          
    def get_url_kwargs(self):
        return {"pk": self.address.pk}
        
    def test_user_can_delete_address(self):
        """
        Test users can delete thier addresses.
        """
        self.client.force_login(self.user)
        
        response = self.client.post(
            self.get_url()
        )
            
        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Address.objects.filter(
                pk=self.address.pk
            ).exists()
        )
        
    def test_user_cannot_delete_other_users_address(self):
        """
        Test user cannot delete other users address.
        """
        self.client.force_login(self.user)
        
        response = self.client.post(
            reverse(
                self.url_name,
                kwargs={"pk": self.other_address.pk}
            )
        )
        
        self.assertEqual(response.status_code, 404)
        
        self.assertTrue(
            Address.objects.filter(
                user=self.other_user,
                title=self.other_address.title
            ).exists()
        )
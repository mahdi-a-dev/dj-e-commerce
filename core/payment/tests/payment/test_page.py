from django.test import TestCase
from payment.models import Payment
from orders.models import Order
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of, 
    payment_factories as pf 
)
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class TestPaymentPageView(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test payment page view.
    """
    url_name = "payment:page"
    
    expected_get_status = 200
    expected_post_status = 302

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
     
        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address
            
        )
        
        cls.payment = pf.create_test_payment(
            order=cls.order
        )

    def get_url_kwargs(self):
        return {"order_key": self.order.order_key}

    def get_valid_data(self):
        return {
            "status": "success",
            "payment_id": self.payment.pk
        }

    def test_authenticated_get(self):
        """
        Test authenticated user GET request.
        """
        self.client.force_login(self.user)
        
        response = self.client.get(
            self.get_url()
        )
        
        self.assertEqual(response.status_code, 200)
        
        payment = Payment.objects.get(
            order=self.order
        )
                
        self.assertEqual(
            response.context["form"]["payment_id"].value(),
            payment.pk
        )
    
    def test_authenticated_post_success(self):
        """
        Test authenticated user success payment with POST request.
        """     
        self.client.force_login(self.user)
        
        response = self.client.post(
            self.get_url(),
            self.get_valid_data()
        )
        
        self.assertEqual(response.status_code, 302)
        
        self.payment.refresh_from_db()
        self.order.refresh_from_db()
        
        self.assertEqual(
            self.payment.status,
            Payment.Status.SUCCESS
        )
        
        self.assertEqual(
            self.order.status,
            Order.Status.PROCESSING
        )
    
    def test_authenticated_post_failed(self):
        """
        Test authenticated user failed payment with POST request.
        """ 
        self.client.force_login(self.user)
        
        data = self.get_valid_data()
        data["status"] = "failed"
        
        response = self.client.post(
            self.get_url(),
            data
        )
        
        self.assertEqual(response.status_code, 302)
        
        self.payment.refresh_from_db()
        self.order.refresh_from_db()
        
        self.assertEqual(
            self.payment.status,
            Payment.Status.FAILED
        )

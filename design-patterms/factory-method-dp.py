from abc import ABC, abstractmethod


# Product
class PaymentGateway(ABC):

    @abstractmethod
    def initialise(self):
        pass


# Concrete Products
class StripePaymentGateway(PaymentGateway):

    def initialise(self):
        return "Stripe PG initialised"


class HdfcPaymentGateway(PaymentGateway):

    def initialise(self):
        return "HDFC PG initialised"


# Creator
class PaymentGatewayFactory(ABC):

    @abstractmethod
    def create_pg(self) -> PaymentGateway:
        pass

    def process_payment(self):
        payment_gateway = self.create_pg()
        return payment_gateway.initialise()


# Concrete Creators
class StripePgFactory(PaymentGatewayFactory):

    def create_pg(self) -> PaymentGateway:
        return StripePaymentGateway()


class HdfcPgFactory(PaymentGatewayFactory):

    def create_pg(self) -> PaymentGateway:
        return HdfcPaymentGateway()


# Client
stripe_factory = StripePgFactory()
print(stripe_factory.process_payment())

hdfc_factory = HdfcPgFactory()
print(hdfc_factory.process_payment())
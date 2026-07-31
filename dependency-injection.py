# constructor dependency injection
from abc import ABC


class EmailService:
    def send(self) -> str:
        return "sending mail to user"


class UserAuth:

    def __init__(self, email_service):
        self.email_service = email_service

    def authenticate(self):
        return self.email_service.send()

email = EmailService()
user = UserAuth(email)
print(f"user: {user.authenticate()}")


# setter dependency injectionb


class UserAuth:
    def __init__(self):
        self.dependency = {}

    def set_dependency(self, name: str, dependency: object):
        self.dependency[name] = dependency

    def get_dependency(self, name: str) -> object:
        return self.dependency.get(name)


    def send_email(self, dependency_name: str):
        if dependency_name not in self.dependency:
            raise ValueError(f"dependency {dependency_name} does not exist")
        return self.dependency[dependency_name].send()


# interface dependency injection



class UserAuthAbstract(ABC):

    def send_notification(self):
        pass




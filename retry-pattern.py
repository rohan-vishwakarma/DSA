import _stat
from time import time, sleep


class BankServerBusyException(Exception):
    pass

class MaxRetriesException(Exception):
    pass


class BankServer:
    _store = {
        "1": {"name": "rohan", "balance": 5000},
        "2": {"name": "radha", "balance": 10000},
    }
    _count = 1

    def balance(self, user_id: int):
        if self._count == 1:
            self._count = 0
            raise BankServerBusyException("Server is busy, please try again after sometime")
        return self._store.get(str(user_id), {})



class Users:


    def __init__(self, bank_server: BankServer):
        self.bank_server = bank_server
        self.max_reties = 3
        self.retries = 0

    _store = {
        "1": {"name": "rohan"},
        "2": {"name": "radha"},
    }

    def get_all(self):
        return self._store

    def get(self, user_id: int):
        return self._store.get(str(user_id), {})

    def get_balance(self, user_id: int, retries=0):
        try:
            return self.bank_server.balance(user_id)
        except BankServerBusyException as e:
            if retries >= self.max_reties:
                raise MaxRetriesException("Max retries exceeded")
            print(f"Retry {retries + 1}/{self.max_reties}...")
            sleep(2)
            return self.get_balance(user_id, retries+1)


server = BankServer()
user = Users(server)
print("user: ",user.get(1))
print("balance: ", user.get_balance(1))
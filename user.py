import hashlib


class User:
    def __init__(self, username: str, password: str, hashed: bool = False):
        self.username = username
        self.password = password if hashed else self._hash(password)

    @staticmethod
    def _hash(value: str) -> str:
        return hashlib.sha256(value.encode()).hexdigest()

    def validate_password(self, raw_password: str) -> bool:
        return self.password == self._hash(raw_password)

    def __repr__(self):
        return f"User(username={self.username})"

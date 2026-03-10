class User:
    def __init__(self, id ,name , email, password_hash, role, created, updated):
        self.id = id
        self.name = name
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.created_at = created
        self.updated_at = updated


    def password_check(self, password):
        if password != self.password_hash:
            return False
        else:
            return True
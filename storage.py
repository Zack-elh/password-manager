import json
import os
from cryptography.fernet import Fernet
import hashlib
import base64

class PasswordStorage:
    def __init__(self, master_password):
        self.filename = "passwords.json"
        self.key = self._generate_key(master_password)
        self.cipher = Fernet(self.key)
    
    def _generate_key(self, master_password):
        return base64.urlsafe_b64encode(hashlib.sha256(master_password.encode()).digest()[:32])
    
    def save_password(self, service, username, password):
        data = self._load_data()
        encrypted_password = self.cipher.encrypt(password.encode()).decode()
        data[service] = {
            "username": username,
            "password": encrypted_password
        }
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"✓ Password saved for {service}")
    
    def get_password(self, service):
        data = self._load_data()
        if service not in data:
            return None
        encrypted_password = data[service]["password"]
        decrypted_password = self.cipher.decrypt(encrypted_password.encode()).decode()
        return {
            "username": data[service]["username"],
            "password": decrypted_password
        }
    
    def list_services(self):
        data = self._load_data()
        return list(data.keys())
    
    def delete_password(self, service):
        data = self._load_data()
        if service in data:
            del data[service]
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"✓ Deleted password for {service}")
        else:
            print(f"✗ No password found for {service}")
    
    def _load_data(self):
        if not os.path.exists(self.filename):
            return {}
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
import random
import string

class PasswordManager:
    @staticmethod
    def generate(length=12):
        if length < 10:
            raise ValueError("Безопасный пароль должен содержать минимум 10 символов.")
        password = [
            random.choice(string.ascii_lowercase),
            random.choice(string.ascii_uppercase),
            random.choice(string.digits)
        ]
        all_chars = string.ascii_letters + string.digits
        password += [random.choice(all_chars) for _ in range(length - 3)]
        random.shuffle(password)
        return ''.join(password)

    @staticmethod
    def is_secure(password):
        if len(password) < 10:
            return False
        has_lower = any(c in string.ascii_lowercase for c in password)
        has_upper = any(c in string.ascii_uppercase for c in password)
        has_digit = any(c in string.digits for c in password)
        return has_lower and has_upper and has_digit

pm = PasswordManager()
new_pass = pm.generate(12)
print(f"Сгенерированный пароль: {new_pass}")
print(f"Безопасен ли он? {pm.is_secure(new_pass)}")

weak_pass = "qwerty123"
print(f"\nПароль '{weak_pass}' безопасен? {pm.is_secure(weak_pass)}")
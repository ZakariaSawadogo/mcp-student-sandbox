import os

AWS_SECRET_KEY = os.environ.get("AWS_SECRET_KEY")

def connect():
    key = AWS_SECRET_KEY
    if not key:
        raise RuntimeError("Missing AWS_SECRET_KEY in environment")
    # Anahtarı yazdırmayın; sadece son 4 haneyi maskeleyerek gösterin (opsiyonel)
    print(f"Connecting with AWS key: ****{key[-4:]}")

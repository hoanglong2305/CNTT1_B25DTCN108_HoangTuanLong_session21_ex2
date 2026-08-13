from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = "bimat"
ALGORITHM = "HS256"


def create_access_token(data: dict, expires_minutes: int = 30) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student",
    },
    expires_minutes=30,
)

print(token)
print(decode_access_token(token))

# Ba phần của JWT: header, payload, signature
# Payload của JWT không được mã hóa để che giấu dữ liệu vì payload chỉ được mã hóa dạng BASE64URL
# Signature có vai trò bảo toàn tính toàn vẹn và xác thực nguồn gốc
# Nếu người dùng tự sửa trường role trong Payload dữ liệu payload sẽ thay đổi, có thể sẽ gây lỗi nếu chữ kí mới không khớp với signature cũ trên token
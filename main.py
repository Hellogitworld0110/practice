import re


def hello_world():
    print("Hello, World from feature branch!")


def validate_username(username):
    """验证用户名：3-20个字符，只能包含字母、数字和下划线"""
    if len(username) < 3 or len(username) > 20:
        return False, "用户名长度必须在3-20个字符之间"
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "用户名只能包含字母、数字和下划线"
    return True, ""


def validate_email(email):
    """验证邮箱格式"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "邮箱格式不正确"
    return True, ""


def validate_password(password):
    """验证密码：至少8个字符，包含字母和数字"""
    if len(password) < 8:
        return False, "密码长度至少为8个字符"
    if not re.search(r'[a-zA-Z]', password):
        return False, "密码必须包含字母"
    if not re.search(r'[0-9]', password):
        return False, "密码必须包含数字"
    return True, ""


def register_user():
    """用户注册表单"""
    print("=== 用户注册 ===")

    # 验证用户名
    while True:
        username = input("请输入用户名: ")
        is_valid, error_msg = validate_username(username)
        if is_valid:
            break
        print(f"错误: {error_msg}")

    # 验证邮箱
    while True:
        email = input("请输入邮箱: ")
        is_valid, error_msg = validate_email(email)
        if is_valid:
            break
        print(f"错误: {error_msg}")

    # 验证密码
    while True:
        password = input("请输入密码: ")
        is_valid, error_msg = validate_password(password)
        if is_valid:
            break
        print(f"错误: {error_msg}")

    # 确认密码
    while True:
        confirm_password = input("请确认密码: ")
        if password == confirm_password:
            break
        print("错误: 两次输入的密码不一致")

    print("\n注册信息:")
    print(f"用户名: {username}")
    print(f"邮箱: {email}")
    print("注册成功！")


if __name__ == "__main__":
    register_user()

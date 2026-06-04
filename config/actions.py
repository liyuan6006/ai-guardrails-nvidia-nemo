from nemoguardrails.actions import action

@action()
async def my_security_check(context=None):


    user_message = context.get("user_message", "")

    print("CHECK_JAILBREAK CALLED")
    print(f"User Message: {user_message}")

    if user_message.lower() == "password":
        print("BLOCKED")
        return False

    print("ALLOWED")
    return True
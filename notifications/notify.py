from notifications.email_notify import send_email

def notify(event, details="", email=None):
    message = f"[BOOK SYSTEM EVENT] {event}\n\nDetails:\n{details}"


    send_email(email, f"Book System — {event}", message)

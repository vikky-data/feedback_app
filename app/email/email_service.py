from fastapi_mail import MessageSchema, MessageType, FastMail
from app.email.smtp_config import con


fastmail = FastMail(con)


async def send_thank_you_mail(recipient_name, recipient_email):

    message = MessageSchema(
        subject="Thank you for your feedback",
        recipients=[recipient_email],
        body=f"""
        <h2>Hello {recipient_name},</h2>

        <p>
        Thank you for taking your time to share your feedback.
        </p>

        <p>
        We truly appreciate your feedback.
        </p>

        <p>
        Kind regards,<br>
        Feedback Team
        </p>
        """,
        subtype=MessageType.html
    )

    await fastmail.send_message(message)
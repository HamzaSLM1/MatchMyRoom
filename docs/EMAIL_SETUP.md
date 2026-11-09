# Email

Supabase Auth handles account confirmation. Configure the sender and confirmation templates in the Supabase project.

The backend can send like, mutual match and message notifications. Set `RESEND_API_KEY` and `FROM_EMAIL` for Resend, or configure `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME` and `SMTP_PASSWORD` for SMTP. Set `APP_URL` to the frontend URL used in email links. See [email_service.py](../backend/app/email_service.py) for the send path.

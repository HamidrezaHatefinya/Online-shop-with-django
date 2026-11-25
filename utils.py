
import os

from kavenegar import KavenegarAPI
from django.contrib.auth.mixins import UserPassesTestMixin


def send_otp_code(phone, code):
    api_key = os.getenv("KAVENEGAR_API_KEY")

    if not api_key:
        raise ValueError("KAVENEGAR_API_KEY is not configured")

    try:
        api = KavenegarAPI(api_key)

        params = {
            "sender": os.getenv("KAVENEGAR_SENDER"),
            "receptor": phone,
            "message": f"کد تأیید شما: {code}",
        }

        response = api.sms_send(params)
        return response

    except Exception:
        # خطا را در لایه بالاتر مدیریت یا با logging ثبت کنید.
        raise


class IsAdminUserMixin(UserPassesTestMixin):
    def test_func(self):
        return (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        )

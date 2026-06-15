#کاوه نگار
#   در حالت واقعی receptor  به  phone تغییر میابد
from kavenegar import KavenegarAPI
from django.contrib.auth.mixins import UserPassesTestMixin






def send_otp_code(phone,code):


    try:
        api = KavenegarAPI('7836736935316B304A30506769795A5A337A423870324D41653273495A7A382B50637379384D2F544862773D')
        params = {'sender': '2000660110', 'receptor': '09146230964', 'message': f'verify code{code} : ' }
        response = api.sms_send(params)
        print(response)
    except Exception as e:
        print(e)



class IsAdminUserMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff
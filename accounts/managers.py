from django.contrib.auth.models import BaseUserManager



class UserManager(BaseUserManager):


    def create_user(self, phone, email, full_name, password):
        if not phone:
            raise ValueError('Phone cannot be empty')

        if not email:
            raise ValueError('Email cannot be empty')

        if not full_name:
            raise ValueError('Full Name cannot be empty')

        user = self.model(phone=phone, email=self.normalize_email(email), full_name=full_name )
        user.set_password(password)
        user.save(using=self._db)
        return user



    def create_superuser(self, phone, email, full_name, password):

        user = self.create_user(phone, email, full_name, password)
        user.is_admin = True
        user.save(using=self._db)
        return user



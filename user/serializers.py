from rest_framework import serializers
from .models import Users,Email_code
from rest_framework.exceptions import ValidationError

class RegisterSerializers(serializers.ModelSerializer):
    username = serializers.CharField(validators=[])
    email = serializers.EmailField(validators=[])
    password=serializers.CharField(write_only=True,required=True)
    conf_password=serializers.CharField(write_only=True,required=True)
    class Meta:
        model=Users
        fields=('username','first_name','last_name','email','password','conf_password')

    def validate_username(self,username):
        if  Users.objects.filter(username=username).exists():
            raise ValidationError({'message':'bu username mavjud!'})
        elif len(username)<6:
            raise ValidationError({'message':'username kamida 7 belgidan iborat bolishi kerak'})
        elif not username.isalnum():
            raise ValidationError({'message':'username faqat harf va raqamlardan iborat bolishi kerak '})
        elif username[0].isdigit():
            raise ValidationError({'message': 'username raqam bilan boshlanmasin '})
        return username

    def validate_email(self,email):
        if  Users.objects.filter(email=email).exists():
            raise ValidationError({'message':'bu email mavjud'})
        elif not email.endswith('@gmail.com'):
            raise ValidationError({"message":"Faqat Gmail manzillari qabul qilinadi!"})
        return email
    def validate(self,attrs):
        password=attrs.get('password')
        conf_password=attrs.get('conf_password')

        if password!=conf_password:
            raise ValidationError({'message':'parollar mos emas'})
        elif len(password)<7:
            raise ValidationError({'message':'parol 8 ta belgidan katta bolsin!'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('conf_password')
        user=Users.objects.create_user(**validated_data)
        return user


class ProfilSerializers(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields=('username',  'email', 'first_name', 'last_name')

    def validate_username(self,username):
        user_query = Users.objects.filter(username=username)

        if self.instance:
            user_query = user_query.exclude(pk=self.instance.pk)
        if user_query.exists():
            raise ValidationError({'message':'Bu username band'})
        if len(username)<6:
            raise ValidationError({'message':'Username kamida 7 belgidan iborat bolishi kerek'})
        elif not username.isalnum():
            raise ValidationError({'message':'username da ortiqcha belgi bolmasligi kerak '})
        elif username[0].isdigit():
            raise ValidationError({'message':'username raqam bilan boshlanmasin '})
        return username

    def validate_email(self,email):
        user_query = Users.objects.filter(email=email)

        if self.instance:
            user_query = user_query.exclude(pk=self.instance.pk)

        if user_query.exists():
            raise ValidationError({'message': 'Bu email band'})
        return email
    def update(self, instance, validated_data):
        instance.username=validated_data.get('username',instance.username)
        instance.email=validated_data.get('email',instance.email)
        instance.first_name=validated_data.get('first_name',instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.save()
        return instance

class ChangePasswordSerailizers(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True)
    conf_password = serializers.CharField(write_only=True, required=True)


    def validate(self,data):
        old_password=data.get('old_password')
        new_password=data.get('new_password')
        conf_password=data.get('conf_password')
        user = self.instance


        if old_password==new_password:
            raise ValidationError({'message':'Yangi parollar eskisiga teng bolmasligi kerak'})
        if new_password!=conf_password:
            raise ValidationError({'message':'parollar mos emas'})
        if len(new_password)<7:
            raise ValidationError({'message':'parol kamida 7 belgidan iborat bolishi kerek'})
        if not user.check_password(old_password):
            raise ValidationError({'message': 'Eski parolni xato kiritdingiz'})
        return data


    def update(self, instance, validated_data):
        instance.set_password(validated_data.get('new_password'))
        instance.save()
        return instance

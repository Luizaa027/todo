from rest_framework import serializers
from .models import User
from .validatours import validate_kyrgyz_phone

class UserSerialixer(serializers.ModelSerializer):
    phone_number = serializers.CharField(validators=[validate_kyrgyz_phone])

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone_number','age', 'created_at', 'password']
        extra_kwargs = {'password': {'write_only': True}}

        def create(self, validated_data):
            return User.objects.create_user(**validated_data)
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Task

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['user']

    def validate_status(self, value):
        if self.instance:  # updating existing task
            if not self.instance.can_change_status(value):
                raise serializers.ValidationError(
                    f"Cannot change status from {self.instance.status} to {value}"
                )
        return value
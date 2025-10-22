from rest_framework import serializers
from .models import Pet
import datetime

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = '__all__'  # 序列化所有字段
    
    def validate_arrival_date(self, value):
        # 验证日期不能是未来
        if value > datetime.date.today():
            raise serializers.ValidationError("Дата поступления не может быть датой из будущего")
        return value
from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
import datetime

class Pet(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя питомца")
    species = models.CharField(max_length=50, verbose_name="Вид")
    breed = models.CharField(max_length=50, verbose_name="Порода")
    age = models.PositiveIntegerField(verbose_name="Возраст")
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)],
        verbose_name="Цена"
    )
    arrival_date = models.DateField(verbose_name="Дата поступления")
    is_available = models.BooleanField(default=True, verbose_name="Доступен для продажи")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")

    def clean(self):
        # 验证到店日期不能是未来日期
        if self.arrival_date and self.arrival_date > datetime.date.today():
            raise ValidationError("Дата поступления не может быть датой из будущего")

    def save(self, *args, **kwargs):
        self.full_clean()  # 保存前执行验证
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.species})"

    class Meta:
        verbose_name = "Питомец"
        verbose_name_plural = "Питомцы"
from django.db import models

class Gender(models.Model):
    # Поле должно называться точно как в БД: id_gender
    id_gender = models.IntegerField(primary_key=True)
    gender_name = models.CharField(max_length=50, verbose_name='Пол')

    class Meta:
        db_table = 'gender'
        verbose_name = 'Пол'
        verbose_name_plural = 'Полы'

    def __str__(self):
        return self.gender_name


class Status(models.Model):
    # По аналогии с gender, поле должно называться id_status
    id_status = models.IntegerField(primary_key=True)
    status_name = models.CharField(max_length=50, verbose_name='Статус')

    class Meta:
        db_table = 'status'
        verbose_name = 'Статус'
        verbose_name_plural = 'Статусы'

    def __str__(self):
        return self.status_name


class Guest(models.Model):
    id_guest = models.AutoField(db_column='id_guest', primary_key=True)
    full_name = models.CharField(max_length=150, verbose_name='ФИО')
    birthday = models.DateField(verbose_name='Дата рождения')

    # Меняем db_column на правильные 'gender_id' и 'status_id'
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE, db_column='gender_id')
    status = models.ForeignKey(Status, on_delete=models.CASCADE, db_column='status_id')

    class Meta:
        db_table = 'guest'
        verbose_name = 'Гость'
        verbose_name_plural = 'Гости'

    def __str__(self):
        return self.full_name

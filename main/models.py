from django.core.validators import MaxValueValidator
from django.db import models


class Profil(models.Model):
    ism=models.CharField(max_length=50)
    yosh=models.IntegerField()
    sana=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.ism
    class Meta:
        verbose_name='Profil'
        verbose_name_plural='Profillar'


class Kurs(models.Model):
    nom=models.CharField(max_length=50)
    daraja=models.CharField(max_length=50,default='5')
    ustoz=models.CharField(max_length=30)
    narx=models.FloatField(default=0)
    chegirma=models.CharField(null=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'


class Izoh(models.Model):
    profil=models.ForeignKey(Profil,on_delete=models.SET_NULL,null=True)
    kurs=models.ForeignKey(Kurs,on_delete=models.SET_NULL,null=True)
    matn=models.CharField(max_length=1000)
    sana=models.DateField(auto_now_add=True)
    baho=models.IntegerField(validators=[MaxValueValidator(10)])



class Tanlangan(models.Model):
    kurs=models.ForeignKey(Kurs,on_delete=models.SET_NULL,null=True)
    profil=models.ForeignKey(Profil,on_delete=models.SET_NULL,null=True)


    class Meta:
        verbose_name = 'Tanlangan'
        verbose_name_plural = 'Tanlanganlar'


class Xarid(models.Model):
    kurs=models.ForeignKey(Kurs,on_delete=models.SET_NULL,null=True)
    profil=models.ForeignKey(Profil,on_delete=models.SET_NULL,null=True)
    sana=models.DateField(auto_now_add=True)
    holat=models.CharField


    class Meta:
        verbose_name = 'Xarid'
        verbose_name_plural = 'Xaridlar'

from django.db import models


class Config(models.Model):
    key = models.CharField('配置键', max_length=100, unique=True)
    value = models.TextField('配置值', blank=True)
    desc = models.CharField('说明', max_length=200, blank=True)

    class Meta:
        verbose_name = '系统配置'
        verbose_name_plural = '系统配置'

    def __str__(self):
        return self.key

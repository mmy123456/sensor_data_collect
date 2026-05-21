from django.db import models


class SensorCategory(models.Model):
    name = models.CharField('分类名称', max_length=100)
    description = models.TextField('描述', blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '传感器分类'
        verbose_name_plural = '传感器分类'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Sensor(models.Model):
    name = models.CharField('传感器名称', max_length=200)
    category = models.ForeignKey(SensorCategory, on_delete=models.CASCADE, verbose_name='绑定分类')
    unit = models.CharField('单位', max_length=50, blank=True)
    location = models.CharField('安装位置', max_length=200, blank=True)
    status = models.BooleanField('状态', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '传感器'
        verbose_name_plural = '传感器'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class AlertMethod(models.Model):
    name = models.CharField('方式名称', max_length=100)
    code = models.CharField('标识码', max_length=50, unique=True)

    class Meta:
        verbose_name = '预警通知方式'
        verbose_name_plural = '预警通知方式'

    def __str__(self):
        return self.name


class AlertRule(models.Model):
    name = models.CharField('规则名称', max_length=200)
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, verbose_name='关联传感器')
    threshold_min = models.FloatField('下限阈值', null=True, blank=True)
    threshold_max = models.FloatField('上限阈值', null=True, blank=True)
    notify_methods = models.ManyToManyField(AlertMethod, blank=True, verbose_name='通知方式')
    enabled = models.BooleanField('启用', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '预警规则'
        verbose_name_plural = '预警规则'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

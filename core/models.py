
from django.db import models
from django.utils import timezone

class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        return self.update(
            ativo=False,
            atualizado_em=timezone.now()
        )

    def hard_delete(self):
        return super().delete()

    def ativos(self):
        return self.filter(ativo=True)


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return SoftDeleteQuerySet(
            self.model,
            using=self._db
        ).filter(ativo=True)


class BaseModel(models.Model):
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    ativo = models.BooleanField(default=True)

    objects = SoftDeleteManager()
    todos = models.Manager()

    def delete(self, *args, **kwargs):
        self.ativo = False
        self.save(update_fields=['ativo', 'atualizado_em'])

    def hard_delete(self, *args, **kwargs):
        return super().delete(*args, **kwargs)

    class Meta:
        abstract = True

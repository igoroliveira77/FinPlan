from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal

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
        ordering = ['id']

class Conta(BaseModel):

    TIPOS_CONTA = [
        ('Corrente', 'Conta Corrente'),
        ('Poupanca', 'Poupança'),
        ('Carteira', 'Carteira'),
    ]

    nome = models.CharField(max_length=100)
    tipo = models.CharField(
        max_length=20,
        choices=TIPOS_CONTA
    )
    saldo_inicial = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0'),
        validators=[MinValueValidator(Decimal('0'))]
    )
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='contas'
    )

    def __str__(self):
        return self.nome

class Categoria(BaseModel):

    TIPOS_CATEGORIA = [
        ('Receita', 'Receita'),
        ('Despesa', 'Despesa'),
    ]

    nome = models.CharField(max_length=100)
    tipo = models.CharField(
        max_length=20,
        choices=TIPOS_CATEGORIA
    )
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='categorias'
    )

    def __str__(self):
        return f'{self.nome} - {self.tipo}'

class Lancamento(BaseModel):

    TIPOS_LANCAMENTO = [
        ('Receita', 'Receita'),
        ('Despesa', 'Despesa'),
    ]

    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    tipo = models.CharField(
        max_length=20,
        choices=TIPOS_LANCAMENTO
    )
    data = models.DateField()
    conta = models.ForeignKey(
        Conta,
        on_delete=models.PROTECT,
        related_name='lancamentos'
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name='lancamentos'
    )
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='lancamentos'
    )

    def __str__(self):
        return f'{self.descricao} - R$ {self.valor}'

class MetaFinanceira(BaseModel):

    nome = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    valor_objetivo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    valor_atual = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0'),
        validators=[MinValueValidator(Decimal('0'))]
    )
    prazo = models.DateField(null=True, blank=True)
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='metas'
    )

    def __str__(self):
        return self.nome

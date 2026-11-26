from django.contrib import admin
from .models import Conta, Categoria, Lancamento, MetaFinanceira


@admin.register(Conta)
class ContaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'saldo_inicial', 'usuario', 'ativo')
    search_fields = ('nome',)
    list_filter = ('tipo', 'ativo')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'usuario', 'ativo')
    search_fields = ('nome',)
    list_filter = ('tipo', 'ativo')


@admin.register(Lancamento)
class LancamentoAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'valor', 'tipo', 'data', 'usuario', 'ativo')
    search_fields = ('descricao',)
    list_filter = ('tipo', 'data', 'ativo')


@admin.register(MetaFinanceira)
class MetaFinanceiraAdmin(admin.ModelAdmin):
    list_display = ('nome', 'valor_objetivo', 'valor_atual', 'usuario', 'ativo')
    search_fields = ('nome',)
    list_filter = ('ativo',)
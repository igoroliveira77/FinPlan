
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers

from rest_framework import viewsets

from .models import Conta, Categoria, Lancamento, MetaFinanceira
from .serializers import (
    ContaSerializer,
    CategoriaSerializer,
    LancamentoSerializer,
    MetaFinanceiraSerializer
)


def aplicar_cache(viewset):
    viewset.list = method_decorator(
        cache_page(60 * 5)
    )(
        method_decorator(
            vary_on_headers('Authorization')
        )(viewset.list)
    )
    return viewset


@aplicar_cache
class ContaViewSet(viewsets.ModelViewSet):
    serializer_class = ContaSerializer
    search_fields = ['nome', 'tipo']
    filterset_fields = ['tipo']

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Conta.objects.none()

        return Conta.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


@aplicar_cache
class CategoriaViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaSerializer
    search_fields = ['nome', 'tipo']
    filterset_fields = ['tipo']

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Categoria.objects.none()

        return Categoria.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


@aplicar_cache
class LancamentoViewSet(viewsets.ModelViewSet):
    serializer_class = LancamentoSerializer
    search_fields = [
    'descricao',
    'tipo',
    'categoria__nome',
    'conta__nome'
    ]
    filterset_fields = {
    'tipo': ['exact'],
    'conta': ['exact'],
    'categoria': ['exact'],
    'data': ['exact', 'gte', 'lte'],
    }

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Lancamento.objects.none()

        return Lancamento.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


@aplicar_cache
class MetaFinanceiraViewSet(viewsets.ModelViewSet):
    serializer_class = MetaFinanceiraSerializer
    search_fields = ['nome', 'descricao']
    filterset_fields = {
    'prazo': ['exact', 'gte', 'lte'],
    }

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return MetaFinanceira.objects.none()

        return MetaFinanceira.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

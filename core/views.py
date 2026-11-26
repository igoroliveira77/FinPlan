
from rest_framework import viewsets
from .models import Conta, Categoria, Lancamento, MetaFinanceira
from .serializers import (
    ContaSerializer,
    CategoriaSerializer,
    LancamentoSerializer,
    MetaFinanceiraSerializer
)


class ContaViewSet(viewsets.ModelViewSet):
    serializer_class = ContaSerializer

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Conta.objects.none()

        return Conta.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class CategoriaViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaSerializer

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Categoria.objects.none()

        return Categoria.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class LancamentoViewSet(viewsets.ModelViewSet):
    serializer_class = LancamentoSerializer

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Lancamento.objects.none()

        return Lancamento.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class MetaFinanceiraViewSet(viewsets.ModelViewSet):
    serializer_class = MetaFinanceiraSerializer

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return MetaFinanceira.objects.none()

        return MetaFinanceira.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

from rest_framework.routers import DefaultRouter
from .views import (
    ContaViewSet,
    CategoriaViewSet,
    LancamentoViewSet,
    MetaFinanceiraViewSet
)

router = DefaultRouter()

router.register('contas', ContaViewSet, basename='conta')
router.register('categorias', CategoriaViewSet, basename='categoria')
router.register('lancamentos', LancamentoViewSet, basename='lancamento')
router.register('metas', MetaFinanceiraViewSet, basename='meta')

urlpatterns = router.urls
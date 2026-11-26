
from rest_framework import serializers
from .models import Conta, Categoria, Lancamento, MetaFinanceira


class ContaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Conta
        fields = [
            'id',
            'nome',
            'tipo',
            'saldo_inicial',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

        read_only_fields = [
            'id',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

class CategoriaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Categoria
        fields = [
            'id',
            'nome',
            'tipo',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

        read_only_fields = [
            'id',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

class LancamentoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lancamento
        fields = [
            'id',
            'descricao',
            'valor',
            'tipo',
            'data',
            'conta',
            'categoria',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

        read_only_fields = [
            'id',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

    def validate(self, dados):
        conta = dados.get('conta')
        categoria = dados.get('categoria')
        tipo = dados.get('tipo')

        usuario = self.context['request'].user

        if conta and conta.usuario != usuario:
            raise serializers.ValidationError(
                'A conta selecionada não pertence ao usuário.'
            )

        if categoria and categoria.usuario != usuario:
            raise serializers.ValidationError(
                'A categoria selecionada não pertence ao usuário.'
            )

        if categoria and tipo and categoria.tipo != tipo:
            raise serializers.ValidationError(
                'O tipo da categoria deve corresponder ao tipo do lançamento.'
            )

        return dados

    class MetaFinanceiraSerializer(serializers.ModelSerializer):

    class Meta:
        model = MetaFinanceira
        fields = [
            'id',
            'nome',
            'descricao',
            'valor_objetivo',
            'valor_atual',
            'prazo',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

        read_only_fields = [
            'id',
            'usuario',
            'criado_em',
            'atualizado_em',
            'ativo',
        ]

    def validate(self, dados):
        valor_objetivo = dados.get(
            'valor_objetivo',
            getattr(self.instance, 'valor_objetivo', None)
        )

        valor_atual = dados.get(
            'valor_atual',
            getattr(self.instance, 'valor_atual', 0)
        )

        if (
            valor_objetivo is not None
            and valor_atual > valor_objetivo
        ):
            raise serializers.ValidationError(
                'O valor atual não pode ultrapassar o valor objetivo.'
            )

        return dados

from django.contrib.auth.models import User
from django.db import IntegrityError
from django.db.models import Q
from django.http import HttpResponse
from rest_framework import generics, mixins, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import (
    Produto,
    Categoria,
    Cliente,
    Pedido,
    ItemPedido,
    Filme,
    Favorito,
)
from .serializers import (
    ProdutoSerializer,
    CategoriaSerializer,
    ClienteSerializer,
    PedidoSerializer,
    ItemPedidoSerializer,
    StatusPedidoSerializer,
    CadastroUsuarioSerializers,
    CadastroMangeFlixSerializer,
    LoginMangeFlixSerializer,
    FilmeSerializer,
    FavoritoSerializer,
)


def home(request):
    return HttpResponse("MangeFlix API - Plataforma de Filmes Online")




class CadastroUsuarioView(generics.CreateAPIView):

    queryset = User.objects.all()
    serializer_class = CadastroUsuarioSerializers
    permission_classes = [AllowAny]


    # Cria a classe Produtoviewset responsável por permitir fazer o crude

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all().order_by("-id")
    serializer_class = ProdutoSerializer

    # função de permissao

    def get_permissions(self):

        # Permite que qualquer pessoa consulte produtos
        if self.action in ['list', 'retrieve']:

            return [AllowAny()]

        # Para a atividade, qualquer usuário autenticado pode cadastrar produtos.
        # Em produção, considere limitar este acesso a administradores.
        return [IsAuthenticated()]


# Categoria

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all().order_by("-id")
    serializer_class = CategoriaSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAdminUser()]



# Cliente

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by("-id")
    serializer_class = ClienteSerializer
    permission_classes = [IsAdminUser]




# ItemPedido


class ItemPedidoViewSet(viewsets.ModelViewSet):

    queryset = ItemPedido.objects.all().order_by("-id")
    serializer_class = ItemPedidoSerializer
    permission_classes = [IsAdminUser]
# Create your views here.


class PedidoViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    # Mostra somente os pedidos do usuario autenticado

    def get_queryset(self):

        return Pedido.objects.filter(
            cliente__usuario = self.request.user).order_by("-id")


    # Ao criar um pedido, associa automaticamente ao cliente autenticado

    def perform_create(self, serializer):

        try: 

             cliente = Cliente.objects.get(
             usuario = self.request.user
        )

        except Cliente.DoesNotExist:
            raise ValidationError ("O usuario autenticado não possui um cliente associado")

        serializer.save(cliente =cliente)








class StatusPedidoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):

    queryset = Pedido.objects.all()
    serializer_class = StatusPedidoSerializer
    permission_classes = [IsAdminUser]


# MangeFlix - Views de Autenticação, Filmes e Favoritos


class CadastroMangeFlixView(generics.CreateAPIView):
    """Cadastro público de novos usuários do MangeFlix."""

    queryset = User.objects.all()
    serializer_class = CadastroMangeFlixSerializer
    permission_classes = [AllowAny]


class LoginView(TokenObtainPairView):
    """Autenticação JWT via username ou e-mail e senha."""

    serializer_class = LoginMangeFlixSerializer
    permission_classes = [AllowAny]


class FilmeViewSet(viewsets.ModelViewSet):
    """Catálogo de filmes com consulta pública e filtros por título/gênero."""

    serializer_class = FilmeSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [AllowAny()]
        return [IsAdminUser()]

    def get_queryset(self):
        queryset = Filme.objects.all().order_by("-id")
        titulo = self.request.query_params.get("titulo")
        genero = self.request.query_params.get("genero")
        busca = (
            self.request.query_params.get("search")
            or self.request.query_params.get("busca")
            or self.request.query_params.get("q")
        )

        if titulo:
            queryset = queryset.filter(titulo__icontains=titulo.strip())
        if genero:
            queryset = queryset.filter(genero__icontains=genero.strip())
        if busca:
            termo = busca.strip()
            queryset = queryset.filter(
                Q(titulo__icontains=termo) | Q(genero__icontains=termo)
            )
        return queryset


class FavoritoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    """Gerenciamento de filmes favoritos exclusivos do usuário autenticado."""

    serializer_class = FavoritoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Favorito.objects.filter(usuario=self.request.user)
            .select_related("filme")
            .order_by("-id")
        )

    def perform_create(self, serializer):
        try:
            serializer.save(usuario=self.request.user)
        except IntegrityError:
            raise ValidationError({"filme": "Este filme já está nos seus favoritos."})

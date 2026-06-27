from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .models import Product
from .serializers import ProductSerializer, ProductCreateSerializer
from .search import search_products

class ProductSearchView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        parameters=[
            OpenApiParameter(
                name='q',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                required=True,
                description='Search query e.g. smartphone, charger'
            ),
            OpenApiParameter(
                name='limit',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
                required=False,
                description='Number of results (default 20, max 100)'
            ),
            OpenApiParameter(
                name='category_filter',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                required=False,
                description='Filter by category: Smartphones, Chargers, Back Covers'
            ),
        ],
        description='Search products with 3-tier relevance ranking. Returns Tier1 (category match) first, then Tier2 (tag match), then Tier3 (name/description match).'
    )
    def get(self, request):
        query = request.query_params.get('q', '').strip()
        limit_param = request.query_params.get('limit', '20')
        category_filter = request.query_params.get('category_filter', None)

        if not query:
            return Response(
                {'error': 'Query parameter "q" is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            limit = int(limit_param)
            if limit <= 0 or limit > 100:
                limit = 20
        except ValueError:
            limit = 20

        result = search_products(
            query=query,
            limit=limit,
            category_filter=category_filter
        )

        return Response({
            'query': query,
            'total_results': result['total_results'],
            'results': result['results']
        }, status=status.HTTP_200_OK)


class ProductDetailView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(description='Get a single product by its ID.')
    def get(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response(
                {'error': f'Product with id {pk} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductByCategoryView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(description='Get all products in a specific category.')
    def get(self, request, category):
        products = Product.objects.filter(category__iexact=category)
        if not products.exists():
            return Response(
                {'error': f'No products found in category "{category}".'},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(products, many=True)
        return Response({
            'category': category,
            'count': products.count(),
            'results': serializer.data
        }, status=status.HTTP_200_OK)


class ProductCreateView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    @extend_schema(description='Create a new product. Admin only.')
    def post(self, request):
        serializer = ProductCreateSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
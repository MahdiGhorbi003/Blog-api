from rest_framework.pagination import PageNumberPagination

class CorePagination(PageNumberPagination):
    page_size = 10

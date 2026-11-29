import django_filters
from .models import Post


class PostFilter(django_filters.FilterSet):
    author_username = django_filters.CharFilter(
        field_name="author__username", lookup_expr="iexact"
    )
    created_after = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="gte"
    )
    created_before = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="lte"
    )

    class Meta:
        model = Post
        fields = ["status", "author", "author_username", "created_after", "created_before"]
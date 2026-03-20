from django.apps import AppConfig


class RestaurantReviewConfig(AppConfig):
    default_auto_field = 'django_mongodb_backend.fields.ObjectIdAutoField'
    name = 'restaurant_review'

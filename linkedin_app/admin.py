from django.contrib import admin
from .models import Comment,Connection,Post,Like
# Register your models here.
admin.site.register(Connection)
admin.site.register(Post)
admin.site.register(Like)
admin.site.register(Comment)
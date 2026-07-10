from django.contrib import admin
from .models import Student_Info
# # Register your models here.
# admin.site.register(Student_Info)
# list_display = (
#         'id',
#         'name',
#         'branch',
#         'email',
#         'phone_number'
#     )


# @admin.register(Student_Info)
# class StudentInfoAdmin(admin.ModelAdmin):
#     list_display = (
#         "id",
#         "name",
#         "branch",
#         "email",
#         "phone_number",
#     )

admin.site.register(Student_Info)
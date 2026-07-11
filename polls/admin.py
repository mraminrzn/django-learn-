from django.contrib import admin
from .models import Question, Choice

# نمایش Choice درون صفحه Question به صورت inline
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # تعداد گزینه‌های خالی برای اضافه کردن

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

admin.site.register(Question, QuestionAdmin)
# اگر می‌خواهید Choice را جداگانه هم ببینید:
admin.site.register(Choice)
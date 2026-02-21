from django.contrib import admin
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError

from .models import Article, Tag, Scope

class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()

        main_count = 0

        for form in self.forms:
            if form.cleaned_data and form.cleaned_data.get('is_main'):
                main_count += 1

        if main_count == 0:
            raise ValidationError('Должен быть выбран один основной тэг')

        if main_count > 1:
            raise ValidationError('Только один тэг может быть основным')

        return super().clean()

class ScopeInLine(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset

    class Meta:
        verbose_name = 'Тэг'
        verbose_name_plural = 'Тэги'

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    inlines = [ScopeInLine]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)




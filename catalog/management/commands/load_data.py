from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction, connection

from catalog.models import Product, Category


class Command(BaseCommand):
    help = 'Удаляет старые данные и загружает новые из фикстур'

    def handle(self, *args, **options):
        try:
            with transaction.atomic():
                # Удаляем старые данные
                Product.objects.all().delete()
                Category.objects.all().delete()

                # Сбрасываем счетчики инкрементов
                with connection.cursor() as cursor:
                    cursor.execute("ALTER SEQUENCE catalog_category_id_seq RESTART WITH 1;")
                    cursor.execute("ALTER SEQUENCE catalog_product_id_seq RESTART WITH 1;")

                self.stdout.write(
                    self.style.WARNING('Старые данные удалены.')
                )

                # Загружаем существующие фикстуры
                call_command(
                    'loaddata',
                    'categories.json',
                    'products.json',
                )

                self.stdout.write(
                    self.style.SUCCESS('Данные успешно загружены!')
                )

        except Exception as error:
            self.stdout.write(
                self.style.ERROR(f'Ошибка загрузки данных: {error}')
            )
            raise

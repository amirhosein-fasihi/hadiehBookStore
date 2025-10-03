import csv
from django.core.management.base import BaseCommand
from store.models import Book, Author, Category

class Command(BaseCommand):
    help = 'Import books from CSV: title,isbn,price,stock,authors(semi;),category,description'
    def add_arguments(self, parser):
        parser.add_argument('csvfile', type=str)

    def handle(self, *args, **options):
        path = options['csvfile']
        batch = []
        categories_cache = {}
        created = 0
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                title = row.get('title') or row.get('عنوان') or ''
                isbn = row.get('isbn','').strip()
                try:
                    price = int(float(row.get('price') or 0))
                except Exception:
                    price = 0
                try:
                    stock = int(row.get('stock') or 0)
                except Exception:
                    stock = 0
                desc = row.get('description','')
                cat_name = row.get('category') or 'Uncategorized'
                if cat_name in categories_cache:
                    cat = categories_cache[cat_name]
                else:
                    cat, _ = Category.objects.get_or_create(name=cat_name, slug=cat_name.replace(' ','-'))
                    categories_cache[cat_name]=cat
                book = Book(title=title, isbn=isbn, price=price, stock=stock, description=desc, category=cat)
                batch.append(book)
                if len(batch) >= 500:
                    Book.objects.bulk_create(batch)
                    created += len(batch)
                    self.stdout.write(f'Inserted {created}...')
                    batch=[]
            if batch:
                Book.objects.bulk_create(batch)
                created += len(batch)
        self.stdout.write(self.style.SUCCESS(f'Finished. Inserted {created} books.'))
